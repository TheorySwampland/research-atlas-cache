# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Measure the independent tanh(J) connection lower bound on the original four windows."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from importlib import import_module
import json
from time import monotonic

import numpy as np


replay = import_module("native-root-overlap-four-red-distance-run")
base, OUTPUT = replay.base, replay.OUTPUT
DESTINATION = OUTPUT/"native-root-overlap-four-product-gate-result.json"
SCORES = ("independent_exterior", "independent_distance_ge_2", "same_site_exterior", "same_site_distance_ge_2")


def measure(binary, L, archive, source, prior, repeats):
    start = monotonic()
    group = prior["group"]
    seed = base.seed(L, group, "independent-tanh-gate-coins")
    raw, score, variance, _ = replay.replay_archived_rows(binary, L, archive, source, prior, seed, repeats, len(SCORES))
    if (not np.isfinite(score).all() or not np.isfinite(variance).all() or np.any(score<0) or np.any(variance<0) or
            np.any(score[..., 1::2]>score[..., ::2]+2e-13) or np.any(score[..., 2:]>score[..., :2]+2e-13)):
        raise ValueError("independent gate contributions failed the positivity or nesting checks")
    reports = prior["reports_per_pair"]
    means = score.mean(axis=1)
    mean_vars = variance.sum(axis=1)/reports**2
    return {"group": group, "reports_per_pair": reports, "gate_draws_per_report": repeats, "gate_seed": seed,
            "plan": prior["plan"], "prior_raw": prior["raw"], "raw": str(raw.relative_to(OUTPUT)),
            "scores_by_pair": dict(zip(SCORES, means.T.tolist(), strict=True)),
            "recolor_variance_by_pair": dict(zip(SCORES, mean_vars.T.tolist(), strict=True)),
            "positive_reports_by_pair": dict(zip(SCORES, np.count_nonzero(score, axis=1).T.tolist(), strict=True)),
            "elapsed_seconds": monotonic()-start}


def summarize(rows, prior_case):
    result = replay.summarize_with_archive(rows, prior_case)
    estimates, deleted = result["estimates"], result["leave_one_group_out"]
    W = estimates["W"]
    values = {}
    for name in SCORES:
        key = f"{name}_over_W"
        weighted = {**estimates[key], "conditional_gate_se": estimates[key]["conditional_recolor_se"]}
        del weighted["conditional_recolor_se"]
        values[name] = {"sum_T": replay.jackknife(weighted["value"]*W["value"], (p[key]*p["W"] for p in deleted)),
                        "sum_T_over_W": weighted,
                        "linear_K_lower_over_W": {**estimates[f"{name}_linear_K_lower_over_W"],
                                                 "conditional_gate_se": 2*weighted["conditional_gate_se"]/3},
                        "sum_T_over_W_by_pair": [estimates[f"{key}_pair_0{i}"] for i in (1, 2, 3)]}
    return {"R": prior_case["R"], "L": prior_case["L"], "W": W, "estimates": values, "groups": rows}


def main(workers, repeats):
    archive, saved = (json.loads(path.read_text()) for path in (base.ARCHIVE, base.DESTINATION))
    prior_cases = {c["L"]: c for c in saved["cases"]}
    archive_cases = {c["L"]: c for c in archive["cases"]}
    if sorted(prior_cases)!=list(base.SIZES) or any(len(c["raw"])!=4 for c in prior_cases.values()):
        raise ValueError("expected four frozen separated-window groups per size")
    first_data = OUTPUT/archive["cases"][0]["raw"][0]["chains"][0]["data"]
    binary, digest = base.build(first_data.parent, product_gates=True)
    start = monotonic()
    cases, groups = {}, {}

    def write_report():
        report = {"format": "native-root-overlap-four-product-gate/1", "source_digest": digest,
                  "elapsed_seconds": monotonic()-start, "gate_draws_per_report": repeats,
                  "original_overlap": base.DESTINATION.name, "equilibrium_archive": base.ARCHIVE.name,
                  "law": "Replay the exact saved red reports for each original magnetic source pair, including the original odd root S and the original red FK frame. Freeze the components of that frame restricted to bonds with both endpoints outside S. Independently open every physical bond touching S with probability tanh(J_e), including red-red bonds, with fresh draws for each report and repetition.",
                  "score": "Use the two distinct passive windows g,h. Each new merger contributes g(A)h(B)+g(B)h(A) for the two merging components. The distance mask keeps only vertices with lattice distance at least two from S as passive endpoints. The same-site score counts an original distinct exterior component pair once if both genuinely opened gates lead to a common red site.",
                  "normalization": "Weight the report mean by the original group mean G_H(0,i) in each red pairing, average over original groups, and sum the three pairings. Divide by the archived independent-group W and multiply by 2/3 to obtain the linear lower bound for K/W.",
                  "uncertainty": "Four-group delete-one jackknife recomputes W each time. The conditional gate error instead fixes all original red reports and accounts for the finite independent gate draws.",
                  "raw_columns": [*saved["raw_head"], *SCORES, *(f"{name}_mean_variance" for name in SCORES)],
                  "cases": [cases[L] for L in sorted(cases)]}
        pending = DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
        pending.replace(DESTINATION)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {}
        for L, case in sorted(prior_cases.items()):
            archived_groups = {g["group"]: g for g in archive_cases[L]["raw"]}
            for row in case["raw"]:
                jobs[pool.submit(measure, binary, L, archive, archived_groups[row["group"]], row, repeats)] = L
        for job in as_completed(jobs):
            row, L = job.result(), jobs[job]
            groups.setdefault(L, {})[row["group"]] = row
            print(f"R{L//2} group {row['group']} verified in {row['elapsed_seconds']:.1f}s", flush=True)
            if len(groups[L])==4:
                rows = [groups[L][r["group"]] for r in prior_cases[L]["raw"]]
                cases[L] = summarize(rows, prior_cases[L])
                write_report()
                for key, estimates in cases[L]["estimates"].items():
                    e = estimates["linear_K_lower_over_W"]
                    print(f"R{L//2} {key} K/W lower bound {e['value']:.6f}±{e['group_se']:.6f} "
                          f"(gate SE {e['conditional_gate_se']:.6f})", flush=True)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--repeats", type=int, default=64)
    args = parser.parse_args()
    if args.repeats<2:
        parser.error("at least two repeats are required to estimate gate noise")
    main(args.workers, args.repeats)
