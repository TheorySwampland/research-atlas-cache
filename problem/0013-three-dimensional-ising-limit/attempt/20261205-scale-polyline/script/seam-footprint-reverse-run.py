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
CROSS_TARGET = .275
WEIGHTED_CLEAN_SWEEPS = 8
CALIBRATION_STRENGTHS = {8: (.08, .11, .14), 12: (.105, .145, .18)}
CALIBRATION_REPLICAS = 4
CALIBRATION_DRAWS = 4096
SUSCEPTIBILITY_FACTOR = .5
EXTENSION_SIDE = 16
HALF_CALIBRATION_REPLICAS = 8
INTEGER_COLUMNS = {"side", "seed", "window_size", "threshold", "draws", "activated", "events",
                   "horizon", "hole_horizon", "weighted_reports", "max_weight", "clean_horizon"}


def replica_seed(label):
    return int.from_bytes(sha256(label.encode()).digest()[:8], "big")


def read_rows(stream):
    return [{key: (int(value) if key in INTEGER_COLUMNS else float(value)) for key, value in row.items()}
            for row in csv.DictReader(stream, delimiter="\t")]


def run(job):
    binary, side, replica, strength, threshold, native_mode = job
    label = STEM if strength is None else f"{STEM}:budget"
    seed = replica_seed(f"{label}:{side}:{replica}")
    draws = DRAWS if strength is None else BUDGET_DRAWS
    command = [binary, *map(str, (side, seed, BURN, draws, RESIDUAL, THIN))]
    if strength is not None:
        command.append(str(strength))
    if threshold is not None:
        command.append(str(threshold))
    if native_mode:
        command.append(native_mode)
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


