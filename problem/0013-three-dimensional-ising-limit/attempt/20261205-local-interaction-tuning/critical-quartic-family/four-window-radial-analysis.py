# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Match the radial run to the hard Ising energy means and compare four windows."""

import argparse
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.stats import t


ANALYSIS = runpy.run_path(str(Path(__file__).with_name("four-window-analysis.py")))
ENERGIES = ("E1", "E2", "Eax")
COLUMNS = (*ENERGIES, "V", "C", "W", "Vfk", "Cfk", "Wfk")
COUPLINGS = ("delta_k1", "delta_k2", "delta_kax")


def discover(folder):
    cases = {}
    for path in sorted(folder.glob("*.csv")):
        match = ANALYSIS["CHAIN_NAME"].fullmatch(path.name)
        if match and match[1] == "f":
            _, size, window, chain_id = match.groups()
            chains = cases.setdefault((int(size), int(window)), {})
            index = int(chain_id)
            if index in chains:
                raise ValueError(f"duplicate chain id in {chains[index]} and {path}")
            chains[index] = path
    return cases


def read_chain(path):
    with path.open(encoding="utf-8-sig") as file:
        header = tuple(name.strip() for name in file.readline().strip().split(","))
        if any(header.count(name) != 1 for name in COLUMNS):
            raise ValueError(f"{path}: expected one column for each of {COLUMNS}")
        indices = [header.index(name) for name in COLUMNS]
        try:
            data = np.loadtxt(file, delimiter=",", usecols=indices, ndmin=2)
        except ValueError as error:
            raise ValueError(f"{path}: {error}") from error
    if not data.size or not np.isfinite(data).all():
        raise ValueError(f"{path}: expected a nonempty table of finite values")
    return data


def energy_dict(values):
    return dict(zip(ENERGIES, values))


def estimate(hard, radial, min_ess, min_fraction):
    hard_mean = hard[:, :3].mean(axis=0)
    raw_energy = radial[:, :3]
    raw_mean = raw_energy.mean(axis=0)
    scale = raw_energy.std(axis=0)
    hard_spin, _ = ANALYSIS["deficit"](hard[:, 3:6].mean(axis=0))
    hard_fk, _ = ANALYSIS["deficit"](hard[:, 6:9].mean(axis=0))
    radial_spin, _ = ANALYSIS["deficit"](radial[:, 3:6].mean(axis=0))
    radial_fk, _ = ANALYSIS["deficit"](radial[:, 6:9].mean(axis=0))
    values = {
        "d_hard_fk": hard_fk,
        "d_hard_spin": hard_spin,
        "d_radial_raw_fk": radial_fk,
        "d_radial_raw_spin": radial_spin,
    }
    diagnostics = {
        "target_energy_mean": energy_dict(hard_mean),
        "raw_energy_mean": energy_dict(raw_mean),
        "raw_energy_sd": energy_dict(scale),
    }
    try:
        if np.any(scale == 0):
            raise ValueError("all three radial energies must vary")
        if np.any(hard_mean <= raw_energy.min(axis=0)) or np.any(hard_mean >= raw_energy.max(axis=0)):
            raise ValueError("hard target lies outside the interior of a sampled radial energy range")
        energy = (raw_energy - hard_mean) / scale
        offset, weight, residual = ANALYSIS["calibrate"](
            energy, np.zeros(len(radial)), np.zeros(len(ENERGIES)),
        )
    except (ValueError, np.linalg.LinAlgError) as error:
        diagnostics.update(status="fit_failed", reason=str(error))
        return values, diagnostics

    reweighted_moments = np.einsum("n,ni->i", weight, radial[:, 3:6])
    reweighted_spin, _ = ANALYSIS["deficit"](reweighted_moments)
    adjustment = reweighted_spin - radial_spin
    calibrated = radial_fk + adjustment
    values.update(
        d_radial_reweighted_spin=reweighted_spin,
        delta_radial_reweight=adjustment,
        d_radial_calibrated=calibrated,
        delta_radial_minus_hard=calibrated - hard_fk,
    )
    values.update(zip(COUPLINGS, offset / scale))
    ess = 1 / np.einsum("n,n->", weight, weight)
    fraction = ess / len(weight)
    overlap = ess >= min_ess and fraction >= min_fraction
    diagnostics.update(
        status="matched" if overlap else "low_overlap",
        matched_energy_mean=energy_dict(hard_mean + scale * residual),
        match_residual=energy_dict(scale * residual),
        match_residual_in_radial_sd=energy_dict(residual),
        weight_ess=ess,
        weight_ess_fraction=fraction,
        max_normalized_weight=weight.max(),
    )
    return values, diagnostics


