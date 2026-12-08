# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Compare full, held, and softened final releases using the archived common-coin path."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
from importlib import import_module
import json
import subprocess
from time import monotonic

import numpy as np


sweep = import_module("native-four-wired-sweep-run")
replay, base, OUTPUT = sweep.replay, sweep.base, sweep.OUTPUT
SOURCE = base.SCRIPT/"native-four-wired-control.cpp"
MASKS = sweep.MASKS
LEVEL_FIELDS = tuple(f"{name}_{mask}" for name in ("ordinary", "gradual", "full_from_start") for mask in MASKS)
FINAL_FIELDS = tuple(f"{name}_{mask}" for name in ("held", "soft_new") for mask in MASKS)


def build(frozen):
    baseline, baseline_digest = sweep.build(frozen)
    common, sep, _ = sweep.SOURCE.read_bytes().partition(b"\nint main(")
    if not sep:
        raise ValueError("could not find the rollback sweep library boundary")
    digest = sha256(SOURCE.read_bytes()+common+baseline_digest.encode()).hexdigest()[:16]
    folder = OUTPUT/"raw"/SOURCE.stem/digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder/SOURCE.stem
    if not binary.is_file():
        (folder/"native-four-wired-rollback.inc").write_bytes(common)
        pending = binary.with_suffix(".pending")
        cmd = ("c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-Wno-unused-function",
               "-I", folder, "-I", baseline.parent, "-I", frozen, "-I", base.SCRIPT, SOURCE, "-o", pending)
        subprocess.run(list(map(str, cmd)), check=True)
        pending.replace(binary)
    return binary, digest


def measure(binary, L, archive, source, baseline, levels, timeout):
    start = monotonic()
    group, used, reports = (baseline[k] for k in ("group", "reports_per_pair", "archived_reports_per_pair"))
    raw = binary.parent/f"R{L//2}-group{group:02d}-used{used}-of{reports}.bin"
    if not raw.is_file():
        pending = raw.with_suffix(".bin.pending")
        cmd = (binary, L, archive["burn_per_chain"], archive["retained_per_chain"], *(c["SW"] for c in source["chains"]),
               baseline["coin_seed"], OUTPUT/baseline["plan"], pending)
        subprocess.run(list(map(str, cmd)), check=True, timeout=timeout)
        pending.replace(raw)
    old = np.fromfile(OUTPUT/baseline["raw"], dtype="=f8").reshape(3, used, 10+7*len(levels))
    data = np.fromfile(raw, dtype="=f8").reshape(3, used, 8+6*len(levels)+4)
    slabs = data[..., 8:-4].reshape(3, used, len(levels), 6)
    old_slabs = old[..., 10:].reshape(3, used, len(levels), 7)
    if not np.array_equal(data[..., :8], old[..., :8]) or not np.array_equal(slabs[..., :4], old_slabs[..., :4]):
        raise ValueError("the archive headers or original same-coin paths changed")
    ordinary, gradual, early = (slabs[..., i:i+2] for i in (0, 2, 4))
    held, half = data[..., -4:-2], data[..., -2:]
    if (not np.isfinite(data).all() or np.any(early<gradual-2e-13) or np.any(held<ordinary[..., -1, :]-2e-13) or
            np.any(half<held-2e-13) or np.any(gradual[..., -1, :]<half-2e-13)):
        raise ValueError("the branch magnetic measurements lost common-coin dominance")
    steady, final, initial_full = ordinary[..., -1, :], gradual[..., -1, :], early[..., -1, :]
    previous = (gradual-ordinary)[..., -2, :]
    sources = {"gradual_terminal": final-steady, "held_terminal": held-steady, "soft_terminal": half-steady,
               "full_start_terminal": initial_full-steady, "hard_release_only": final-held, "soft_release_only": half-held,
               "finished_hard_minus_soft": final-half, "full_start_minus_gradual": initial_full-final,
               "time_only_last_sweep": held-steady-previous, "gradual_last_layer_increase": final-steady-previous}
    sources.update({f"full_start_{l}": (early-ordinary)[..., i, :] for i, l in enumerate(levels)})
    means, design = {}, {}
    for label, values in sources.items():
        average = values.mean(axis=1)
        variance = (1-used/reports)*values.var(axis=1, ddof=1)/used if 1<used<reports else np.zeros_like(average)
        for i, mask in enumerate(MASKS):
            means[f"{label}_{mask}"] = average[:, i].tolist()
            design[f"{label}_{mask}"] = variance[:, i].tolist()
    support = {name: np.count_nonzero(values>2e-14, axis=(0, 1)).tolist() for name, values in sources.items()}
    return {"group": group, "reports_per_pair": used, "archived_reports_per_pair": reports,
            "elapsed_seconds": monotonic()-start, "raw": str(raw.relative_to(OUTPUT)),
            "baseline_raw": baseline["raw"], "plan": baseline["plan"], "original_row_ordinals": baseline["original_row_ordinals"],
            "positive_reports": support, "scores_by_pair": means, "recolor_variance_by_pair": design}


