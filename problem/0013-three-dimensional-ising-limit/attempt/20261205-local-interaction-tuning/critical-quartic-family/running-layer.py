# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Tune only the new seam level at each radius, then validate the locked settings."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np
from scipy.optimize import brentq
from scipy.stats import t


START_J4 = 0.21662568390526118
RETENTION = 0.8
TOLERANCE = 0.08
BURN = 384
MIN_POOLED_ESS = 0.30
MIN_CHAIN_ESS = 0.15
PILOT_SAMPLES = {8: 1536, 16: 1280}
LOCKED_CHAINS = {8: (6, 1536), 16: (4, 1280)}


def write_json(path, value):
    temporary = path.with_suffix(".pending")
    temporary.write_text(json.dumps(value, allow_nan=False, indent=2) + "\n")
    temporary.replace(path)


def read_chain(path, sweeps, columns):
    with path.open() as file:
        header = file.readline().rstrip().split(",")
        rows = np.loadtxt(file, delimiter=",", usecols=[header.index(name) for name in columns], ndmin=2)
    if len(rows) != sweeps or not np.isfinite(rows).all():
        raise ValueError(f"Invalid chain {path}")
    return rows


def pilot_columns(levels):
    return ("Cfk", *(f"N{level}" for level in levels))


def historical_pilot(folder, scale, levels, beta):
    side, length = scale["R"], scale["L"]
    paths = sorted(folder.glob(f"production-R{side}-i0-c*.csv"))
    if len(paths) < 2:
        raise ValueError(f"Missing initial common-coupling pilot at R={side}")
    rows, jobs = [], []
    anchor = [scale["new_coupling"]] * len(levels)
    for path in paths:
        command = json.loads(path.with_suffix(".job.json").read_text())
        if (int(command[1]), int(command[2]), float(command[3])) != (length, side, beta):
            raise ValueError(f"Unexpected historical geometry or beta at {path}")
        if list(map(float, command[4].split(","))) != anchor:
            raise ValueError(f"Unexpected historical pilot strengths at {path}")
        rows.append(read_chain(path, int(command[6]), pilot_columns(levels)))
        jobs.append({"file": str(path), "command": command, "seed": int(command[-1])})
    return np.stack(rows), anchor, jobs


def run_chain(args, length, side, beta, pattern, mode, iteration, samples, columns, chain):
    phase = {"pilot": 1, "locked": 2}[mode]
    seed = 846100000 + 100000 * side + 1000 * phase + 100 * iteration + chain
    command = [
        str(args.binary), str(length), str(side), str(beta), ",".join(map(str, pattern)),
        str(BURN), str(samples), str(seed),
    ]
    path = args.output / f"{mode}-R{side}-i{iteration}-c{chain}.csv"
    job_path = path.with_suffix(".job.json")
    if job_path.exists():
        if json.loads(job_path.read_text()) != command:
            raise ValueError(f"Saved command differs at {job_path}")
    elif path.exists():
        raise ValueError(f"Missing saved command for {path}")
    else:
        write_json(job_path, command)
    if not path.exists():
        temporary = path.with_suffix(".partial")
        with temporary.open("w") as stream:
            subprocess.run(command, check=True, stdout=stream)
        temporary.replace(path)
    return read_chain(path, samples, columns), {"file": str(path), "command": command, "seed": seed}


def run_batch(pool, args, scale, beta, pattern, mode, iteration, nchain, samples, columns):
    futures = [
        pool.submit(
            run_chain, args, scale["L"], scale["R"], beta, pattern,
            mode, iteration, samples, columns, chain,
        )
        for chain in range(nchain)
    ]
    rows, jobs = zip(*(future.result() for future in futures))
    return np.stack(rows), jobs


def reweight(rows, anchor, inherited):
    covariance, counts = rows[:, :, 0], rows[:, :, 1:]
    centered = counts - counts.mean(axis=(0, 1))
    origin = np.log(np.expm1(2 * np.asarray(anchor)))

    def evaluate(strength):
        change = np.log(np.expm1(2 * np.asarray([*inherited, strength]))) - origin
        log_weights = np.sum(centered * change, axis=2)
        weights = np.exp(log_weights - log_weights.max())
        mass = weights.sum(axis=1)
        square_mass = np.square(weights).sum(axis=1)
        weighted_c = np.sum(weights * covariance, axis=1)
        total_mass = mass.sum()
        per_chain_ess = np.divide(
            mass**2, rows.shape[1] * square_mass,
            out=np.zeros_like(mass), where=square_mass > 0,
        )
        return (
            float(strength), float(weighted_c.sum() / total_mass),
            float(total_mass**2 / (covariance.size * square_mass.sum())),
            float(per_chain_ess.min()),
        )

    return evaluate


