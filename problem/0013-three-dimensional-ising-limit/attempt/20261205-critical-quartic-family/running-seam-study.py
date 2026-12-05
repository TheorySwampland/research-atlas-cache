# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Select common couplings for nested seams and run fresh random-cluster chains.

Run with uv run running-seam-study.py --binary PATH --output DIR. The binary
is compiled from running-seam.cpp. After a complete first validation that
missed the target band, use --correct R for one covariance-only correction.
For a passing first validation, use --blind R for a fresh fixed-coupling cohort.
Use --freeze-previous R to test the previous scale's final validated setting.
Each phase records its commands and seeds alongside the chain data.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import tarfile

import numpy as np
from scipy.optimize import brentq
from scipy.stats import t


BETA = 0.221654626
TARGET = 0.80
TOLERANCE = 0.08
MIN_WEIGHT_ESS = 0.30
SCALES = (4, 8, 16)
BURN = 384
PILOT_SAMPLES = {4: 768, 8: 768, 16: 1024}
PRODUCTION_SAMPLES = {4: 3072, 8: 2048, 16: 1536}
FREEZE_SAMPLES = {8: 1024, 16: 768}
PHASE = {
    "pilot": 1, "production": 2, "previous-coupling": 3,
    "correction-pilot": 4, "correction": 5, "blind": 6, "final-previous": 7,
}
SEED_BASE = 753310000
HARD_FK_COLUMNS = (6, 7, 8)


def hard_data(archive, chains, columns):
    """Return one row of measured moment means per selected hard chain."""
    pattern = re.compile(r"data/f-L(24|48|96)-R(4|8|16)-c([0-7])\.csv")
    groups = {side: {} for side in SCALES}
    with tarfile.open(archive, mode="r|gz") as source:
        for member in source:
            match = pattern.fullmatch(member.name)
            if not match:
                continue
            length, side, chain = map(int, match.groups())
            if length == 6 * side and chain in chains:
                with source.extractfile(member) as stream:
                    rows = np.loadtxt(
                        io.BytesIO(stream.read()), delimiter=",", skiprows=1,
                        usecols=columns, ndmin=2
                    )
                groups[side][chain] = rows.mean(axis=0)
    return {side: np.stack([by_chain[i] for i in chains]) for side, by_chain in groups.items()}


def run_chain(binary, output, side, coupling, phase, iteration, samples, chain):
    seed = SEED_BASE + 100000 * side + 10000 * PHASE[phase] + 100 * iteration + chain
    path = output / f"{phase}-R{side}-i{iteration}-c{chain}.csv"
    levels = SCALES.index(side) + 1
    cmd = [
        str(binary), str(6 * side), str(side), str(BETA), ",".join([str(coupling)] * levels),
        str(BURN), str(samples), str(seed)
    ]
    metadata = path.with_suffix(".job.json")
    if metadata.exists():
        if json.loads(metadata.read_text()) != cmd:
            raise ValueError(f"Stored job parameters disagree with {path}")
    elif path.exists():
        raise ValueError(f"Stored chain lacks job parameters at {metadata}")
    else:
        write_json(metadata, cmd)
    if not path.exists():
        temporary = path.with_suffix(".partial")
        with temporary.open("w") as handle:
            subprocess.run(cmd, stdout=handle, check=True)
        temporary.replace(path)
    usecols = (1, *range(3, 3 + levels)) if phase.endswith("pilot") else (0, 1, 2)
    rows = np.loadtxt(path, delimiter=",", skiprows=1, usecols=usecols, ndmin=2)
    if len(rows) != samples or not np.isfinite(rows).all():
        raise ValueError(f"Incomplete or invalid chain {path}")
    return rows, {
        "chain": chain, "seed": seed, "samples": samples, "file": path.name,
        "command": cmd,
    }


def run_batch(pool, args, side, coupling, phase, iteration, nchain, samples):
    futures = [
        pool.submit(
            run_chain, args.binary, args.output, side, coupling, phase, iteration, samples, i
        )
        for i in range(nchain)
    ]
    return zip(*(future.result() for future in futures))