def summarize(rows, prior_case, baseline):
    result = replay.summarize_with_archive(rows, prior_case)
    points, deleted = result["estimates"], result["leave_one_group_out"]
    W = points["W"]
    estimates = {}
    for name in rows[0]["scores_by_pair"]:
        key = f"{name}_over_W"
        estimates[name] = {"scaled": points[f"{name}_linear_K_lower_over_W"],
                           "ordinal_subsample_se": 2*points[key]["conditional_recolor_se"]/3,
                           "paired_weighted_sum": replay.jackknife(points[key]["value"]*W["value"], (p[key]*p["W"] for p in deleted))}
    positive = {name: np.sum([g["positive_reports"][name] for g in rows], axis=0).tolist() for name in rows[0]["positive_reports"]}
    return {"R": prior_case["R"], "L": prior_case["L"], "W": W, "levels": baseline["levels"],
            "reports_used": sum(3*g["reports_per_pair"] for g in rows), "positive_reports": positive,
            "archived_B": {m: baseline["estimates"][f"archived_B_{m}"] for m in MASKS},
            "estimates": estimates, "groups": rows,
            "leave_one_group_out": [{"W": p["W"], **{k: 2*p[f"{k}_over_W"]/3 for k in estimates}} for p in deleted]}


def main(workers, large, timeout):
    suffix = "-R32-cap8" if large else ""
    dest = OUTPUT/f"native-four-wired-control{suffix}-result.json"
    baseline_path = OUTPUT/("native-four-wired-sweep-cap8-R32-result.json" if large else "native-four-wired-sweep-result.json")
    archive, old, comparison = (json.loads(p.read_text()) for p in (base.ARCHIVE, base.DESTINATION, baseline_path))
    baselines = {c["L"]: c for c in comparison["cases"]}
    archive_cases = {c["L"]: c for c in archive["cases"]}
    prior = {c["L"]: c for c in old["cases"] if c["L"] in baselines}
    frozen = (OUTPUT/old["cases"][0]["raw"][0]["raw"]).parent
    binary, digest = build(frozen)
    start = monotonic()
    groups, cases = {}, {}

    def write_report():
        report = {"format": "native-four-wired-control/1", "source_digest": digest, "elapsed_seconds": monotonic()-start,
                  "baseline": baseline_path.name,
                  "law": "Use the exact original exterior FK and all uniforms from the archived full-sweep measurement. Just before the last sweep, fork the same progressive state. One branch keeps the previous release, one releases all permissions at full strength, and one makes only the newly released permissions soft. An additional state releases all permissions from the first sweep and advances for the same number of scans.",
                  "soft": "In the softened final state, use the current soft replica's own exterior edges minus the edge under update in both connectivity tests. If connected using old permissions use the hard open rate. If connected only with the full permission use v/(v+sqrt(2)), v=exp(2J)-1. Otherwise use tanh(J). All paired magnetic measurements use open D edges alone.",
                  "normalization": "Use the original W and the same 2/3 three-pairing normalization on every contrast, recomputed in the original four-group delete-one pairs. If only eight original ordinal rows per group and pairing were used, report also the conditional finite-population standard error for the uniform row subsample. The jackknife retains both row selection and original group variation.",
                  "raw_head": old["raw_head"], "raw_level_fields": LEVEL_FIELDS, "raw_final_fields": FINAL_FIELDS,
                  "cases": [cases[L] for L in sorted(cases)]}
        pending = dest.with_suffix(".pending")
        pending.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
        pending.replace(dest)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {}
        for L, case in sorted(baselines.items()):
            source = {g["group"]: g for g in archive_cases[L]["raw"]}
            for row in case["groups"]:
                jobs[pool.submit(measure, binary, L, archive, source[row["group"]], row, case["levels"], timeout)] = L
        for job in as_completed(jobs):
            row, L = job.result(), jobs[job]
            groups.setdefault(L, {})[row["group"]] = row
            print(f"R{L//2} group {row['group']} replayed in {row['elapsed_seconds']:.1f}s", flush=True)
            if len(groups[L])==4:
                rows = [groups[L][g["group"]] for g in prior[L]["raw"]]
                cases[L] = summarize(rows, prior[L], baselines[L])
                write_report()
                for mask in MASKS:
                    e = cases[L]["estimates"]
                    names = ("held_terminal", "soft_terminal", "gradual_terminal", "full_start_terminal", "hard_release_only",
                             "soft_release_only", "time_only_last_sweep", "full_start_minus_gradual")
                    print(f"R{L//2} {mask} "+" ".join(f"{key}={e[f'{key}_{mask}']['scaled']['value']:.6f}"
                                                        f"±{e[f'{key}_{mask}']['scaled']['group_se']:.6f}" for key in names), flush=True)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--timeout", type=int, default=85)
    parser.add_argument("--R32-cap8", action="store_true", dest="large")
    args = parser.parse_args()
    main(args.workers, args.large, args.timeout)