def supported(point):
    return point[2] >= MIN_POOLED_ESS and point[3] >= MIN_CHAIN_ESS


def inspect_curve(rows, anchor, inherited, beta, target):
    evaluate = reweight(rows, anchor, inherited)
    low = max(1e-6, min(beta, anchor[-1]) - 0.018)
    grid = np.unique(np.r_[anchor[-1], np.linspace(low, beta, 181)])
    points = [evaluate(strength) for strength in grid]
    valid = [point for point in points if supported(point)]
    roots = []
    for left, right in zip(points, points[1:]):
        if supported(left) and supported(right) and left[1] <= target <= right[1]:
            root = brentq(lambda strength: evaluate(strength)[1] - target, left[0], right[0])
            point = evaluate(root)
            if supported(point):
                roots.append(point)
    return {
        "cap": evaluate(beta),
        "support": [valid[0], valid[-1]] if valid else [],
        "root": max(roots, key=lambda point: point[2], default=None),
        "nearest": min(valid, key=lambda point: abs(point[1] - target), default=None),
    }


def interval(chain_means):
    n = len(chain_means)
    mean = float(np.mean(chain_means))
    se = float(np.std(chain_means, ddof=1) / np.sqrt(n))
    half_width = float(t.ppf(0.975, n - 1) * se)
    return {"estimate": mean, "se": se, "ci95": [mean - half_width, mean + half_width]}


def calibrate(pool, args, scale, inherited, beta):
    side = scale["R"]
    levels = scale["levels"]
    reference = scale["hard_training_Cfk"]
    target = RETENTION * reference
    rows, anchor, jobs = historical_pilot(args.historical, scale, levels, beta)
    old_curve = inspect_curve(rows, anchor, inherited, beta, target)
    history = [{"phase": "historical_common", "pattern": anchor, "curve": old_curve, "jobs": jobs}]

    # Anchor at the strongest admissible layer to measure the finite-volume monotone upper endpoint.
    anchor = [*inherited, beta]
    rows, jobs = run_batch(
        pool, args, scale, beta, anchor, "pilot", 0, 2, PILOT_SAMPLES[side], pilot_columns(levels),
    )
    cap_means = rows[:, :, 0].mean(axis=1)
    cap = interval(cap_means)
    curve = inspect_curve(rows, anchor, inherited, beta, target)
    history.append({"phase": "direct_cap", "pattern": anchor, "curve": curve, "jobs": jobs,
                    "chain_Cfk": cap_means.tolist(), "Cfk": cap})
    print(f"R={side} cap C={cap['estimate']:.8f}, target={target:.8f}, historical cap ESS={old_curve['cap'][2]:.3f}",
          flush=True)

    if cap["estimate"] <= target:
        chosen = curve["cap"]
        outcome = "cap_below_target_in_pilot"
    else:
        chosen = curve["root"] or old_curve["root"]
        outcome = "supported_target_root"
        candidates = [c["nearest"] for c in (curve, old_curve) if c["nearest"] is not None]
        for iteration in range(1, 4):
            if chosen is not None:
                break
            # When the target falls beyond the current supported range, move one support width
            # towards it and collect independent spins at that physical coupling.
            nearest, farthest = sorted(curve["support"], key=lambda point: abs(point[1] - target))
            direction = np.sign(target - nearest[1])
            width = abs(nearest[0] - farthest[0])
            new_strength = float(np.clip(nearest[0] + direction * width, 1e-6, beta))
            if any(new_strength == entry["pattern"][-1] for entry in history[1:]):
                break
            anchor = [*inherited, new_strength]
            rows, jobs = run_batch(
                pool, args, scale, beta, anchor, "pilot", iteration, 2, PILOT_SAMPLES[side],
                pilot_columns(levels),
            )
            curve = inspect_curve(rows, anchor, inherited, beta, target)
            history.append({"phase": "direct_centered", "pattern": anchor, "curve": curve, "jobs": jobs})
            candidates.append(curve["nearest"])
            chosen = curve["root"]
        if chosen is None:
            chosen = min(candidates, key=lambda point: abs(point[1] - target))
            outcome = "nearest_supported_point"
    pattern = [*inherited, chosen[0]]
    result = {
        "R": side, "L": scale["L"], "levels": levels,
        "midpoint_offsets": [[-level / 4, level / 4] for level in levels],
        "historical_training_Cfk": reference, "target_Cfk": target, "pattern": pattern,
        "chosen_point": chosen, "outcome": outcome, "history": history,
    }
    write_json(args.output / f"lock-R{side}.json", result)
    print(f"R={side} locked {pattern} ({outcome}), fitted retention={chosen[1]/reference:.4f}", flush=True)
    return result