def reweighted_curve(rows, anchor, train_reference):
    covariance = rows[:, 0]
    counts = rows[:, 1:].sum(axis=1)
    log_anchor = np.log(np.expm1(2 * anchor))

    def ratio(coupling):
        # The remaining FK factors cancel because only the common seam J changes.
        shift = np.log(np.expm1(2 * coupling)) - log_anchor
        log_weight = shift * counts
        weight = np.exp(log_weight - log_weight.max())
        norm = weight.sum()
        ess = norm**2 / (np.sum(weight**2) * len(counts))
        return np.sum(weight * covariance) / (norm * train_reference), ess

    inverse_slope = -np.expm1(-2 * anchor) / 2
    support = 1.8 * inverse_slope / counts.std()
    return ratio, support


def pilot_curve(rows, anchor, train_reference):
    ratio, support = reweighted_curve(rows, anchor, train_reference)
    grid = np.unique(np.r_[anchor, np.linspace(
        max(1e-5, anchor - support), min(BETA, anchor + support), 241
    )])
    supported = [(coupling, *ratio(coupling)) for coupling in grid]
    supported = [point for point in supported if point[2] >= MIN_WEIGHT_ESS]
    roots = []
    for (left, a, _), (right, b, _) in zip(supported, supported[1:]):
        if a <= TARGET <= b:
            root = brentq(lambda coupling: ratio(coupling)[0] - TARGET, left, right)
            roots.append((root, *ratio(root)))
    if roots:
        choice = max(roots, key=lambda point: point[2])
    else:
        choice = min(supported, key=lambda point: abs(point[1] - TARGET))
    return choice, (supported[0], supported[-1]), support


def choose_coupling(pool, args, side, previous_coupling, reference):
    levels = SCALES.index(side) + 1
    initial = (
        0.213654626 if side == 4 else
        BETA - (BETA - previous_coupling) * (levels - 1) / levels * 0.5**0.6
    )
    lower, upper = 0.0, BETA
    calibration = []
    anchor = initial
    for iteration in range(5):
        rows, jobs = run_batch(pool, args, side, anchor, "pilot", iteration, 2, PILOT_SAMPLES[side])
        chain_ratios = [np.mean(row[:, 0]) / reference for row in rows]
        anchored_ratio = np.mean(chain_ratios)
        choice, support_ends, support_width = pilot_curve(np.concatenate(rows), anchor, reference)
        calibration.append({
            "anchor": anchor, "chain_ratios": chain_ratios, "direct_ratio": anchored_ratio,
            "supported_endpoints": support_ends, "candidate": choice,
            "chain_jobs": jobs,
        })
        print(
            f"R={side} pilot {iteration} J={anchor:.9f} direct={anchored_ratio:.4f}"
            f" candidate={choice[0]:.9f} fit={choice[1]:.4f} ESS={choice[2]:.3f}",
            flush=True,
        )
        if abs(choice[1] - TARGET) <= 0.015:
            break
        if anchored_ratio < TARGET:
            lower = max(lower, anchor)
        else:
            upper = min(upper, anchor)
        advance = 1.3 * support_width
        direction = 1 if anchored_ratio < TARGET else -1
        if upper - lower <= 1e-7:
            break
        anchor = float(np.clip(anchor + direction * advance, lower + 0.15 * (upper - lower),
                               upper - 0.15 * (upper - lower)))

    best = min(calibration, key=lambda item: abs(item["candidate"][1] - TARGET))
    coupling, calibrated_ratio, ess = best["candidate"]
    return {
        "L": 6 * side, "R": side, "levels": SCALES[:levels],
        "signed_plane_offsets": [-r / 4 for r in SCALES[:levels]]
            + [r / 4 for r in SCALES[:levels]],
        "old_coupling": previous_coupling, "new_coupling": coupling,
        "hard_training_Cfk": reference, "target_Cfk": TARGET * reference,
        "target_retention": TARGET, "calibrated_retention": calibrated_ratio,
        "calibrated_Cfk": calibrated_ratio * reference,
        "weight_ess_fraction": ess, "training_tolerance": TOLERANCE,
        "training_miss": bool(abs(calibrated_ratio - TARGET) > TOLERANCE),
        "history": calibration,
    }


