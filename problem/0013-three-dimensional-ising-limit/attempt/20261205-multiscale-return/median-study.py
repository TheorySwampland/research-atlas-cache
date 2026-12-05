# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Evaluate the reciprocal median of four independently sourced currents at R=8.

Run with uv run median-study.py BINARY OUTPUT --core FIXED_STUDY_DIR.
The direct estimator uses the product of four independent weighted bank means.
The factorized estimate uses T from the separate fixed-study validation chains.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import runpy
import subprocess

import numpy as np
from scipy.stats import t


BETA = 0.221654626
PROFILES = {
    "original": (BETA, BETA),
    "uniform": (0.88 * BETA, 0.88 * BETA),
    "multiscale": (0.207690384562, 0.169787443516),
}
CORE_SIZE = 64
BURN = 384
ANCHORS = 24
SWEEPS = 64
REPS = 6


def write_json(path, payload):
    temporary = path.with_suffix(".partial")
    temporary.write_text(json.dumps(payload, indent=2, allow_nan=False) + "\n")
    temporary.replace(path)


def run_replicate(args, profile_index, name, repeat):
    path = args.output / f"{name}-{repeat}.csv"
    metadata = path.with_suffix(".job.json")
    command = [
        str(args.binary), str(BETA), *(str(coupling) for coupling in PROFILES[name]),
        str(BURN), str(ANCHORS), str(SWEEPS), str(913200000 + repeat),
        str(914200000 + 10000 * profile_index + 100 * repeat),
    ]
    if metadata.exists():
        if json.loads(metadata.read_text()) != command:
            raise ValueError(f"Unexpected existing command in {metadata}")
    elif path.exists():
        raise ValueError(f"Existing chain needs metadata at {metadata}")
    else:
        write_json(metadata, command)
    if not path.exists():
        partial = path.with_suffix(".partial")
        with partial.open("w") as stream:
            subprocess.run(command, check=True, stdout=stream)
        partial.replace(path)
    return name, repeat, path


def read_replicate(path):
    rows = np.genfromtxt(path, delimiter=",", names=True, ndmin=1)
    anchors = rows["anchor"]
    arm_masses = np.column_stack([rows[f"m{i}"] for i in range(4)])
    nonzero_sweeps = np.column_stack([rows[f"nz{i}"] for i in range(4)])
    counts = np.column_stack([rows[key] for key in ("n01", "n02", "n03")])
    median, weight = rows["median"], rows["product"]
    numerator = rows["reciprocal_product"]
    positive = weight > 0
    if (len(rows) != ANCHORS or not np.isfinite(rows.view(float)).all()
            or not np.all((0 <= anchors) & (anchors < CORE_SIZE))
            or not np.all((0 <= arm_masses) & (arm_masses <= 1 + 1e-12))
            or not np.all((0 <= nonzero_sweeps) & (nonzero_sweeps <= SWEEPS))
            or not np.array_equal(arm_masses > 0, nonzero_sweeps > 0)
            or not np.allclose(weight, arm_masses.prod(axis=1), rtol=1e-12, atol=0)
            or not np.all((1 <= counts[positive]) & (counts[positive] <= CORE_SIZE))
            or not np.array_equal(median, np.sort(counts, axis=1)[:, 1])
            or not np.all(median[~positive] == 0)
            or not np.all(numerator[~positive] == 0)
            or not np.allclose(numerator[positive], weight[positive] / median[positive],
                               rtol=1e-12, atol=0)):
        raise ValueError(f"Inconsistent median or mass data in {path}")
    return anchors.astype(int), median.astype(int), weight, numerator


def reference_data(path):
    report = json.loads(path.read_text())
    row, = [row for row in report["rows"] if row["R"] == 8]
    return np.array([chain["mean"][0] for chain in row["chain_VCW"]["reference"]])


