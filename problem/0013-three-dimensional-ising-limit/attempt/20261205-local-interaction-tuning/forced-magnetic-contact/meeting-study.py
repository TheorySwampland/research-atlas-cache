# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Measure odd-current contacts and the one-edge completion bound in free boxes."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np
from scipy.stats import t


HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "critical-quartic-family"
FK_INCLUDE = HERE.parents[5] / "Topic/ising-model-cache/research/critical-3d-ising-current-numerics/work"
DESIGN = {4: (6, 384, 4096), 8: (6, 512, 3072), 16: (4, 1280, 1024)}
MODELS = ("original", "seam")
CSV_COLUMNS = ["w1", "w2", "b0", "b1", "Vfk", "bridges"]


def source_digest(path):
    # meeting.cpp included ../20261205-critical-quartic-family/ before the reorganization; hash it as it was.
    data = path.read_bytes()
    if path.name == "meeting.cpp":
        data = data.replace(b'#include "../critical-quartic-family/', b'#include "../20261205-critical-quartic-family/', 1)
    return hashlib.sha256(data).hexdigest()


def build(args):
    sources = [
        HERE / "meeting.cpp", PREVIOUS / "running-seam.cpp", PREVIOUS / "four-window-mc.cpp",
        args.fk_include / "fk.hpp",
    ]
    fingerprint = {source.name: source_digest(source) for source in sources}
    manifest = args.raw / "build.json"
    if manifest.exists():
        if json.loads(manifest.read_text()) != fingerprint:
            raise ValueError(f"Source differs from saved build in {args.raw}; use a new scratch directory")
    else:
        manifest.write_text(json.dumps(fingerprint, indent=2) + "\n")
    binary = args.raw / "meeting"
    if not binary.exists():
        subprocess.run(
            [args.compiler, "-std=c++17", "-O3", "-DNDEBUG", "-I", str(args.fk_include),
             str(HERE / "meeting.cpp"), "-o", str(binary)],
            check=True,
        )
    return binary


def run_chain(job):
    file, command = job
    metadata = file.with_suffix(".job.json")
    if metadata.exists():
        if json.loads(metadata.read_text()) != command:
            raise ValueError(f"Saved command differs at {metadata}")
    elif file.exists():
        raise ValueError(f"Missing saved command for {file}")
    else:
        metadata.write_text(json.dumps(command, indent=2) + "\n")
    if not file.exists():
        temporary = file.with_suffix(".partial")
        with temporary.open("w") as stream:
            subprocess.run(command, check=True, stdout=stream)
        temporary.replace(file)
    with file.open() as stream:
        header = stream.readline().rstrip().split(",")
        if header != CSV_COLUMNS:
            raise ValueError(f"Unexpected header in {file}")
        rows = np.loadtxt(stream, delimiter=",", ndmin=2)
    if len(rows) != int(command[6]) or not np.isfinite(rows).all():
        raise ValueError(f"Invalid rows in {file}")
    w1, w2, b0, b1, variance, bridges = rows.T
    w = w1 * w2
    valid = (
        (0 <= w1) & (w1 <= 1 + 1e-12) & (0 <= w2) & (w2 <= 1 + 1e-12)
        & (0 < variance) & (variance <= 1 + 1e-12) & ((b0 == 0) | (b0 == 1))
        & (b0 <= b1) & (b1 <= 1) & (bridges >= 0) & (bridges == np.floor(bridges))
        & ((w > 0) | (b1 == 0)) & ((w > 0) | (bridges == 0))
        & ((b0 == 0) | (bridges == 0)) & ((b1 == b0) | (bridges > 0))
    )
    if not valid.all():
        raise ValueError(f"Meeting output fails bounds in {file}")
    return np.column_stack([w1, w2, w, w * b0, w * (b1 - b0), w * b1, variance])


def commands(raw, binary, side, beta, strengths, model):
    count, burn, samples = DESIGN[side]
    result = []
    for chain in range(count):
        seed = 397011000 + 10000 * side + 1000 * MODELS.index(model) + 10 * chain
        path = raw / f"{model}-R{side}-c{chain}.csv"
        command = [
            str(binary), str(6 * side), str(side), str(beta), ",".join(map(str, strengths)),
            str(burn), str(samples), *(str(seed + j) for j in range(4)),
        ]
        result.append((path, command))
    return result


def observables(groups, model):
    selected = groups[model].mean(axis=0)
    v_original = groups["original"][:, -1].mean()
    w1, w2, w, q0, q_bridge, q1, v = selected
    return {"Vfk": v, "V_original": v_original, "C1": w1, "C2": w2, "mean_pair_weight": w,
            "p0": q0 / w, "p_bridge": q_bridge / w, "p1": q1 / w,
            "bridge_share": q_bridge / q1 if q1 > 0 else 0,
            "B0": 2 * q0 / v_original**2,
            "B_bridge": 2 * q_bridge / v_original**2,
            "B1": 2 * q1 / v_original**2}


