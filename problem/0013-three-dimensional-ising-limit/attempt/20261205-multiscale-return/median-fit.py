# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Train on the reciprocal-median certificate and evaluate the frozen winner.

Run with uv run median-fit.py MEDIAN_BINARY CORE_BINARY OUTPUT.
Median banks and FK source-factor chains use disjoint seeds. The plan is
written before sampling, and the selected coupling is frozen before validation.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
import json
from pathlib import Path
import runpy
import subprocess
from time import perf_counter

import numpy as np


DIRECTORY = Path(__file__).resolve().parent
BETA = 0.221654626
DOSE = 0.12
BURN = 384
ANCHORS = 24
SWEEPS = 64
CORE_SIZE = 64
MEMBERS = (0.20, 0.35, 0.50, 0.65, 0.80)
MEDIAN = runpy.run_path(str(DIRECTORY / "median-study.py"))
CORE = runpy.run_path(str(DIRECTORY / "core-study.py"))


def experiment_plan():
    candidates = {}
    for fine in MEMBERS:
        coarse = round(1 - fine, 2)
        name = f"fine{round(100 * fine)}"
        couplings = [BETA * (1 - DOSE * portion * 144 / bonds)
                     for portion, bonds in zip((fine, coarse), (96, 48))]
        if not np.isclose(np.dot(couplings, (96, 48)) / 144, (1 - DOSE) * BETA):
            raise ValueError("Candidate changes the mean interior coupling")
        candidates[name] = {"p_fine": fine, "p_coarse": coarse, "J": couplings}
    return {
        "L": 48, "R": 8, "D_side": 4, "beta": BETA, "mean_interior_weakening_fraction": DOSE,
        "interior_bonds_by_level": [96, 48],
        "candidates": candidates,
        "uniform": {"p_fine": 2/3, "p_coarse": 1/3, "J": [0.88 * BETA] * 2},
        "objective": "maximize T from separate symmetry-averaged FK source-factor chains times "
                     "sum(P/N_median)/sum(P) from separate four-bank samples",
        "tie_break": "smallest p_fine",
        "training": {"bank_replicates_per_profile": 4, "core_chains_per_profile": 4, "core_retained": 1024},
        "holdout": {"bank_replicates_per_profile": 8, "core_chains_per_profile": 6, "core_retained": 2048},
        "burn": BURN, "anchors_per_bank_replicate": ANCHORS, "sweeps_per_arm_per_anchor": SWEEPS,
        "root_seed": "915300000 + 1000*stage + replicate; shared across profiles within a stage",
        "bank_seed": "917100000 + 100000*stage + 1000*profile_id + 20*replicate; "
                     "arm seeds are 12 consecutive integers",
        "core_seed": "719100000 + 100000*stage + 1000*profile_id + chain",
        "stage_ids": {"training": 0, "holdout": 1},
        "profile_ids": {name: index for index, name in enumerate((*candidates, "uniform"))},
    }


def run_job(args, plan, stage, kind, name, profile, repeat):
    stage_id = plan["stage_ids"][stage]
    profile_id = plan["profile_ids"][name]
    J = profile["J"]
    if kind == "bank":
        suffix = ".csv"
        command = [
            str(args.median), str(BETA), *map(str, J), str(BURN), str(ANCHORS), str(SWEEPS),
            str(915300000 + 1000 * stage_id + repeat),
            str(917100000 + 100000 * stage_id + 1000 * profile_id + 20 * repeat),
        ]
    else:
        suffix = ".bin"
        command = [
            str(args.core), "48", "8", str(BETA), ",".join(map(str, J)), str(BURN),
            str(plan[stage]["core_retained"]),
            str(719100000 + 100000 * stage_id + 1000 * profile_id + repeat),
        ]
    path = args.output / f"{stage}-{kind}-{name}-{repeat}{suffix}"
    sidecar = path.with_suffix(".job.json")
    if sidecar.exists():
        if json.loads(sidecar.read_text()) != command:
            raise ValueError(f"Existing simulation command differs from the plan in {sidecar}")
    elif path.exists():
        raise ValueError(f"Existing simulation lacks sampler metadata at {path}")
    else:
        MEDIAN["write_json"](sidecar, command)
    if not path.exists():
        elapsed = perf_counter()
        partial = path.with_suffix(".partial")
        with partial.open("wb") as stream:
            subprocess.run(command, stdout=stream, check=True)
        partial.replace(path)
        print(f"{stage} {kind} {name} {repeat} complete in {perf_counter() - elapsed:.1f}s", flush=True)
    return kind, name, repeat, path


