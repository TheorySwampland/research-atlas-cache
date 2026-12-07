"""Calibrate and probe larger free parents at the same normalized seam budget."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
from io import StringIO
import json
from math import fsum, sqrt
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from time import perf_counter


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
STEM = "seam-hole-large"
SIDES = (24, 32)
BETA = .221654626
TARGET = .275
PILOT_REPLICAS = 8
PILOT_DRAWS = 1024
BURN = 1024
THIN = 2
BATCHES = (1, 2, 3)
MAIN_REPLICAS = 8
MAIN_DRAWS = 1024
CROSS_BLOCK = 32
STRAIGHT_PAIRS = 2048
CROSS_PAIRS = 8
HITS = ("direct", "projected", "off_face", "off_terminals", "surviving_terminals")


def seed(label):
    return int.from_bytes(sha256(f"{STEM}:{label}".encode()).digest()[:8], "big")


def native(binary, mode, side, replica_seed, draws, strength, *extra, burn=BURN, thin=THIN):
    command = [binary, mode, *map(str, (side, replica_seed, burn, draws, thin, strength, *extra))]
    start = perf_counter()
    output = subprocess.run(command, check=True, capture_output=True, text=True).stdout
    row, = csv.DictReader(StringIO(output), delimiter="\t")
    floats = {"variance", "cross_block_square", "cross_first_square", "cross_second_square"}
    floats.update(f"cross_{hit}" for hit in HITS)
    data = {key: (float(value) if key in floats else int(value)) for key, value in row.items()}
    return {**data, "seam_strength": strength, "seconds": perf_counter() - start}


def pilot(job):
    binary, side, strength, replica = job
    return native(binary, "--pilot", side, seed(f"pilot:{side}:{strength}:{replica}"), PILOT_DRAWS, strength)


def mean_se(values):
    mean = fsum(values) / len(values)
    return mean, sqrt(fsum((value - mean)**2 for value in values) / (len(values) * (len(values) - 1)))


def estimate_eta(rows, reference):
    twice_b, b_se = mean_se([row["cross"] / row["draws"] for row in rows])
    twice_s, s_se = mean_se([row["same"] / row["draws"] for row in reference])
    eta = twice_b / twice_s
    return {"eta": eta, "replica_se": sqrt((b_se / twice_s)**2 + (eta * s_se / twice_s)**2),
            "twice_s": twice_s, "twice_s_se": s_se, "twice_b": twice_b, "twice_b_se": b_se}


def write_table(path, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def calibrate(binary, pool):
    start = perf_counter()
    jobs = [(binary, side, strength, j) for side in SIDES for strength in (0., BETA) for j in range(PILOT_REPLICAS)]
    original = list(pool.map(pilot, jobs))
    initial_seconds = perf_counter() - start
    reference = {side: [row for row in original if row["side"] == side and row["seam_strength"] == 0.] for side in SIDES}
    complete = {side: estimate_eta([row for row in original if row["side"] == side and row["seam_strength"] == BETA],
                                   reference[side]) for side in SIDES}
    print(f"Full seam pilot after {initial_seconds:.1f}s: {complete}", flush=True)
    grids = {}
    for side, full in complete.items():
        if full["eta"] < TARGET:
            continue
        center = BETA * TARGET / full["eta"]
        grids[side] = (round(.78 * center, 6), round(min(.99 * BETA, 1.22 * center), 6))
    start_grid = perf_counter()
    jobs = [(binary, side, strength, j) for side, grid in grids.items() for strength in grid for j in range(PILOT_REPLICAS)]
    extra = list(pool.map(pilot, jobs))
    strengths, estimates = {}, {}
    for side, grid in grids.items():
        points = [(0., {"eta": 0.})]
        points.extend((s, estimate_eta([row for row in extra if row["side"] == side and row["seam_strength"] == s],
                                      reference[side])) for s in grid)
        points.append((BETA, complete[side]))
        estimates[side] = [dict(seam_strength=s, **value) for s, value in points]
        for (lo, a), (hi, b) in zip(points, points[1:]):
            if a["eta"] <= TARGET <= b["eta"]:
                strengths[side] = round(lo + (hi - lo) * (TARGET - a["eta"]) / (b["eta"] - a["eta"]), 6)
                break
    result = {"target_eta": TARGET, "beta": BETA, "replicas": PILOT_REPLICAS,
              "draws_per_replica": PILOT_DRAWS, "thinning_sweeps": THIN, "burn_sweeps": BURN,
              "full_strength_estimates": complete, "interpolation_points": estimates,
              "frozen_strengths": strengths, "full_pilot_wall_seconds": initial_seconds,
              "grid_wall_seconds": perf_counter() - start_grid}
    path = OUTPUT / f"{STEM}-pilot"
    write_table(path.with_suffix(".tsv"), original + extra)
    path.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


def refine(binary, pool):
    source = OUTPUT / f"{STEM}-pilot"
    old = json.loads(source.with_suffix(".json").read_text())
    with source.with_suffix(".tsv").open(newline="") as stream:
        original = [{k: float(v) for k, v in row.items()} for row in csv.DictReader(stream, delimiter="\t")]
    grids = {int(k): (s, min(BETA, round(s + .018, 6))) for k, s in old["frozen_strengths"].items()}
    start = perf_counter()
    jobs = [(binary, side, strength, j) for side, grid in grids.items() for strength in grid for j in range(PILOT_REPLICAS)]
    rows = list(pool.map(pilot, jobs))
    strengths, estimates = {}, {}
    for side, grid in grids.items():
        reference = [row for row in original if row["side"] == side and row["seam_strength"] == 0.]
        points = {p["seam_strength"]: p for p in old["interpolation_points"][str(side)]}
        for s in grid:
            points[s] = dict(seam_strength=s, **estimate_eta([row for row in rows if row["side"] == side
                                                            and row["seam_strength"] == s], reference))
        coordinates = sorted(points.items())
        estimates[side] = [value for _, value in coordinates]
        for (lo, a), (hi, b) in zip(coordinates, coordinates[1:]):
            if a["eta"] <= TARGET <= b["eta"]:
                strengths[side] = round(lo + (hi - lo) * (TARGET - a["eta"]) / (b["eta"] - a["eta"]), 6)
                break
    result = {"source": source.with_suffix(".json").name, "target_eta": TARGET, "beta": BETA,
              "replicas": PILOT_REPLICAS, "draws_per_replica": PILOT_DRAWS, "local_grids": grids,
              "full_strength_estimates": old["full_strength_estimates"], "interpolation_points": estimates,
              "frozen_strengths": strengths, "refinement_wall_seconds": perf_counter() - start}
    path = OUTPUT / f"{STEM}-calibrated"
    write_table(path.with_suffix(".tsv"), rows)
    path.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


def calibration_stage(binary, pool, side, label, strengths, replicas, draws, burn):
    start = perf_counter()
    jobs = [(s, rep) for s in strengths for rep in range(replicas)]

    def run(job):
        strength, replica = job
        row = native(binary, "--pilot", side, seed(f"extended:{label}:{side}:{strength}:{replica}"),
                     draws, strength, burn=burn, thin=1)
        return {**row, "stage": label}
    return list(pool.map(run, jobs)), perf_counter() - start


def extended_seam_calibration(binary, pool, side):
    pilot_replicas, pilot_draws, burn = 6, 768, 512
    main_replicas, main_draws = 8, 1024

    def stage(label, strengths, replicas, draws):
        return calibration_stage(binary, pool, side, label, strengths, replicas, draws, burn)

    rows, full_seconds = stage("reachability", (0., BETA), pilot_replicas, pilot_draws)
    reference = [row for row in rows if row["seam_strength"] == 0.]
    full = estimate_eta([row for row in rows if row["seam_strength"] == BETA], reference)
    print(f"L={side} full pilot ({full_seconds:.1f}s): {full}", flush=True)
    grid_seconds = 0.
    points = {0.: {"eta": 0.}, BETA: full}
    frozen = None
    if full["eta"] >= TARGET:
        grid = (.105, .145)
        added, grid_seconds = stage("calibration", grid, pilot_replicas, pilot_draws)
        rows.extend(added)
        for s in grid:
            points[s] = estimate_eta([row for row in added if row["seam_strength"] == s], reference)
        extra = .08 if points[grid[0]]["eta"] > TARGET else (.17 if points[grid[1]]["eta"] < TARGET else None)
        if extra:
            added, extra_seconds = stage("calibration-extension", (extra,), pilot_replicas, pilot_draws)
            grid_seconds += extra_seconds
            rows.extend(added)
            points[extra] = estimate_eta(added, reference)
        sorted_points = sorted(points.items())
        for (lo, a), (hi, b) in zip(sorted_points, sorted_points[1:]):
            if a["eta"] <= TARGET <= b["eta"]:
                frozen = round(lo + (hi - lo) * (TARGET - a["eta"]) / (b["eta"] - a["eta"]), 6)
                break
    elif full["eta"] + 2 * full["replica_se"] >= TARGET:
        frozen = BETA
    result = {"side": side, "target_eta": TARGET, "beta": BETA, "frozen_strength": frozen,
              "full_strength": full, "pilot_replicas_per_strength": pilot_replicas,
              "pilot_draws_per_replica": pilot_draws, "burn_sweeps": burn, "thinning_sweeps": 1,
              "interpolation_points": [dict(seam_strength=s, **v) for s, v in sorted(points.items())],
              "full_seconds": full_seconds, "grid_seconds": grid_seconds}
    path = OUTPUT / f"{STEM}-L{side}-calibrated"
    write_table(path.with_suffix(".tsv"), rows)
    path.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(f"L={side} frozen s={frozen}, pilot points={points}", flush=True)
    if frozen is not None:
        held, holdout_seconds = stage("independent-check", (frozen,), main_replicas, main_draws)
        rows.extend(held)
        result.update({"independent_check": estimate_eta(held, reference), "check_seconds": holdout_seconds,
                       "check_replicas": main_replicas, "check_draws_per_replica": main_draws})
        write_table(path.with_suffix(".tsv"), rows)
        path.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2), flush=True)


def revise_extended_calibration(binary, pool):
    side, trial, burn, draws = 48, .110, 512, 1024
    probe_replicas, check_replicas = 8, 10
    source = OUTPUT / f"{STEM}-L{side}-calibrated.json"
    original = json.loads(source.read_text())
    prior_check = original["independent_check"]
    prior_s = original["frozen_strength"]
    rows, probe_seconds = calibration_stage(binary, pool, side, "revision-local", (0., trial),
                                             probe_replicas, draws, burn)
    local = estimate_eta([row for row in rows if row["seam_strength"] == trial],
                         [row for row in rows if row["seam_strength"] == 0.])
    prior_eta = prior_check["twice_b"] / local["twice_s"]
    span = prior_s - trial
    slope = (prior_eta - local["eta"]) / span
    slope_se = sqrt((prior_check["twice_b_se"]**2 + local["twice_b_se"]**2)
                    / (span * local["twice_s"])**2
                    + (slope * local["twice_s_se"] / local["twice_s"])**2)
    full_eta = original["full_strength"]["twice_b"] / local["twice_s"]
    points = ((0., 0.), (trial, local["eta"]), (prior_s, prior_eta), (BETA, full_eta))
    for (lo, a), (hi, b) in zip(points, points[1:]):
        if a <= TARGET <= b:
            frozen = round(lo + (hi - lo) * (TARGET - a) / (b - a), 6)
            break
    else:
        raise ValueError(f"L={side} revision failed to bracket target: {points}")

    result = {"side": side, "target_eta": TARGET, "source": source.name, "previous_strength": prior_s,
              "previous_independent_check": prior_check, "local_trial_strength": trial, "local_trial": local,
              "local_slope": slope, "local_slope_se": slope_se, "bracket": (lo, hi),
              "frozen_strength": frozen, "new_pilot_seconds": probe_seconds,
              "new_pilot_replicas_per_strength": probe_replicas, "draws_per_replica": draws,
              "burn_sweeps": burn, "thinning_sweeps": 1}
    path = OUTPUT / f"{STEM}-L{side}-revised"
    write_table(path.with_suffix(".tsv"), rows)
    path.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(f"L={side} revised frozen s={frozen}, pilot points={points}, slope={slope} +/- {slope_se}", flush=True)

    check, check_seconds = calibration_stage(binary, pool, side, "revision-new-holdout", (0., frozen),
                                             check_replicas, draws, burn)
    held = estimate_eta([row for row in check if row["seam_strength"] == frozen],
                        [row for row in check if row["seam_strength"] == 0.])
    result.update({"independent_check": held, "check_seconds": check_seconds,
                   "check_replicas_per_strength": check_replicas})
    write_table(path.with_suffix(".tsv"), rows + check)
    path.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2), flush=True)


def main_replica(job):
    binary, side, batch, replica, strength, phase = job
    row = native(binary, "--main", side, seed(f"main:{side}:{batch}:{replica}"), MAIN_DRAWS,
                 strength, CROSS_BLOCK, STRAIGHT_PAIRS, CROSS_PAIRS)
    return {**row, "batch": batch, "replica": replica, "phase": phase}


def total(rows, column):
    return fsum(row[column] for row in rows)


def magnetics(rows, reference_s):
    parents = total(rows, "draws")
    sites = rows[0]["window_size"]
    straight_weight = fsum(row["left_weight"] * row["right_weight"] for row in rows)
    straight_parent_combinations = fsum(row["draws"]**2 for row in rows)
    cross_weight = total(rows, "cross_mass")
    cross_parent_combinations = total(rows, "cross_combinations")
    result = {
        "eta": total(rows, "twice_b") / (2 * parents * reference_s),
        "variance": total(rows, "variance") / (2 * parents * sites**2),
        "q_left": total(rows, "left_weight") / (parents * sites),
        "q_right": total(rows, "right_weight") / (parents * sites),
        "straight_magnetic_weight": straight_weight / (straight_parent_combinations * sites**2),
        "cross_magnetic_weight": cross_weight / (cross_parent_combinations * sites**2),
    }
    if straight_weight:
        result["cross_to_straight_magnetic_weight"] = result["cross_magnetic_weight"] / result["straight_magnetic_weight"]
    for hit in HITS:
        if straight_weight:
            weighted = fsum(row["left_weight"] * row["right_weight"] * row[f"straight_{hit}"] / row["straight_draws"]
                            for row in rows if row["straight_draws"])
            result[f"straight_{hit}"] = weighted / straight_weight
        if cross_weight:
            result[f"cross_{hit}"] = total(rows, f"cross_{hit}") / cross_weight
    for pairing in ("straight", "cross"):
        if f"{pairing}_direct" in result:
            result[f"{pairing}_certificate"] = 2 * result[f"{pairing}_magnetic_weight"] * result[f"{pairing}_direct"]
    return result


def compare(pairs, reference_s):
    original, tuned = zip(*pairs)
    original_stats, tuned_stats = magnetics(original, reference_s), magnetics(tuned, reference_s)
    variance = original_stats["variance"]
    result = {"original_variance": variance}
    for label, stats in (("original", original_stats), ("tuned", tuned_stats)):
        result.update({f"{label}_{key}": value for key, value in stats.items() if key != "variance"})
        for pairing in ("straight", "cross"):
            if f"{pairing}_certificate" in stats:
                result[f"{label}_{pairing}_certificate_original_variance_units"] = stats[f"{pairing}_certificate"] / variance**2
    comparison = ["straight_magnetic_weight", "cross_magnetic_weight", "straight_direct", "cross_direct",
                  "straight_certificate", "cross_certificate", "straight_certificate_original_variance_units",
                  "cross_certificate_original_variance_units"]
    for key in comparison:
        a, b = result.get(f"original_{key}"), result.get(f"tuned_{key}")
        if a is not None and b is not None:
            result[f"difference_{key}"] = b - a
            if a != 0:
                result[f"ratio_{key}"] = b / a
    return result


def report_main(rows, pilot):
    lookup = {(row["side"], row["batch"], row["replica"], row["phase"]): row for row in rows}
    results = []
    for side in sorted({row["side"] for row in rows}):
        pairs = [(row, lookup[(side, row["batch"], row["replica"], "tuned")])
                 for row in rows if row["side"] == side and row["phase"] == "original"]
        baseline = pilot["full_strength_estimates"][str(side)]
        reference_s, reference_se = baseline["twice_s"], baseline["twice_s_se"]
        values = compare(pairs, reference_s)
        omitted = [compare(pairs[:j] + pairs[j + 1:], reference_s) for j in range(len(pairs))]
        estimate = {}
        for key, value in values.items():
            if any(key not in item for item in omitted):
                estimate[key] = {"value": value, "jackknife_se": None}
                continue
            v = [item[key] for item in omitted]
            center = fsum(v) / len(v)
            se = sqrt((len(v) - 1) / len(v) * fsum((x - center)**2 for x in v))
            if key.endswith("_eta"):
                se = sqrt(se**2 + (value * reference_se / reference_s)**2)
            estimate[key] = {"value": value, "jackknife_se": se}
        diagnostics = {}
        for phase, selected in zip(("original", "tuned"), zip(*pairs)):
            mass = total(selected, "cross_mass")
            diagnostics[phase] = {
                "parents_per_source_pool": int(total(selected, "draws")),
                "straight_positive_parents": [int(total(selected, column)) for column in ("left_positive", "right_positive")],
                "straight_parent_kish_ess": [total(selected, f"{label}_weight")**2 / total(selected, f"{label}_weight_square")
                                             for label in ("left", "right")],
                "straight_reused_pair_draws": int(total(selected, "straight_draws")),
                "cross_positive_blocks": int(total(selected, "cross_positive_blocks")),
                "cross_parent_kish_ess": [mass**2 / total(selected, f"cross_{label}_square") if mass else None
                                          for label in ("first", "second")],
                "cross_block_kish_ess": mass**2 / total(selected, "cross_block_square") if mass else None,
                "cross_conditional_pair_draws": int(total(selected, "cross_draws")),
            }
        results.append({"side": side, "tuned_strength": pairs[0][1]["seam_strength"], "independent_replica_pairs": len(pairs),
                        "estimate": estimate, "diagnostics": diagnostics})
    return results


def measure_main(binary, pool, side, batch):
    pilot = json.loads((OUTPUT / f"{STEM}-calibrated.json").read_text())
    strength = pilot["frozen_strengths"][str(side)]
    jobs = [(binary, side, batch, j, s, label) for s, label in ((BETA, "original"), (strength, "tuned"))
            for j in range(MAIN_REPLICAS)]
    start = perf_counter()
    rows = list(pool.map(main_replica, jobs))
    elapsed = perf_counter() - start
    stem = OUTPUT / f"{STEM}-L{side}-batch{batch}"
    write_table(stem.with_suffix(".tsv"), rows)
    result = {"side": side, "batch": batch, "planned_batches": BATCHES, "replicas_per_batch": MAIN_REPLICAS,
              "parents_per_replica_and_source": MAIN_DRAWS, "cross_parent_block": CROSS_BLOCK,
              "straight_pair_draws_per_replicate": STRAIGHT_PAIRS, "cross_pair_draws_per_positive_block": CROSS_PAIRS,
              "wall_seconds": elapsed, "results": report_main(rows, pilot)}
    stem.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


def summarize_main():
    pilot = json.loads((OUTPUT / f"{STEM}-calibrated.json").read_text())
    batches, rows = [], []
    integers = {"side", "seed", "window_size", "draws", "batch", "replica"}
    for file in sorted(OUTPUT.glob(f"{STEM}-L*-batch*.tsv")):
        batches.append(json.loads(file.with_suffix(".json").read_text())["wall_seconds"])
        with file.open(newline="") as stream:
            rows.extend({key: (value if key == "phase" else int(value) if key in integers else float(value))
                         for key, value in row.items()} for row in csv.DictReader(stream, delimiter="\t"))
    result = {"frozen_strengths": pilot["frozen_strengths"], "planned_batches": BATCHES,
              "batch_wall_seconds": batches, "results": report_main(rows, pilot)}
    (OUTPUT / f"{STEM}-trend.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--refine-pilot", action="store_true")
    parser.add_argument("--main-batch", type=int, choices=BATCHES)
    parser.add_argument("--side", type=int, choices=SIDES)
    parser.add_argument("--summarize", action="store_true")
    parser.add_argument("--extended-calibration", type=int, choices=(48, 64))
    parser.add_argument("--revise-extended-calibration", action="store_true")
    args = parser.parse_args()
    if args.summarize:
        summarize_main()
        return
    if args.main_batch and not args.side:
        parser.error("--main-batch requires --side")
    with TemporaryDirectory() as temp:
        binary = str(Path(temp) / STEM)
        subprocess.run(["clang++", "-std=c++17", "-O3", "-Wno-return-type",
                        str(HERE / f"{STEM}.cpp"), "-o", binary], check=True)
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            if args.extended_calibration:
                extended_seam_calibration(binary, pool, args.extended_calibration)
            elif args.revise_extended_calibration:
                revise_extended_calibration(binary, pool)
            elif args.main_batch:
                measure_main(binary, pool, args.side, args.main_batch)
            elif args.refine_pilot:
                refine(binary, pool)
            else:
                calibrate(binary, pool)


if __name__ == "__main__":
    main()