def fixed_core_data(directory):
    """Load the independent fixed-study validation FK window-to-core factors."""
    method = runpy.run_path(str(Path(__file__).with_name("core-study.py")))
    geometry = method["Geometry"](8)
    case = json.loads((directory / "core-summary.json").read_text())["cases"]["8"]
    validation = case["validation"]
    factors = {}
    for profile, model in (("original", "original"), ("uniform", "common"),
                           ("multiscale", "selected")):
        chains = sorted(
            (chain for chain in validation["chains"] if chain["model"] == model),
            key=lambda chain: chain["chain"],
        )
        if len(chains) != 6:
            raise ValueError(f"Expected six independent fixed-study validation chains for {model}")
        values = []
        for chain in chains:
            coupling = [float(value) for value in chain["sampler_arguments"][3].split(",")]
            if not np.allclose(coupling, PROFILES[profile], rtol=0, atol=1e-12):
                raise ValueError(f"The fixed-study coupling for {model} differs from the median assay")
            location = Path(chain.get("source_chain_directory", directory / "chains"))
            means = geometry.load(location / chain["file"]).mean(axis=0)
            values.append(means[len(geometry.g_count):-3][geometry.f_orbit].reshape(4, CORE_SIZE))
        factors[profile] = np.stack(values)
        if not np.isclose(core_T(factors[profile]), validation["estimate"][model]["T"]["estimate"],
                          rtol=1e-12, atol=0):
            raise ValueError(f"Window-to-core product disagrees with the fixed study for {model}")
    return factors


def core_T(factors):
    return float(np.prod(factors.mean(axis=0), axis=0).sum())


def independent_square(values):
    # Match the original reference estimator using products of independent chains.
    count = len(values)
    return (values.sum() ** 2 - np.dot(values, values)) / (count * (count - 1))


def quantities(banks, hard_variances, core_factors=None):
    t_value, moment, mean_n_numerator = CORE_SIZE * banks.mean(axis=0)
    variance_squared = independent_square(hard_variances)
    ratio = moment / t_value if t_value > 0 else np.nan
    mean_n = mean_n_numerator / t_value if t_value > 0 else np.nan
    result = {
        "T": t_value,
        "reciprocal_numerator": moment,
        "T_over_V_I_squared": t_value / variance_squared,
        "tilted_mean_inverse_median": ratio,
        "tilted_mean_median": mean_n,
        "inverse_tilted_mean_median": 1 / mean_n,
        "S": moment / (3 * variance_squared),
    }
    if core_factors is not None:
        result["T_core"] = core_T(core_factors)
        result["S_fact"] = result["T_core"] * ratio / (3 * variance_squared)
        result["S_minus_S_fact"] = result["S"] - result["S_fact"]
    return result


def jackknife(groups, measure, group_names=()):
    point = measure(*groups)
    leave = []
    for group_index, group in enumerate(groups):
        replicates = []
        for index in range(len(group)):
            retained = list(groups)
            retained[group_index] = np.delete(group, index, axis=0)
            replicates.append(measure(*retained))
        leave.append(replicates)
    result = {}
    dof = np.array([len(group) - 1 for group in groups])
    for name, value in point.items():
        estimates = [np.array([estimate[name] for estimate in replication]) for replication in leave]
        if not np.isfinite(value) or not all(np.isfinite(group).all() for group in estimates):
            result[name] = {"estimate": value if np.isfinite(value) else None, "ci95": None}
            continue
        parts = np.array([
            (len(group) - 1) * np.mean((group - group.mean()) ** 2)
            for group in estimates
        ])
        variance = parts.sum()
        df = variance**2 / np.sum(parts**2 / dof) if variance > 0 else np.inf
        error = np.sqrt(variance)
        half_width = t.ppf(0.975, df) * error
        result[name] = {
            "estimate": value, "se": error, "df": df if np.isfinite(df) else None,
            "ci95": [value - half_width, value + half_width],
        }
        if group_names:
            result[name]["se_components"] = dict(zip(group_names, np.sqrt(parts)))
    return result


def weight_ess(weight):
    squared = np.dot(weight, weight)
    return float(weight.sum()**2 / squared) if squared else 0.0