def statistics(seam, hard):
    v, c, w = seam
    vh, ch, wh = hard
    numerator = 3 * c * c - w
    deficit = numerator / (v * v)
    hard_deficit = (3 * ch * ch - wh) / (vh * vh)
    return {
        "retention": c / ch, "d_seam": deficit, "returned_bound": numerator / (vh * vh),
        "p_meet": numerator / (2 * c * c),
        "d_hard": hard_deficit, "delta_Cfk": c - ch, "seam_Vfk": v, "seam_Cfk": c, "seam_Wfk": w,
        "hard_Vfk": vh, "hard_Cfk": ch, "hard_Wfk": wh,
    }


def held_out_summary(seam_chains, hard_chains):
    """Independent delete-one-chain contributions and Welch t intervals."""
    seam = seam_chains.mean(axis=0)
    hard = hard_chains.mean(axis=0)
    point = statistics(seam, hard)
    leave = [
        [statistics(np.delete(seam_chains, i, axis=0).mean(axis=0), hard)
         for i in range(len(seam_chains))],
        [statistics(seam, np.delete(hard_chains, i, axis=0).mean(axis=0))
         for i in range(len(hard_chains))],
    ]
    estimates = {}
    for name, value in point.items():
        parts = np.array([
            (len(group) - 1) ** 2 / len(group) * np.var([estimate[name] for estimate in group], ddof=1)
            for group in leave
        ])
        variance = parts.sum()
        chain_dof = np.array([len(group) - 1 for group in leave])
        df = variance ** 2 / np.sum(parts ** 2 / chain_dof) if variance > 0 else np.inf
        half = t.ppf(0.975, df) * np.sqrt(variance)
        estimates[name] = {
            "estimate": value, "se": np.sqrt(variance), "df": df if np.isfinite(df) else None,
            "ci95": (value - half, value + half),
        }
    return estimates


def write_json(path, result):
    temporary = path.with_suffix(".partial")
    temporary.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    temporary.replace(path)


def correction_candidate(rows, anchor, reference):
    choice, endpoints, width = pilot_curve(rows, anchor, reference)
    ratio, _ = reweighted_curve(rows, anchor, reference)
    beta_ratio, beta_ess = ratio(BETA)
    held_common_ratio = choice[1] / beta_ratio if beta_ess >= MIN_WEIGHT_ESS else None
    return {
        "anchor": anchor, "candidate_coupling": choice[0], "fit_retention": choice[1],
        "weight_ess_fraction": choice[2], "supported_endpoints": endpoints,
        "support_width": width, "reference_beta_ess_fraction": beta_ess,
        "fitted_retention_relative_to_same_pilot_beta": held_common_ratio,
    }