def read_factors(path, geometry):
    # Read only F from the binary record. The direct four-window moments play no role here.
    if path.stat().st_size != 2 * geometry.stride * 8:
        raise ValueError(f"Unexpected core binary record size in {path}")
    record = np.memmap(path, dtype="<f8", mode="r", shape=(2, geometry.stride))
    factors = record[:, -4 * CORE_SIZE - 3:-3].mean(axis=0)
    if not np.isfinite(factors).all() or np.any((factors < 0) | (factors > 1)):
        raise ValueError(f"Invalid source factors in {path}")
    means = np.bincount(geometry.f_orbit, weights=factors) / geometry.f_count
    return means[geometry.f_orbit].reshape(4, CORE_SIZE)


def run_stage(args, plan, stage, profiles):
    bank_count = plan[stage]["bank_replicates_per_profile"]
    core_count = plan[stage]["core_chains_per_profile"]
    geometry = CORE["Geometry"](8)
    banks = {name: [None] * bank_count for name in profiles}
    core = {name: [None] * core_count for name in profiles}
    with ThreadPoolExecutor(args.workers) as pool:
        pending = [
            pool.submit(run_job, args, plan, stage, kind, name, profile, repeat)
            for kind, count in (("bank", bank_count), ("core", core_count))
            for repeat in range(count)
            for name, profile in profiles.items()
        ]
        for job in as_completed(pending):
            kind, name, repeat, path = job.result()
            if kind == "bank":
                banks[name][repeat] = MEDIAN["read_replicate"](path)
            else:
                core[name][repeat] = read_factors(path, geometry)
    for repeat in range(bank_count):
        roots = [banks[name][repeat][0] for name in profiles]
        if any(not np.array_equal(schedule, roots[0]) for schedule in roots[1:]):
            raise ValueError(f"{stage} does not share its predeclared root schedule")
    return banks, {name: np.stack(chains) for name, chains in core.items()}


def bank_summary(records):
    blocks = np.stack([
        np.column_stack((weight, numerator, weight * median))
        for _, median, weight, numerator in records
    ])
    weight, numerator = blocks[:, :, 0].ravel(), blocks[:, :, 1].ravel()
    means = blocks.mean(axis=1)
    details = {
        "positive_anchors": int(np.count_nonzero(weight)),
        "anchors": int(weight.size),
        "weight_ess": MEDIAN["weight_ess"](weight),
        "reciprocal_weight_ess": MEDIAN["weight_ess"](numerator),
        "bank_replicate_means_product_numerator_weighted_median": means.tolist(),
    }
    return means, details


def training_metrics(banks, core_factors):
    T_banks, numerator, _ = CORE_SIZE * banks.mean(axis=0)
    T_core = MEDIAN["core_T"](core_factors)
    inverse_median = numerator / T_banks if T_banks > 0 else np.nan
    return {
        "T_bank": T_banks,
        "T_core": T_core,
        "tilted_mean_inverse_median": inverse_median,
        "reciprocal_numerator": numerator,
        "objective": T_core * inverse_median,
    }


def freeze_choice(args, plan, bank_data, core_data):
    estimates = {}
    for name, records in bank_data.items():
        means, diagnostics = bank_summary(records)
        metrics = MEDIAN["jackknife"]((means, core_data[name]), training_metrics,
                                     ("median_banks", "fresh_FK_T"))
        if metrics["objective"]["estimate"] is None:
            raise ValueError(f"Training recorded no positive four-arm mass for {name}")
        estimates[name] = {**plan["candidates"][name], **diagnostics, "statistics": metrics}
        print(f"training {name} score={metrics['objective']['estimate']:.10g}", flush=True)
    # In insertion order, an exact tie goes to the smaller fine-layer share.
    winner = max(estimates, key=lambda name: estimates[name]["statistics"]["objective"]["estimate"])
    choice = {"selected": winner, "profile": plan["candidates"][winner], "training": estimates}
    path = args.output / "selection.json"
    if path.exists():
        frozen = json.loads(path.read_text())
        if frozen["selected"] != winner or frozen["profile"] != choice["profile"]:
            raise ValueError("Replayed training disagrees with the already frozen profile")
        return frozen
    MEDIAN["write_json"](path, choice)
    print(f"Frozen winner {winner}: J={choice['profile']['J']}", flush=True)
    return choice


def ratio(value, baseline):
    return value / baseline if baseline != 0 else np.nan


def comparisons(left, right):
    return {
        field + suffix: result
        for field in ("S", "S_fact", "T_core", "tilted_mean_inverse_median")
        for suffix, result in (
            ("_ratio", ratio(left[field], right[field])),
            ("_difference", left[field] - right[field]),
        )
    }