def validate(pool, args, scale, beta):
    side = scale["R"]
    nchain, sweeps = LOCKED_CHAINS[side]
    rows, jobs = run_batch(pool, args, scale, beta, scale["pattern"], "locked", 0, nchain, sweeps, ("Cfk",))
    c = rows[:, :, 0]
    reference = scale["historical_training_Cfk"]
    means = c.mean(axis=1)
    retention = interval(means / reference)
    low, high = retention["ci95"]
    at_cap = scale["pattern"][-1] == beta
    return {
        "jobs": jobs, "Cfk": interval(means), "retention_against_fixed_historical_mean": retention,
        "chain_Cfk": means.tolist(),
        "chain_half_Cfk": [c[:, :sweeps // 2].mean(axis=1).tolist(), c[:, sweeps // 2:].mean(axis=1).tolist()],
        "point_within_target_band": abs(retention["estimate"] - RETENTION) <= TOLERANCE,
        "ci95_contains_target": low <= RETENTION <= high,
        "ci95_within_target_band": low >= RETENTION - TOLERANCE and high <= RETENTION + TOLERANCE,
        "cap_conclusion": (
            ("statistical_evidence_below_target" if high < RETENTION else "cap_shortfall_unresolved")
            if at_cap else "validated_below_cap"
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", required=True, type=Path)
    parser.add_argument("--historical", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--workers", choices=(1, 2), type=int, default=2)
    args = parser.parse_args()
    args.binary = args.binary.absolute()
    args.historical = args.historical.resolve()
    args.output = args.output.resolve()
    args.output.mkdir(parents=True, exist_ok=True)
    calibration_path = args.historical / "calibration.json"
    calibration = json.loads(calibration_path.read_text())
    beta = calibration["beta"]
    manifest = {
        "beta": beta, "frozen_J4": START_J4, "historical_calibration": str(calibration_path),
        "historical_training_chains": calibration["hard_training_chains"],
        "binary": str(args.binary), "binary_sha256": hashlib.sha256(args.binary.read_bytes()).hexdigest(),
        "burn": BURN, "workers": args.workers, "target_retention": RETENTION, "retention_tolerance": TOLERANCE,
        "seed_rule": "846100000 + 100000*R + 1000*phase + 100*iteration + chain; pilot=1, locked=2",
        "curve_tuple": ["new_layer_J", "Cfk", "pooled_weight_ess_fraction", "minimum_chain_weight_ess_fraction"],
        "minimum_weight_ess": [MIN_POOLED_ESS, MIN_CHAIN_ESS],
        "uncertainty": "Pointwise Student-t intervals across independent chain means; training denominator fixed.",
        "cap_interpretation": "Cfk is nondecreasing in the new ferromagnetic layer. A sampled cap below target supplies statistical evidence for a shortfall, without certifying its sign exactly.",
        "scales": [],
    }
    manifest_path = args.output / "manifest.json"
    inherited = [START_J4]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for side in (8, 16):
            scale = next(item for item in calibration["scales"] if item["R"] == side)
            locked = calibrate(pool, args, scale, inherited, beta)
            manifest["scales"].append(locked)
            write_json(manifest_path, manifest)
            locked["validation"] = validate(pool, args, locked, beta)
            write_json(manifest_path, manifest)
            retention = locked["validation"]["retention_against_fixed_historical_mean"]
            print(f"R={side} fresh retention={retention['estimate']:.4f}, CI95={retention['ci95']}", flush=True)
            inherited = locked["pattern"]


if __name__ == "__main__":
    main()