def summarize(raw, hard_variances, core_factors=None):
    for repeat in range(REPS):
        root_schedules = [raw[name][repeat][0] for name in PROFILES]
        if any(not np.array_equal(roots, root_schedules[0]) for roots in root_schedules):
            raise ValueError("Model comparisons must use matching independent root schedules")

    models = {}
    banks = {}
    for name, records in raw.items():
        blocks = np.stack([
            np.column_stack((weight, numerator, weight * median))
            for _, median, weight, numerator in records
        ])
        banks[name] = blocks.mean(axis=1)
        weighted, weighted_reciprocal, _ = blocks.reshape(-1, 3).T
        histogram = np.zeros(CORE_SIZE + 1)
        for _, median, weight, _ in records:
            histogram += np.bincount(median, weights=weight, minlength=CORE_SIZE + 1)
        total = histogram.sum()
        groups = (banks[name], hard_variances)
        group_names = ("median_banks", "old_reference")
        if core_factors is not None:
            groups += (core_factors[name],)
            group_names += ("fixed_core",)
        models[name] = {
            "J": PROFILES[name],
            "positive_anchors": int(np.count_nonzero(weighted)),
            "total_anchors": int(weighted.size),
            "weight_ess": weight_ess(weighted),
            "reciprocal_weight_ess": weight_ess(weighted_reciprocal),
            "tilted_median_distribution": {
                str(index): mass / total for index, mass in enumerate(histogram) if mass > 0
            },
            "replicate_block_means_product_numerator_and_weighted_median": banks[name].tolist(),
            "statistics": jackknife(groups, quantities, group_names),
        }

    contrasts = {}
    for left, right in (("multiscale", "uniform"), ("multiscale", "original"), ("uniform", "original")):
        def difference(paired_banks, variances, first_core=None, second_core=None):
            first = quantities(paired_banks[:, 0], variances, first_core)
            second = quantities(paired_banks[:, 1], variances, second_core)
            return {name: value - second[name] for name, value in first.items()}

        paired = np.stack((banks[left], banks[right]), axis=1)
        groups = (paired, hard_variances)
        group_names = ("paired_median_banks", "old_reference")
        if core_factors is not None:
            groups += (core_factors[left], core_factors[right])
            group_names += (f"{left}_fixed_core", f"{right}_fixed_core")
        contrasts[f"{left}_minus_{right}"] = jackknife(groups, difference, group_names)
    return models, contrasts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--workers", type=int, default=3, choices=(1, 2, 3, 4))
    parser.add_argument("--core", type=Path, help="Fixed-study directory with its six held-out chains per profile")
    parser.add_argument(
        "--reference", type=Path,
        default=Path(__file__).resolve().parent.parent
        / "20261205-critical-quartic-family" / "running-estimate.json",
    )
    args = parser.parse_args()
    args.binary = args.binary.resolve()
    args.output.mkdir(parents=True, exist_ok=True)
    raw = {name: [None] * REPS for name in PROFILES}
    with ThreadPoolExecutor(args.workers) as pool:
        pending = [
            pool.submit(run_replicate, args, index, name, repeat)
            for repeat in range(REPS) for index, name in enumerate(PROFILES)
        ]
        for future in as_completed(pending):
            name, repeat, path = future.result()
            raw[name][repeat] = read_replicate(path)
            print(f"{name} replicate {repeat} complete", flush=True)
    hard_variances = reference_data(args.reference)
    core_factors = fixed_core_data(args.core) if args.core else None
    models, contrasts = summarize(raw, hard_variances, core_factors)
    report = {
        "L": 48, "R": 8, "D_side": 4, "beta": BETA,
        "burn_per_arm": BURN, "replicates": REPS, "anchors_per_replicate": ANCHORS,
        "sweeps_per_anchor_per_arm": SWEEPS,
        "root_seed": "913200000 + replicate; shared across profiles",
        "bank_seed": "914200000 + 10000*profile_index + 100*replicate; 12 consecutive words for four arms",
        "variance_source": str(args.reference),
        "factorized_T_source": str(args.core) if args.core else None,
        "hard_reference_window_variance_chain_means": hard_variances.tolist(),
        "hard_reference_window_variance": float(hard_variances.mean()),
        "hard_reference_window_variance_squared": independent_square(hard_variances),
        "reference_statistics": jackknife((hard_variances,), lambda v: {
            "V_I": v.mean(), "V_I_squared": independent_square(v),
        }),
        "weight_ess": "Kish concentration of block weights; ignores serial correlation",
        "uncertainty": "pointwise paired-replicate jackknife and Welch Student t with independent hard chains",
        "estimator": "Each block uses one uniform root; record the product of four mass means "
                     "and that product divided by the median of three full support overlap counts.",
        "scope": "One finite free box and frozen couplings. The mass estimates assume equilibrated chains.",
        "models": models, "paired_contrasts": contrasts,
    }
    write_json(args.output / "median-summary.json", report)


if __name__ == "__main__":
    main()