def calibrate_replica(job, cross=False, refined=False):
    binary, side, strength, replica = job
    stage = "cross-calibration" if cross else "calibration"
    if refined:
        stage += "-refined"
    seed = replica_seed(f"{STEM}:{stage}:{side}:{strength}:{replica}")
    flag = "--calibrate-cross" if cross else "--calibrate"
    draws = BUDGET_DRAWS if refined else CALIBRATION_DRAWS
    command = [binary, flag, *map(str, (side, seed, BURN, draws, THIN, strength))]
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
    if "hole_direct" in rows[0]:
        weight = events * baseline
        direct = totals(rows, "hole_direct") / weight
        surviving = totals(rows, "hole_surviving") / weight
        direct_between = totals(rows, "hole_direct_between") / weight
        surviving_between = totals(rows, "hole_surviving_between") / weight
        result.update({
            "mean_direct_hole_loss": direct,
            "mean_surviving_hole_loss": surviving,
            "surviving_hole_loss_excess_over_ell0": surviving - ell0,
            "mean_direct_between_windows": direct_between,
            "mean_surviving_between_windows": surviving_between,
            "surviving_between_windows_fraction": surviving_between / surviving,
        })
        if "hole_repair" in rows[0]:
            repair = totals(rows, "hole_repair") / weight
            repair_between = totals(rows, "hole_repair_between") / weight
            pruning = totals(rows, "hole_pruning") / weight
            pruning_between = totals(rows, "hole_pruning_between") / weight
            parent_between = (totals(rows, "parent_same_between") - totals(rows, "parent_cross_between")) / draws
            cross_ell0 = (totals(rows, "baseline_between") / len(rows) - parent_between) / baseline
            result.update({
                "ell0_between_windows": cross_ell0,
                "surviving_between_excess_over_cross_ell0": surviving_between - cross_ell0,
                "mean_independent_repair_loss": repair,
                "independent_repair_excess_over_ell0": repair - ell0,
                "mean_independent_repair_between_windows": repair_between,
                "independent_repair_between_excess_over_cross_ell0": repair_between - cross_ell0,
                "mean_pruning_loss": pruning,
                "pruning_excess_over_ell0": pruning - ell0,
                "mean_pruning_between_windows": pruning_between,
                "pruning_between_excess_over_cross_ell0": pruning_between - cross_ell0,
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


def jackknife(rows, estimator):
    full = estimator(rows)
    omitted = [estimator(rows[:i] + rows[i + 1:]) for i in range(len(rows))]
    summary = {}
    for key, value in full.items():
        if any(key not in sample for sample in omitted):
            summary[key] = {"value": value, "jackknife_se": None}
            continue
        values = [sample[key] for sample in omitted]
        mean = fsum(values) / len(values)
        se = sqrt((len(values) - 1) / len(values) * fsum((v - mean)**2 for v in values))
        summary[key] = {"value": value, "jackknife_se": se}
    return summary


def report(rows):
    summary = jackknife(rows, estimate)
    probability = summary["event_probability"]["value"]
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


def cross_estimate(rows):
    normalizer = totals(rows, "baseline_between") / len(rows)
    draws = totals(rows, "draws")
    hits = totals(rows, "events")
    same = totals(rows, "parent_same_between") / (draws * normalizer)
    eta = totals(rows, "parent_cross_between") / (draws * normalizer)
    r0 = 1 - same + eta
    result = {"twice_s": normalizer, "eta": eta, "r0": r0, "event_probability": hits / draws}
    if hits:
        cut = totals(rows, "hole_pruning_between") / (hits * normalizer)
        result.update({"conditional_cross_pruning": cut, "conditional_cross_pruning_minus_r0": cut - r0})
        if "deep_pruning_between" in rows[0]:
            deep = totals(rows, "deep_pruning_between") / (hits * normalizer)
            single = totals(rows, "single_pruning_between") / (hits * normalizer)
            joint = deep - single
            result.update({"conditional_deep_pruning": deep, "conditional_deep_single_pruning": single,
                           "conditional_deep_joint_pruning": joint, "conditional_deep_pruning_minus_r0": deep - r0,
                           "conditional_deep_joint_pruning_minus_r0": joint - r0,
                           "unconditional_deep_single_pruning": hits / draws * single})
            if deep > 0:
                result["deep_single_pruning_fraction"] = single / deep
    return result


def cross_report(rows):
    return {"side": rows[0]["side"], "seam_strength": rows[0]["seam_strength"],
            "threshold": rows[0]["threshold"], "draws": int(totals(rows, "draws")),
            "events": int(totals(rows, "events")), "replicas": len(rows),
            "estimate": jackknife(rows, cross_estimate)}


def run_cross_replica(job):
    binary, side, replica, strength, threshold, stage = job
    seed = replica_seed(f"{STEM}:{stage}:{side}:{replica}")
    command = [binary, *map(str, (side, seed, BURN, BUDGET_DRAWS, RESIDUAL, THIN, strength, threshold)),
               "--cross-pruning"]
    text = subprocess.run(command, check=True, capture_output=True, text=True).stdout
    row, = read_rows(io.StringIO(text))
    if row["threshold"] != threshold or row["draws"] != BUDGET_DRAWS:
        raise ValueError("invalid cross-pruning result")
    row["seam_strength"] = strength
    return row


def write_cross_result(stem, rows, metadata):
    with stem.with_suffix(".tsv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    sides = sorted({row["side"] for row in rows})
    result = {"target_eta": CROSS_TARGET, "beta": .221654626, "burn_sweeps": BURN,
              "thinning_sweeps": THIN, "main_draws_per_replica": BUDGET_DRAWS,
              "hole_sweeps_per_first_candidate": RESIDUAL,
              "results": [cross_report([row for row in rows if row["side"] == side]) for side in sides],
              **metadata}
    stem.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


def run_cross_budget(binary, pool):
    beta = .221654626
    source = OUTPUT / "seam-hole-repair-probe.tsv"
    with source.open(newline="") as stream:
        existing = read_rows(stream)
    sides = sorted({row["side"] for row in existing})
    prior = {side: cross_report([row for row in existing if row["side"] == side]) for side in sides}
    original = {"source": source.name, "normalization": "direction sums divided by 2S",
                "results": list(prior.values())}
    (OUTPUT / "seam-hole-cross-budget-original.json").write_text(json.dumps(original, indent=2) + "\n")

    grids = {}
    for side, summary in prior.items():
        eta = summary["estimate"]["eta"]["value"]
        center = summary["seam_strength"] * CROSS_TARGET / eta
        grids[side] = (round(max(.001, center - .018), 6), round(min(.99 * beta, center + .018), 6), beta)
    jobs = [(binary, side, strength, replica) for side, grid in grids.items()
            for strength in grid for replica in range(CALIBRATION_REPLICAS)]
    samples = list(pool.map(lambda job: calibrate_replica(job, cross=True), jobs))
    strengths, pilots = {}, []
    for side, grid in grids.items():
        baseline = prior[side]["estimate"]["twice_s"]["value"]
        points = [(0., 0.)]
        for strength in grid:
            selected = [(seed, raw / baseline) for length, s, seed, raw in samples
                        if length == side and s == strength]
            seeds, values = zip(*selected)
            eta, se = mean_se(values)
            points.append((strength, eta))
            pilots.append({"side": side, "seam_strength": strength, "seeds": seeds,
                           "twice_s_reference": baseline, "eta": eta, "replica_se": se})
        if points[-1][1] <= CROSS_TARGET:
            raise ValueError(f"L={side} full-strength cross budget did not exceed {CROSS_TARGET}")
        for (lo, eta_lo), (hi, eta_hi) in zip(points, points[1:]):
            if eta_lo <= CROSS_TARGET <= eta_hi:
                strengths[side] = round(lo + (hi - lo) * (CROSS_TARGET - eta_lo) / (eta_hi - eta_lo), 6)
                break
    print(f"Cross-target calibration: {CROSS_TARGET}, strengths {strengths}", flush=True)
    jobs = [(binary, side, replica, strengths[side], prior[side]["threshold"], "cross-budget")
            for side in sides for replica in range(REPLICAS)]
    rows = list(pool.map(run_cross_replica, jobs))
    write_cross_result(OUTPUT / "seam-hole-cross-budget", rows,
                       {"calibration": pilots, "calibration_draws_per_replica": CALIBRATION_DRAWS})


def calibrate_cross_half(job):
    binary, side, replica = job
    seed = replica_seed(f"{STEM}:cross-half-calibration:{side}:{replica}")
    command = [binary, *map(str, (side, seed, 0, 1, 1, 1, 0., 1)), "--cross-pruning"]
    output = subprocess.run(command, check=True, capture_output=True, text=True).stdout
    row, = read_rows(io.StringIO(output))
    return side, seed, row["baseline_between"]


def refine_cross_budget(binary, pool):
    stem = OUTPUT / "seam-hole-cross-budget"
    previous = json.loads(stem.with_suffix(".json").read_text())
    revise = {row["side"]: row for row in previous["results"]
              if abs(row["estimate"]["eta"]["value"] - CROSS_TARGET) > .008}
    with stem.with_suffix(".tsv").open(newline="") as stream:
        rows = [row for row in read_rows(stream) if row["side"] not in revise]
    half_jobs = [(binary, side, j) for side in revise for j in range(24)]
    halves = list(pool.map(calibrate_cross_half, half_jobs))
    grids = {}
    for side, row in revise.items():
        eta = row["estimate"]["eta"]["value"]
        center = row["seam_strength"] * CROSS_TARGET / eta
        grids[side] = (round(center - .01, 6), round(center + .01, 6))
    jobs = [(binary, side, strength, replica) for side, grid in grids.items()
            for strength in grid for replica in range(12)]
    samples = list(pool.map(lambda job: calibrate_replica(job, cross=True, refined=True), jobs))
    strengths, pilots = {}, []
    for side, grid in grids.items():
        half_values = [(seed, value) for length, seed, value in halves if length == side]
        half_seeds, values = zip(*half_values)
        baseline, baseline_se = mean_se(values)
        points = []
        for strength in grid:
            selected = [(seed, raw) for length, s, seed, raw in samples if length == side and s == strength]
            seeds, raw_values = zip(*selected)
            raw, raw_se = mean_se(raw_values)
            eta = raw / baseline
            se = sqrt((raw_se / baseline)**2 + (eta * baseline_se / baseline)**2)
            points.append((strength, eta))
            pilots.append({"side": side, "seam_strength": strength, "eta": eta, "replica_se": se,
                           "seeds": seeds, "twice_s_reference": baseline, "twice_s_reference_se": baseline_se,
                           "half_seeds": half_seeds})
        (lo, eta_lo), (hi, eta_hi) = points
        if not eta_lo < CROSS_TARGET < eta_hi:
            raise ValueError(f"L={side} refined pilot did not bracket {CROSS_TARGET}: {points}")
        strengths[side] = round(lo + (hi - lo) * (CROSS_TARGET - eta_lo) / (eta_hi - eta_lo), 6)
    print(f"Refined cross-target strengths: {strengths}", flush=True)
    jobs = [(binary, side, j, strengths[side], row["threshold"], "cross-budget-refined")
            for side, row in revise.items() for j in range(REPLICAS)]
    rows.extend(pool.map(run_cross_replica, jobs))
    write_cross_result(OUTPUT / "seam-hole-cross-budget-refined", rows,
                       {"prior_run": stem.with_suffix(".json").name, "calibration": pilots,
                        "calibration_draws_per_replica": BUDGET_DRAWS,
                        "reused_main_sides": sorted({row["side"] for row in previous["results"]} - revise.keys())})


def run_deep_cross_budget(binary, pool):
    source = OUTPUT / "seam-hole-cross-budget-refined"
    reference = json.loads(source.with_suffix(".json").read_text())
    sweeps = reference["hole_sweeps_per_first_candidate"]
    with source.with_suffix(".tsv").open(newline="") as stream:
        prior = read_rows(stream)

    def replay(previous):
        arguments = (previous["side"], previous["seed"], reference["burn_sweeps"], previous["draws"],
                     sweeps, reference["thinning_sweeps"], previous["seam_strength"], previous["threshold"])
        command = [binary, *map(str, arguments), "--deep-cross-pruning"]
        text = subprocess.run(command, check=True, capture_output=True, text=True).stdout
        row, = read_rows(io.StringIO(text))
        row["seam_strength"] = previous["seam_strength"]
        if {key: row[key] for key in previous} != previous:
            raise ValueError("deep-pruning replay changed the reference draws")
        return row

    rows = list(pool.map(replay, prior))
    write_cross_result(OUTPUT / "seam-hole-deep-pruning", rows,
                       {"reference_run": source.with_suffix(".json").name,
                        "deep_mask": "Intersection of the first selected component with the two original windows.",
                        "single_cut": "Union of single-site separators in the original FK graph, read by lowlinks."})


def weighted_cross_estimate(rows):
    normalizer = totals(rows, "baseline_between") / len(rows)
    draws = totals(rows, "draws")
    same = totals(rows, "parent_same_between") / (draws * normalizer)
    eta = totals(rows, "parent_cross_between") / (draws * normalizer)
    r0 = 1 - same + eta
    weight = totals(rows, "weight_sum")
    result = {"twice_s": normalizer, "eta": eta, "r0": r0, "mean_parent_weight": weight / draws}
    if weight > 0:
        gamma = totals(rows, "weighted_pruning") / (weight * normalizer)
        result.update({"gamma": gamma, "gamma_minus_r0": gamma - r0})
    return result


def run_weighted_cross_budget(binary, pool):
    source = OUTPUT / "seam-hole-cross-budget-refined"
    reference = json.loads(source.with_suffix(".json").read_text())
    with source.with_suffix(".tsv").open(newline="") as stream:
        prior = read_rows(stream)

    def replay(previous):
        arguments = (previous["side"], previous["seed"], reference["burn_sweeps"], previous["draws"],
                     WEIGHTED_CLEAN_SWEEPS, reference["thinning_sweeps"], previous["seam_strength"], 1)
        command = [binary, *map(str, arguments), "--weighted-cross-pruning"]
        text = subprocess.run(command, check=True, capture_output=True, text=True).stdout
        row, = read_rows(io.StringIO(text))
        for key in ("side", "seed", "window_size", "draws", "baseline_between",
                    "parent_same_between", "parent_cross_between"):
            if row[key] != previous[key]:
                raise ValueError("weighted pruning changed its reference parent or normalization")
        row["seam_strength"] = previous["seam_strength"]
        return row

    rows = list(pool.map(replay, prior))
    stem = OUTPUT / "seam-hole-weighted-pruning"
    with stem.with_suffix(".tsv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    results = []
    for side in sorted({row["side"] for row in rows}):
        selected = [row for row in rows if row["side"] == side]
        weight = totals(selected, "weight_sum")
        results.append({"side": side, "seam_strength": selected[0]["seam_strength"], "replicas": len(selected),
                        "draws": int(totals(selected, "draws")),
                        "positive_weight_reports": int(totals(selected, "weighted_reports")),
                        "weight_sum": weight, "max_parent_weight": max(row["max_weight"] for row in selected),
                        "parent_weight_kish_ess": weight**2 / totals(selected, "weight_square_sum"),
                        "estimate": jackknife(selected, weighted_cross_estimate)})
    result = {"reference_run": source.with_suffix(".json").name, "target_eta": CROSS_TARGET,
              "weight": "Sum of n1(C)*n2(C) over all actual deletions in a parent report.",
              "clean_fk_sweeps_per_positive_report": WEIGHTED_CLEAN_SWEEPS,
              "results": results}
    stem.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--matched-budget', action='store_true')
    modes.add_argument('--susceptibility-cutoff', action='store_true')
    modes.add_argument('--extend-susceptibility', action='store_true')
    modes.add_argument('--hole-decomposition', action='store_true')
    modes.add_argument('--hole-repair', action='store_true')
    modes.add_argument('--matched-cross-budget', action='store_true')
    modes.add_argument('--refine-cross-budget', action='store_true')
    modes.add_argument('--deep-cross-pruning', action='store_true')
    modes.add_argument('--weighted-cross-pruning', action='store_true')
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
    elif args.hole_decomposition or args.hole_repair:
        prior_stem = "seam-hole-probe" if args.hole_repair else f"{STEM}-budget-susceptibility"
        prior = json.loads((OUTPUT / f"{prior_stem}.json").read_text())
        with (OUTPUT / f"{prior_stem}.tsv").open(newline="") as stream:
            prior_rows = {row["seed"]: row for row in read_rows(stream)}
        sides = tuple(row["side"] for row in prior["results"])
        strengths = {side: prior["seam_strength"][str(side)] for side in sides}
        thresholds = {side: prior["candidate_threshold"][str(side)] for side in sides}
        reused, rows = set(), []
        metadata = {"reference_run": f"{prior_stem}.json", "seam_strength": strengths,
                    "candidate_threshold": thresholds, "target_b": prior["target_b"]}
        stem = "seam-hole-repair-probe" if args.hole_repair else "seam-hole-probe"
    else:
        strengths, thresholds, reused, rows, metadata = {}, {}, set(), [], {}
        stem = f"{STEM}-budget" if args.matched_budget else STEM
    with TemporaryDirectory() as temp:
        binary = str(Path(temp) / STEM)
        subprocess.run(["clang++", "-std=c++17", "-O3", "-Wno-return-type",
                        str(HERE / f"{STEM}.cpp"), "-o", binary], check=True)
        with ThreadPoolExecutor(max_workers=8) as pool:
            if args.matched_cross_budget:
                run_cross_budget(binary, pool)
                return
            if args.refine_cross_budget:
                refine_cross_budget(binary, pool)
                return
            if args.deep_cross_pruning:
                run_deep_cross_budget(binary, pool)
                return
            if args.weighted_cross_pruning:
                run_weighted_cross_budget(binary, pool)
                return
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
            native_mode = "--repair-hole" if args.hole_repair else ("--decompose-hole" if args.hole_decomposition else "")
            jobs = [(binary, side, j, strengths.get(side), thresholds.get(side), native_mode)
                    for side in sides if side not in reused for j in range(REPLICAS)]
            rows.extend(pool.map(run, jobs))
    if args.hole_decomposition or args.hole_repair:
        for row in rows:
            previous = prior_rows[row["seed"]]
            if {key: row[key] for key in previous} != previous:
                raise ValueError("hole decomposition failed to reproduce the reference reports")
        closure = max(abs(row["hole_direct"] + row["hole_surviving"] - row["first_hole_loss"]) for row in rows)
        if closure != 0.:
            raise ValueError("hole decomposition did not reconstruct the raw magnetic loss")
        metadata["max_raw_closure_error"] = closure
    if args.hole_repair:
        metadata["repair_law"] = "Contract occupied exterior FK clusters; open each parallel class of k missing bonds independently with probability tanh(k beta)."
        metadata["pruning_law"] = "Restrict the intact free-half FK configuration to the surviving sites, using the same surviving window weights before and after."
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