def independent_chain_intervals(chain_means, model):
    # Preserve covariance of the hard numerator with its variance. The seam numerator
    # and hard variance instead come from disjoint chains with separate jackknife terms.
    used = {label: chain_means[label] for label in dict.fromkeys(("original", model))}
    estimate = observables(used, model)
    parts = {name: [] for name in estimate}
    dofs = []
    for label, mean in used.items():
        leave_one = [
            observables({**used, label: np.delete(mean, i, axis=0)}, model)
            for i in range(len(mean))
        ]
        dofs.append(len(mean) - 1)
        for name, entries in parts.items():
            values = np.array([rep[name] for rep in leave_one])
            entries.append((len(mean) - 1) * np.var(values))
    result = {}
    for name, point in estimate.items():
        variances = np.array(parts[name])
        total = variances.sum()
        degrees = total**2 / np.sum(variances**2 / dofs) if total > 0 else np.inf
        error = float(np.sqrt(total))
        half = float(t.ppf(0.975, degrees) * error)
        result[name] = {
            "estimate": float(point), "se": error,
            "ci95": [float(point) - half, float(point) + half],
        }
    return result


def diagnostics(samples, estimates):
    flat = samples.reshape(-1, samples.shape[-1])
    w = flat[:, 2]
    result = {
        "paired_sweeps": len(flat), "positive_pair_weight": int(np.count_nonzero(w)),
        "nominal_weight_ess": float(w.sum() ** 2 / np.square(w).sum()),
    }
    for i, name in enumerate(("p0", "p_bridge", "p1"), start=3):
        q = flat[:, i]
        linearized = q - estimates[name]["estimate"] * w
        iid_error = linearized.std(ddof=1) / (np.sqrt(len(w)) * w.mean())
        cluster_error = estimates[name]["se"]
        result[name] = {
            "positive_contributions": int(np.count_nonzero(q)),
            "nominal_contribution_ess": float(q.sum() ** 2 / np.square(q).sum()) if q.sum() > 0 else 0,
            "replicate_variance_over_iid": float((cluster_error / iid_error)**2) if iid_error > 0 else None,
        }
    return result


def save(args, scales, raw_results):
    report = {
        "normalization": "2 E[w1 w2 b] / V_original^2, with V_original estimated in the fresh original-model cohort",
        "uncertainty": "Pointwise 95% t intervals from independent delete-one paired trajectories, with separate original and seam jackknife contributions where applicable.",
        "ess": "Nominal weight ESS ignores autocorrelation; paired-trajectory intervals use independence across replicates.",
        "radii": scales,
    }
    (args.raw / "summary.json").write_text(json.dumps(report, allow_nan=False, indent=2) + "\n")
    if args.output is not None:
        with args.output.open("w") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(raw_results[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(raw_results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path, help="scratch directory for raw curves and chain metadata")
    parser.add_argument("--output", type=Path, help="compact CSV summary")
    parser.add_argument("--sizes", type=int, nargs="+", choices=DESIGN, default=(4, 8))
    parser.add_argument("--workers", type=int, choices=range(1, 7), default=6)
    parser.add_argument("--compiler", default="clang++")
    parser.add_argument("--fk-include", type=Path, default=FK_INCLUDE)
    args = parser.parse_args()
    args.raw = args.raw.absolute()
    args.raw.mkdir(parents=True, exist_ok=True)
    binary = build(args)
    settings = json.loads((PREVIOUS / "running-setting.json").read_text())
    beta = settings["beta"]
    summary, csv_rows = [], []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for side in sorted(set(args.sizes)):
            scale = next(r for r in settings["scales"] if r["R"] == side)
            seam = scale["seam"]["bond_strengths"]
            by_model = {"original": [beta] * len(seam), "seam": seam}
            jobs = {model: commands(args.raw, binary, side, beta, strengths, model)
                    for model, strengths in by_model.items()}
            futures = {model: [pool.submit(run_chain, job) for job in batch]
                       for model, batch in jobs.items()}
            raw = {model: np.stack([future.result() for future in batch])
                   for model, batch in futures.items()}
            mean = {model: rows.mean(axis=1) for model, rows in raw.items()}
            record = {"L": 6 * side, "R": side, "models": {}}
            for model, data in raw.items():
                intervals = independent_chain_intervals(mean, model)
                quality = diagnostics(data, intervals)
                strengths = by_model[model]
                record["models"][model] = {
                    "strengths": strengths, "chain_mean": mean[model].tolist(),
                    "chain_jobs": [command for _, command in jobs[model]],
                    "diagnostics": quality, "statistics": intervals,
                }
                n, burn, samples = DESIGN[side]
                row = {
                    "L": 6 * side, "R": side, "model": model, "J": ";".join(map(str, strengths)),
                    "paired_chains": n, "burn": burn, "pairs_per_chain": samples,
                    "positive_pair_weight": quality["positive_pair_weight"],
                    "nominal_weight_ess": quality["nominal_weight_ess"],
                    "positive_odd": quality["p0"]["positive_contributions"],
                    "positive_bridge_increment": quality["p_bridge"]["positive_contributions"],
                    "nominal_odd_ess": quality["p0"]["nominal_contribution_ess"],
                    "nominal_bridge_ess": quality["p_bridge"]["nominal_contribution_ess"],
                    "nominal_one_bridge_ess": quality["p1"]["nominal_contribution_ess"],
                }
                for name, estimate in intervals.items():
                    row[name] = estimate["estimate"]
                    row[f"{name}_lo"] = estimate["ci95"][0]
                    row[f"{name}_hi"] = estimate["ci95"][1]
                csv_rows.append(row)
                print(f"R={side} {model} p0={row['p0']:.4f} + bridge={row['p_bridge']:.4f} "
                      f"p1={row['p1']:.4f} B1={row['B1']:.7f} ESS={row['nominal_weight_ess']:.0f}", flush=True)
            summary.append(record)
            save(args, summary, csv_rows)


if __name__ == "__main__":
    main()