def jackknife(hard_chains, radial_chains, estimates, min_ess, min_fraction):
    # Each omitted pair contributes one chain from each independent ensemble.
    hard, radial = list(hard_chains.values()), list(radial_chains.values())
    count = len(hard)
    replicates = []
    minimum_ess = np.inf
    minimum_fraction = np.inf
    for i in range(count):
        result, diagnostics = estimate(
            np.concatenate(hard[:i] + hard[i + 1:]),
            np.concatenate(radial[:i] + radial[i + 1:]),
            min_ess, min_fraction,
        )
        if diagnostics["status"] != "matched":
            return None, {
                "status": "jackknife_unreliable",
                "failed_pair": [list(hard_chains)[i], list(radial_chains)[i]],
                "calibration": diagnostics,
            }
        minimum_ess = min(minimum_ess, diagnostics["weight_ess"])
        minimum_fraction = min(minimum_fraction, diagnostics["weight_ess_fraction"])
        replicates.append([result[name] for name in estimates])
    replicates = np.asarray(replicates)
    centered = replicates - replicates.mean(axis=0)
    se = np.sqrt((count - 1) / count * np.sum(centered**2, axis=0))
    return dict(zip(estimates, se)), {
        "status": "available",
        "chain_pairs": list(zip(hard_chains, radial_chains)),
        "min_delete_pair_weight_ess": minimum_ess,
        "min_delete_pair_weight_ess_fraction": minimum_fraction,
    }


def summarize(case, hard_paths, radial_paths, options):
    size, window = case
    hard = {i: read_chain(path) for i, path in sorted(hard_paths.items())}
    radial = {i: read_chain(path) for i, path in sorted(radial_paths.items())}
    resampling = {"status": "missing_hard_case"}
    calibration = {"status": "missing_hard_case"}
    se = None
    if hard:
        values, calibration = estimate(
            np.concatenate(list(hard.values())), np.concatenate(list(radial.values())),
            options.min_ess, options.min_ess_fraction,
        )
        if calibration["status"] != "matched":
            resampling = {"status": calibration["status"]}
        elif options.point_only:
            resampling = {"status": "point_only"}
        elif len(hard) != len(radial) or len(hard) < 2:
            resampling = {"status": "requires_equal_chain_counts_of_at_least_two"}
        else:
            se, resampling = jackknife(hard, radial, values, options.min_ess, options.min_ess_fraction)
    else:
        pooled = np.concatenate(list(radial.values()))
        values = {
            "d_radial_raw_fk": ANALYSIS["deficit"](pooled[:, 6:9].mean(axis=0))[0],
            "d_radial_raw_spin": ANALYSIS["deficit"](pooled[:, 3:6].mean(axis=0))[0],
        }

    estimates = {}
    critical = t.ppf(.975, len(hard) - 1) if se is not None else None
    for name, value in values.items():
        error = se[name] if se is not None else None
        ci = [value - critical * error, value + critical * error] if error is not None else None
        estimates[name] = {"estimate": value, "se": error, "ci95": ci}
    return {
        "bc": "f",
        "L": size,
        "R": window,
        "hard_chain_ids": list(hard),
        "hard_sweeps_per_chain": [len(chain) for chain in hard.values()],
        "radial_chain_ids": list(radial),
        "radial_sweeps_per_chain": [len(chain) for chain in radial.values()],
        "calibration": calibration,
        "resampling": resampling,
        "estimates": estimates,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base_dir", type=Path, help="directory of hard-model chain CSVs")
    parser.add_argument("radial_dir", type=Path, help="directory of radial-model chain CSVs")
    parser.add_argument("--point-only", action="store_true", help="skip the delete-pair refits")
    parser.add_argument("--min-ess", type=float, default=50, help="minimum nominal radial weight ESS")
    parser.add_argument("--min-ess-fraction", type=float, default=.05,
                        help="minimum radial weight ESS as a fraction of retained sweeps")
    args = parser.parse_args()
    if not args.base_dir.is_dir() or not args.radial_dir.is_dir():
        parser.error("both input directories must exist")
    if not np.isfinite(args.min_ess) or args.min_ess < 1 or not 0 <= args.min_ess_fraction <= 1:
        parser.error("minimum ESS must be finite and at least one, and its fraction must be in [0,1]")
    try:
        hard_cases = discover(args.base_dir)
        radial_cases = discover(args.radial_dir)
    except ValueError as error:
        parser.error(str(error))
    if not radial_cases or not hard_cases:
        parser.error("both directories must contain free-boundary chain files")
    results = []
    for case, radial_paths in sorted(radial_cases.items()):
        try:
            results.append(summarize(case, hard_cases.get(case, {}), radial_paths, args))
        except (ValueError, OSError, np.linalg.LinAlgError) as error:
            parser.error(f"f-L{case[0]}-R{case[1]}: {error}")

    print(json.dumps({
        "radial_z_assumed": 1 / 12,
        "coupling_offsets_relative_to": "radial input run",
        "minimum_weight_ess": args.min_ess,
        "minimum_weight_ess_fraction": args.min_ess_fraction,
        "weight_ess": "Kish effective sample size before accounting for time autocorrelation",
        "uncertainty": "delete-one chain pair with pointwise Student-t intervals; ensembles independent",
        "cases": results,
    }, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