def correct_scale(pool, args, side):
    first_report = json.loads((args.output / "summary.json").read_text())
    original_fit = next(s for s in first_report["scales"] if s["R"] == side)
    first = next(
        h for h in first_report["holdout"] if h["R"] == side and h["phase"] == "production"
    )
    if not first["outside_target_band"]:
        print(f"R={side} first retention passed the prespecified band", flush=True)
        return
    original = first["coupling"]
    reference = original_fit["hard_training_Cfk"]
    levels = SCALES.index(side) + 1
    columns = (1, *range(3, 3 + levels))
    rows = np.concatenate([
        np.loadtxt(args.output / job["file"], delimiter=",", skiprows=1, usecols=columns, ndmin=2)
        for job in first["chain_jobs"]
    ])
    initial = correction_candidate(rows, original, reference)
    initial["chain_jobs"] = first["chain_jobs"]
    initial["mode"] = "first-pass Cfk and seam counts"
    history = [initial]
    if abs(initial["fit_retention"] - TARGET) > 0.015:
        direction = np.sign(TARGET - initial["fit_retention"])
        midpoint = initial["candidate_coupling"] + 0.6 * direction * initial["support_width"]
        midpoint = float(np.clip(midpoint, 1e-5, BETA))
    elif initial["fitted_retention_relative_to_same_pilot_beta"] is None:
        midpoint = (initial["candidate_coupling"] + BETA) / 2
    else:
        midpoint = None
    if midpoint is not None:
        rows, jobs = run_batch(
            pool, args, side, midpoint, "correction-pilot", 0, 2, PILOT_SAMPLES[side]
        )
        bridge = correction_candidate(np.concatenate(rows), midpoint, reference)
        bridge["chain_jobs"] = jobs
        bridge["mode"] = "independent midpoint pilot"
        history.append(bridge)

    selected = min(history, key=lambda phase: abs(phase["fit_retention"] - TARGET))
    coupling = selected["candidate_coupling"]
    path = args.output / f"correction-R{side}.json"
    result = {
        "R": side, "L": 6 * side, "first_pass": original,
        "first_retention_against_hard_c4_c7": first["statistics"]["retention"],
        "correction_trigger": "first holdout retention outside the prespecified band",
        "training_reference_Cfk": reference, "target_Cfk": TARGET * reference,
        "correction_coupling": coupling, "calibration_history": history,
        "fitted_retention": selected["fit_retention"],
        "training_miss": bool(abs(selected["fit_retention"] - TARGET) > TOLERANCE),
    }
    write_json(path, result)
    print(
        f"R={side} correction J={coupling:.9f}, pilot retention={selected['fit_retention']:.4f}, "
        f"ESS={selected['weight_ess_fraction']:.3f}", flush=True
    )
    rows, jobs = run_batch(pool, args, side, coupling, "correction", 0, 8, PRODUCTION_SAMPLES[side])
    means = np.stack([row.mean(axis=0) for row in rows])
    estimates = held_out_summary(means, np.array(first["hard_chain_means"]))
    retention = estimates["retention"]["estimate"]
    result.update({
        "fresh_seam_validation_jobs": jobs, "fresh_seam_chain_means": means.tolist(),
        "statistics_against_hard_c4_c7_used_in_retry_trigger": estimates,
        "outside_target_band_against_hard_c4_c7_used_in_retry_trigger": bool(
            abs(retention - TARGET) > TOLERANCE
        ),
    })
    write_json(path, result)
    print(f"R={side} correction fresh retention against hard c4..7={retention:.4f}", flush=True)


def blind_scale(pool, args, side):
    report = json.loads((args.output / "summary.json").read_text())
    first = next(h for h in report["holdout"] if h["R"] == side and h["phase"] == "production")
    if first["outside_target_band"]:
        raise ValueError(f"R={side} requires the correction phase after its first retention miss")
    coupling = first["coupling"]
    rows, jobs = run_batch(pool, args, side, coupling, "blind", 0, 6, PRODUCTION_SAMPLES[side])
    means = np.stack([row.mean(axis=0) for row in rows])
    write_json(args.output / f"blind-R{side}.json", {
        "R": side, "L": 6 * side, "coupling": coupling,
        "coupling_frozen_by_first_retention_pass": True,
        "fresh_seam_validation_jobs": jobs, "fresh_seam_chain_means": means.tolist(),
    })
    print(f"R={side} six fresh blind chains completed at J={coupling:.9f}", flush=True)