def heldout_results(bank_data, core_data, hard, selected, args):
    summary = {}
    means = {}
    for name, records in bank_data.items():
        means[name], diagnostics = bank_summary(records)
        stats = MEDIAN["jackknife"](
            (means[name], hard, core_data[name]), MEDIAN["quantities"],
            ("fresh_median_banks", "archived_reference", "fresh_FK_T"),
        )
        summary[name] = {**diagnostics, "statistics": stats}

    def paired_comparison(paired, variances, selected_F, uniform_F):
        left = MEDIAN["quantities"](paired[:, 0], variances, selected_F)
        right = MEDIAN["quantities"](paired[:, 1], variances, uniform_F)
        return comparisons(left, right)

    paired = np.stack((means[selected], means["uniform"]), axis=1)
    contrasts = {
        "selected_vs_uniform": MEDIAN["jackknife"](
            (paired, hard, core_data[selected], core_data["uniform"]), paired_comparison,
            ("paired_fresh_median_banks", "archived_reference", "selected_FK_T", "uniform_FK_T"),
        )
    }
    if args.old_median and args.old_core:
        original = json.loads(args.old_median.read_text())["models"]["original"]
        old_banks = np.array(original["replicate_block_means_product_numerator_and_weighted_median"])
        old_F = MEDIAN["fixed_core_data"](args.old_core)["original"]

        def original_comparison(new_banks, control_banks, variances, new_F, control_F):
            left = MEDIAN["quantities"](new_banks, variances, new_F)
            right = MEDIAN["quantities"](control_banks, variances, control_F)
            return comparisons(left, right)

        summary["original_descriptive"] = original
        contrasts["selected_vs_original_descriptive"] = MEDIAN["jackknife"](
            (means[selected], old_banks, hard, core_data[selected], old_F), original_comparison,
            ("fresh_selected_banks", "prior_original_banks", "archived_reference",
             "selected_FK_T", "prior_original_FK_T"),
        )
    return summary, contrasts


def write_table(path, report):
    fields = ("phase", "model", "p_fine", "J0", "J1", "metric", "estimate", "se", "low95", "high95")
    profiles = {**report["plan"]["candidates"], "uniform": report["plan"]["uniform"]}
    profiles["original_descriptive"] = {"J": [BETA, BETA]}
    with path.open("w") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(fields)
        for phase, by_model in (("training", report["selection"]["training"]),
                                ("holdout", report["holdout"]), ("contrast", report["contrasts"])):
            for name, row in by_model.items():
                profile = profiles.get(name, {})
                values = row if phase == "contrast" else row["statistics"]
                for metric, stat in values.items():
                    interval = stat.get("ci95") or ("", "")
                    writer.writerow((
                        phase, name, profile.get("p_fine"), *profile.get("J", ("", "")),
                        metric, stat["estimate"], stat.get("se"), *interval,
                    ))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("median", type=Path)
    parser.add_argument("core", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--workers", type=int, default=6, choices=range(1, 7))
    parser.add_argument("--reference", type=Path,
                        default=DIRECTORY.parent / "20261205-critical-quartic-family" / "running-estimate.json")
    parser.add_argument("--old-median", type=Path)
    parser.add_argument("--old-core", type=Path)
    args = parser.parse_args()
    if bool(args.old_median) != bool(args.old_core):
        parser.error("Supply both --old-median and --old-core for the descriptive original comparison")
    args.median, args.core = args.median.resolve(), args.core.resolve()
    args.output.mkdir(parents=True, exist_ok=True)
    plan = experiment_plan()
    path = args.output / "plan.json"
    if path.exists():
        if json.loads(path.read_text()) != plan:
            raise ValueError(f"Stored plan differs from the declared protocol in {path}")
    else:
        MEDIAN["write_json"](path, plan)

    bank_data, core_data = run_stage(args, plan, "training", plan["candidates"])
    choice = freeze_choice(args, plan, bank_data, core_data)
    selected = choice["selected"]
    banks, core = run_stage(args, plan, "holdout", {selected: choice["profile"], "uniform": plan["uniform"]})
    hard = MEDIAN["reference_data"](args.reference)
    holdout, contrasts = heldout_results(banks, core, hard, selected, args)
    report = {
        "plan": plan, "selection": choice, "holdout": holdout, "contrasts": contrasts,
        "variance_source": str(args.reference),
        "descriptive_original_median_source": str(args.old_median) if args.old_median else None,
        "descriptive_original_core_source": str(args.old_core) if args.old_core else None,
        "hard_reference_variance_chain_means": hard.tolist(),
        "hard_reference_variance": hard.mean(),
        "hard_reference_variance_squared": MEDIAN["independent_square"](hard),
        "uncertainty": "Pointwise jackknife/Student-t. Selected and uniform median banks pair by "
                       "uniform root schedule. FK T and archived variance groups are independent.",
        "scope": "One finite free box. The training maximum is a sample score. "
                 "Only fresh holdout chains enter the selected-versus-uniform comparison.",
    }
    MEDIAN["write_json"](args.output / "median-fit.json", report)
    write_table(args.output / "median-fit.csv", report)


if __name__ == "__main__":
    main()
