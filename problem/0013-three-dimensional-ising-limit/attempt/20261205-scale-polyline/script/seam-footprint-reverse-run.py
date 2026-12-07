"""Run independent replicas of the folded single-current reverse probe."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
import io
import json
from math import ceil, fsum, sqrt
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
STEM = "seam-footprint-reverse-probe"
SIDES = (8, 12)
REPLICAS = 16
BURN = 1024
DRAWS = 4096
THIN = 3
RESIDUAL = 64
BUDGET_DRAWS = 8192
TARGET = .07
CALIBRATION_STRENGTHS = {8: (.08, .11, .14), 12: (.105, .145, .18)}
CALIBRATION_REPLICAS = 4
CALIBRATION_DRAWS = 4096
SUSCEPTIBILITY_FACTOR = .5
EXTENSION_SIDE = 16
HALF_CALIBRATION_REPLICAS = 8
INTEGER_COLUMNS = {"side", "seed", "window_size", "threshold", "draws", "activated", "events",
                   "horizon", "hole_horizon"}


def replica_seed(label):
    return int.from_bytes(sha256(label.encode()).digest()[:8], "big")


def read_rows(stream):
    return [{key: (int(value) if key in INTEGER_COLUMNS else float(value)) for key, value in row.items()}
            for row in csv.DictReader(stream, delimiter="\t")]


def run(job):
    binary, side, replica, strength, threshold = job
    label = STEM if strength is None else f"{STEM}:budget"
    seed = replica_seed(f"{label}:{side}:{replica}")
    draws = DRAWS if strength is None else BUDGET_DRAWS
    command = [binary, *map(str, (side, seed, BURN, draws, RESIDUAL, THIN))]
    if strength is not None:
        command.append(str(strength))
    if threshold is not None:
        command.append(str(threshold))
    text = subprocess.run(command, check=True, capture_output=True, text=True).stdout
    result, = read_rows(io.StringIO(text))
    if result["draws"] != draws or not 0 <= result["events"] <= result["activated"]:
        raise ValueError("invalid native result")
    if threshold is not None and result["threshold"] != threshold:
        raise ValueError("native result ignored its specified threshold")
    if strength is not None:
        result['seam_strength'] = strength
        for key in ('same', 'cross', 'anti_square', 'same_square', 'cross_square', 'anti_noise'):
            del result[key]
    return result


def calibrate_replica(job):
    binary, side, strength, replica = job
    seed = replica_seed(f"{STEM}:calibration:{side}:{strength}:{replica}")
    command = [binary, '--calibrate', *map(str, (side, seed, BURN, CALIBRATION_DRAWS, THIN, strength))]
    value = float(subprocess.run(command, check=True, capture_output=True, text=True).stdout)
    return side, strength, seed, value


def calibrate(binary, pool):
    # The half-box variance is independent of the seam strength. The full
    # strength experiment already has independent estimates of it.
    previous = json.loads((OUTPUT / f"{STEM}.json").read_text())
    baseline = {row['side']: row['estimate']['half_variance']['value'] for row in previous['results']}
    jobs = [(binary, side, strength, replica) for side, strengths in CALIBRATION_STRENGTHS.items()
            for strength in strengths for replica in range(CALIBRATION_REPLICAS)]
    samples = list(pool.map(calibrate_replica, jobs))
    strengths = {}
    pilots = []
    for side, grid in CALIBRATION_STRENGTHS.items():
        points = []
        for strength in grid:
            selected = [(seed, value / baseline[side]) for length, s, seed, value in samples
                        if length == side and s == strength]
            seeds, values = zip(*selected)
            mean = fsum(values) / len(values)
            se = sqrt(fsum((value - mean)**2 for value in values) / (len(values) * (len(values) - 1)))
            points.append((strength, mean))
            pilots.append({'side': side, 'seam_strength': strength, 'seeds': seeds,
                           'half_variance_reference': baseline[side], 'b': mean, 'replica_se': se})
        for ((lo, b_lo), (hi, b_hi)) in zip(points, points[1:]):
            if b_lo <= TARGET <= b_hi:
                strengths[side] = round(lo + (hi - lo) * (TARGET - b_lo) / (b_hi - b_lo), 6)
                break
        else:
            raise ValueError(f"calibration failed to bracket {TARGET} for L={side}: {points}")
    print(f"Calibrated seam strengths: {strengths}", flush=True)
    return strengths, pilots


def susceptibility_plan():
    reference = json.loads((OUTPUT / f"{STEM}.json").read_text())
    budget = json.loads((OUTPUT / f"{STEM}-budget.json").read_text())
    with (OUTPUT / f"{STEM}-budget.tsv").open(newline="") as stream:
        previous_rows = read_rows(stream)
    strengths = {int(side): strength for side, strength in budget["seam_strength"].items()}
    chi = {row["side"]: row["estimate"]["half_variance"]["value"] / (2 * row["window_size"])
           for row in reference["results"]}
    thresholds = {side: ceil(SUSCEPTIBILITY_FACTOR * value) for side, value in chi.items()}
    reused = {row["side"] for row in budget["results"] if row["threshold"] == thresholds[row["side"]]}
    rows = [row for row in previous_rows if row["side"] in reused]
    metadata = {"target_b": budget["target_b"], "seam_strength": strengths,
                "susceptibility_factor": SUSCEPTIBILITY_FACTOR,
                "window_susceptibility_reference": chi, "candidate_threshold": thresholds,
                "reused_budget_sides": sorted(reused)}
    return strengths, thresholds, reused, rows, metadata


def mean_se(values):
    mean = fsum(values) / len(values)
    se = sqrt(fsum((value - mean)**2 for value in values) / (len(values) * (len(values) - 1)))
    return mean, se


def calibrate_half_replica(job):
    binary, side, replica = job
    seed = replica_seed(f"{STEM}:half-calibration:{side}:{replica}")
    # One parent step with zero seam cannot start a deletion. The native
    # normalization then measures the two independent free halves.
    command = [binary, *map(str, (side, seed, 0, 1, 1, 1, 0))]
    output = subprocess.run(command, check=True, capture_output=True, text=True).stdout
    row, = read_rows(io.StringIO(output))
    return seed, row["baseline"], row["window_size"]


def calibrate_extension(binary, pool, side, beta):
    half_jobs = [(binary, side, replica) for replica in range(HALF_CALIBRATION_REPLICAS)]
    halves = list(pool.map(calibrate_half_replica, half_jobs))
    baseline, baseline_se = mean_se([value for _, value, _ in halves])
    chi = baseline / (2 * halves[0][2])
    threshold = ceil(SUSCEPTIBILITY_FACTOR * chi)

    def read_b(s):
        jobs = [(binary, side, s, replica) for replica in range(CALIBRATION_REPLICAS)]
        samples = list(pool.map(calibrate_replica, jobs))
        raw, raw_se = mean_se([value for _, _, _, value in samples])
        b = raw / baseline
        se = sqrt((raw_se / baseline)**2 + (b * baseline_se / baseline)**2)
        return {"seam_strength": s, "b": b, "replica_se": se,
                "seeds": [seed for _, _, seed, _ in samples]}

    full = read_b(beta)
    print(f"L={side}: chi_win={chi:.6f}, threshold={threshold}, b_full={full['b']:.6f}", flush=True)
    if full["b"] <= TARGET:
        raise ValueError(f"L={side} full seam estimate does not reach b={TARGET}")
    center = beta * TARGET / full["b"]
    pilot_strengths = sorted({round(min(.99 * beta, factor * center), 6) for factor in (.85, 1., 1.15)})
    pilots = [read_b(s) for s in pilot_strengths]
    points = [(0., 0.), *((pilot["seam_strength"], pilot["b"]) for pilot in pilots), (beta, full["b"])]
    for (lo, b_lo), (hi, b_hi) in zip(points, points[1:]):
        if b_lo <= TARGET <= b_hi:
            strength = round(lo + (hi - lo) * (TARGET - b_lo) / (b_hi - b_lo), 6)
            break
    else:
        raise ValueError(f"L={side} calibration failed to bracket b={TARGET}")
    print(f"L={side}: fixed s={strength}, {REPLICAS * BUDGET_DRAWS} planned parent reports", flush=True)
    metadata = {
        "side": side, "half_box_variance": baseline, "half_box_variance_replica_se": baseline_se,
        "half_box_seeds": [seed for seed, _, _ in halves], "half_box_sweeps_per_replica": 4096,
        "window_size": halves[0][2], "window_susceptibility": chi,
        "window_susceptibility_replica_se": baseline_se / (2 * halves[0][2]),
        "full_seam": full, "matched_budget_pilots": pilots,
        "pilot_draws_per_replica": CALIBRATION_DRAWS,
        "planned_main_draws": REPLICAS * BUDGET_DRAWS,
    }
    return strength, threshold, metadata


def totals(rows, key):
    return fsum(row[key] for row in rows)


def estimate(rows):
    draws = totals(rows, "draws")
    activated = totals(rows, "activated")
    events = totals(rows, "events")
    baseline = totals(rows, "baseline") / len(rows)
    parent_same = totals(rows, "parent_same") / (draws * baseline)
    parent_cross = totals(rows, "parent_cross") / (draws * baseline)
    ell0 = 1 - parent_same + parent_cross
    result = {
        "half_variance": baseline,
        "event_probability": events / draws,
        "activated_per_draw": activated / draws,
        "conditional_activation_prediction": totals(rows, "expected") / draws,
        "activation_minus_prediction": (activated - totals(rows, "expected")) / draws,
        "parent_same_side_second_moment": parent_same,
        "parent_cross_seam_second_moment": parent_cross,
        "ell0": ell0,
    }
    if activated == 0:
        return result
    probability = events / draws
    hole_loss = totals(rows, "first_hole_loss") / (events * baseline)
    excess = hole_loss - ell0
    result.update({
        "mean_seam_footprint": totals(rows, "footprint") / activated,
        "mean_visits_per_window": totals(rows, "visits") / (2 * activated),
        "mean_first_hole_loss_given_event": hole_loss,
        "hole_loss_excess_over_ell0": excess,
        "endpoint_formula_plug_in": 3 * probability / (2 * (1 - probability)) * max(excess, 0)**2,
    })
    if "same" not in rows[0]:
        return result
    same = totals(rows, "same") / (activated * baseline)
    cross = totals(rows, "cross") / (activated * baseline)
    squares = {key: totals(rows, key) / (activated * baseline**2)
               for key in ("same_square", "cross_square", "anti_square", "anti_noise")}
    return {
        **result,
        "mean_same_side_loss": same,
        "mean_cross_seam_loss": cross,
        "mean_antisymmetric_loss": same - cross,
        **squares,
        "square_retained_after_cancellation": squares["anti_square"] / squares["same_square"],
        "three_antisymmetric_square_per_draw": 3 * squares["anti_square"] * activated / draws,
    }


def report(rows):
    full = estimate(rows)
    omitted = [estimate(rows[:i] + rows[i + 1:]) for i in range(len(rows))]
    summary = {}
    for key, value in full.items():
        if any(key not in sample for sample in omitted):
            summary[key] = {"value": value, "jackknife_se": None}
            continue
        values = [sample[key] for sample in omitted]
        mean = fsum(values) / len(values)
        se = sqrt((len(values) - 1) / len(values) * fsum((v - mean)**2 for v in values))
        summary[key] = {"value": value, "jackknife_se": se}
    probability = full["event_probability"]
    event_se = summary["event_probability"]["jackknife_se"]
    return {
        "side": rows[0]["side"],
        "window_size": rows[0]["window_size"],
        "threshold": rows[0]["threshold"],
        "draws": int(totals(rows, "draws")),
        "activated": int(totals(rows, "activated")),
        "events": int(totals(rows, "events")),
        "replicas_with_events": sum(row["events"] > 0 for row in rows),
        "max_cftp_horizon": max(row["horizon"] for row in rows),
        "max_hole_cftp_horizon": max(row["hole_horizon"] for row in rows),
        "binomial_equivalent_event_ess": min(totals(rows, "draws"), probability * (1 - probability) / event_se**2)
        if event_se else None,
        "estimate": summary,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--matched-budget', action='store_true')
    modes.add_argument('--susceptibility-cutoff', action='store_true')
    modes.add_argument('--extend-susceptibility', action='store_true')
    args = parser.parse_args()
    sides = SIDES
    if args.susceptibility_cutoff:
        strengths, thresholds, reused, rows, metadata = susceptibility_plan()
        stem = f"{STEM}-budget-susceptibility"
    elif args.extend_susceptibility:
        stem = f"{STEM}-budget-susceptibility"
        with (OUTPUT / f"{stem}.tsv").open(newline="") as stream:
            rows = [row for row in read_rows(stream) if row["side"] in SIDES]
        prior = json.loads((OUTPUT / f"{stem}.json").read_text())
        keys = ("target_b", "seam_strength", "susceptibility_factor", "window_susceptibility_reference",
                "candidate_threshold", "reused_budget_sides")
        metadata = {key: prior[key] for key in keys}
        strengths = {side: prior["seam_strength"][str(side)] for side in SIDES}
        thresholds = {side: prior["candidate_threshold"][str(side)] for side in SIDES}
        reused = set(SIDES)
        sides = (*SIDES, EXTENSION_SIDE)
    else:
        strengths, thresholds, reused, rows, metadata = {}, {}, set(), [], {}
        stem = f"{STEM}-budget" if args.matched_budget else STEM
    with TemporaryDirectory() as temp:
        binary = str(Path(temp) / STEM)
        subprocess.run(["clang++", "-std=c++17", "-O3", "-Wno-return-type",
                        str(HERE / f"{STEM}.cpp"), "-o", binary], check=True)
        with ThreadPoolExecutor(max_workers=8) as pool:
            if args.matched_budget:
                strengths, pilots = calibrate(binary, pool)
                metadata = {"target_b": TARGET, "seam_strength": strengths, "calibration": pilots,
                            "calibration_draws_per_replica": CALIBRATION_DRAWS}
            if args.extend_susceptibility:
                strength, threshold, calibration = calibrate_extension(binary, pool, EXTENSION_SIDE, .221654626)
                strengths[EXTENSION_SIDE] = strength
                thresholds[EXTENSION_SIDE] = threshold
                metadata.update({"seam_strength": strengths, "candidate_threshold": thresholds,
                                 "extension_calibration": calibration})
                metadata["window_susceptibility_reference"][str(EXTENSION_SIDE)] = calibration["window_susceptibility"]
            jobs = [(binary, side, j, strengths.get(side), thresholds.get(side))
                    for side in sides if side not in reused for j in range(REPLICAS)]
            rows.extend(pool.map(run, jobs))
    with (OUTPUT / f"{stem}.tsv").open("w", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    result = {
        "beta": .221654626,
        "replicas": REPLICAS,
        "burn_sweeps": BURN,
        "thinning_sweeps": THIN,
        "normalization_sweeps_per_replica": 4096,
        "single_hole_sweeps_per_first_candidate": RESIDUAL,
        "results": [report([row for row in rows if row["side"] == side]) for side in sides],
    }
    result.update(metadata)
    if stem == STEM:
        result["residual_sweeps_per_independent_repeat"] = RESIDUAL
    (OUTPUT / f"{stem}.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