def freeze_previous_scale(pool, args, side):
    previous = SCALES[SCALES.index(side) - 1]
    report = json.loads((args.output / "summary.json").read_text())
    previous_gate = next(
        h for h in report["holdout"] if h["R"] == previous and h["phase"] == "production"
    )
    if previous_gate["outside_target_band"]:
        previous_final = json.loads((args.output / f"correction-R{previous}.json").read_text())
        coupling = previous_final["correction_coupling"]
        if "fresh_seam_validation_jobs" not in previous_final:
            raise ValueError(f"The R={previous} correction needs fresh validation first")
    else:
        previous_final = json.loads((args.output / f"blind-R{previous}.json").read_text())
        coupling = previous_final["coupling"]
    rows, jobs = run_batch(
        pool, args, side, coupling, "final-previous", 0, 4, max(1536, FREEZE_SAMPLES[side])
    )
    means = np.stack([row.mean(axis=0) for row in rows])
    pass_data = next(h for h in report["holdout"] if h["R"] == side and h["phase"] == "production")
    estimate = held_out_summary(means, np.array(pass_data["hard_chain_means"]))["retention"]
    write_json(args.output / f"final-previous-R{side}.json", {
        "R": side, "L": 6 * side, "previous_R": previous, "coupling": coupling,
        "fresh_seam_validation_jobs": jobs, "fresh_seam_chain_means": means.tolist(),
        "retention_against_hard_c4_c7": estimate,
    })
    print(f"R={side} final-J{previous} freeze retention={estimate['estimate']:.4f}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--archive", type=Path, default=Path(__file__).with_name("raw") / "original-chains.tar.gz")
    parser.add_argument("--workers", type=int, choices=(1, 2, 3), default=2)
    later = parser.add_mutually_exclusive_group()
    later.add_argument("--correct", type=int, choices=SCALES)
    later.add_argument("--blind", type=int, choices=SCALES)
    later.add_argument("--freeze-previous", type=int, choices=SCALES[1:])
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    if args.correct:
        with ThreadPoolExecutor(args.workers) as pool:
            correct_scale(pool, args, args.correct)
        return
    if args.blind:
        with ThreadPoolExecutor(args.workers) as pool:
            blind_scale(pool, args, args.blind)
        return
    if args.freeze_previous:
        with ThreadPoolExecutor(args.workers) as pool:
            freeze_previous_scale(pool, args, args.freeze_previous)
        return

    train = hard_data(args.archive, range(4), (7,))
    selection = {
        "beta": BETA, "archive": str(args.archive), "hard_training_chains": [0, 1, 2, 3],
        "binary_sha256": hashlib.sha256(args.binary.read_bytes()).hexdigest(),
        "seed_formula": "753310000 + 100000*R + 10000*phase + 100*pilot_iteration + chain",
        "phase": PHASE, "burn": BURN, "minimum_weight_ess_fraction": MIN_WEIGHT_ESS,
        "probes": "two complementary tetrahedra of identical smooth windows in a centered free box",
        "confidence_intervals": "pointwise independent group jackknife with Welch Student-t",
        "scales": [],
    }
    with ThreadPoolExecutor(args.workers) as pool:
        previous = BETA
        for side in SCALES:
            calibration = choose_coupling(pool, args, side, previous, np.mean(train[side]))
            calibration["hard_training_chain_Cfk"] = train[side][:, 0].tolist()
            selection["scales"].append(calibration)
            write_json(args.output / "calibration.json", selection)
            previous = calibration["new_coupling"]

        hard = hard_data(args.archive, range(4, 8), HARD_FK_COLUMNS)
        report = {**selection, "hard_holdout_chains": [4, 5, 6, 7], "holdout": []}
        for calibration in selection["scales"]:
            side = calibration["R"]
            modes = [("production", "new_coupling", 8, PRODUCTION_SAMPLES[side])]
            if side in FREEZE_SAMPLES:
                modes.append(("previous-coupling", "old_coupling", 4, FREEZE_SAMPLES[side]))
            for phase, label, nchain, samples in modes:
                coupling = calibration[label]
                rows, jobs = run_batch(pool, args, side, coupling, phase, 0, nchain, samples)
                means = np.stack([row.mean(axis=0) for row in rows])
                estimates = held_out_summary(means, hard[side])
                if phase != "production":
                    estimates = {"retention": estimates["retention"]}
                retention = estimates["retention"]["estimate"]
                report["holdout"].append({
                    "R": side, "L": 6 * side, "phase": phase, "coupling": coupling,
                    "chain_jobs": jobs,
                    "seam_chain_means": means.tolist() if phase == "production" else means[:, 1].tolist(),
                    "hard_chain_means": hard[side].tolist(),
                    "statistics": estimates,
                    "outside_target_band": bool(abs(retention - TARGET) > TOLERANCE),
                })
                print(f"R={side} {phase} J={coupling:.9f} held-out retention={retention:.4f}", flush=True)
                write_json(args.output / "summary.json", report)


if __name__ == "__main__":
    main()
