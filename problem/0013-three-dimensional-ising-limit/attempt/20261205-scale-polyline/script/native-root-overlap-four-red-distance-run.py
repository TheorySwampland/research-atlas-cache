# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Measure the actual exterior path loss in the archived three separated-window pairings."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from importlib import import_module
import json
import subprocess
from time import monotonic

import numpy as np


base = import_module("native-root-overlap-four-run")
OUTPUT = base.OUTPUT
DESTINATION = OUTPUT/"native-root-overlap-four-red-distance-result.json"
BANDS = ("k_le_1", "k_le_2", "k_le_3", "full")
MASKS = ("exterior", "distance_ge_2")
SCORES = tuple(f"{mask}_{band}" for band in BANDS for mask in MASKS)


def replay_archived_rows(binary, L, archive, source, prior, observation_seed, repeats, score_count, *, variance=True):
    group = prior["group"]
    burn, kept = archive["burn_per_chain"], archive["retained_per_chain"]
    reports = prior["reports_per_pair"]
    raw = binary.parent/f"R{L//2}-group{group:02d}-red{reports}-k{repeats}.bin"
    plan = OUTPUT/prior["plan"]
    if not raw.is_file():
        pending = raw.with_suffix(".bin.pending")
        command = (binary, L, L//2, burn, kept, *(c["SW"] for c in source["chains"]),
                   observation_seed, repeats, plan, pending)
        subprocess.run(list(map(str, command)), check=True, timeout=240)
        pending.replace(raw)

    head = 8
    old = np.fromfile(OUTPUT/prior["raw"], dtype="=f8").reshape(3, reports, 42)
    rows = np.fromfile(raw, dtype="=f8").reshape(3, reports, head+score_count*(1+variance))
    if not np.array_equal(rows[..., :head], old[..., :head]):
        raise ValueError("an archived red source, covariance or independent blue draw changed")
    return raw, rows[..., head:head+score_count], rows[..., head+score_count:], old


def replay(binary, L, archive, source, prior):
    start = monotonic()
    group = prior["group"]
    reports, recolors = prior["reports_per_pair"], prior["recolors"]
    raw, means, mean_vars, old = replay_archived_rows(binary, L, archive, source, prior, prior["recolor_seed"],
                                                    recolors, len(SCORES))
    bounds = means.reshape(3, reports, len(BANDS), len(MASKS))
    variance = mean_vars.reshape(bounds.shape)
    error = bounds[..., -1, 0]-old[..., 9]
    if (not np.isfinite(bounds).all() or not np.isfinite(variance).all() or np.any(bounds<0) or np.any(variance<0) or
            np.any(np.diff(bounds, axis=-2) < -2e-13) or np.any(bounds[..., 1] > bounds[..., 0]+2e-13) or
            not np.allclose(bounds[..., -1, 0], old[..., 9], atol=2e-13, rtol=2e-13) or
            not np.allclose(variance[..., -1, 0], old[..., 11], atol=2e-13, rtol=2e-13)):
        raise ValueError("path nesting or the archived exterior loss and recolor variance did not close")

    means = bounds.mean(axis=1).reshape(3, len(SCORES))
    mean_vars = variance.sum(axis=1).reshape(3, len(SCORES))/reports**2
    positive = np.count_nonzero(bounds, axis=1).reshape(3, len(SCORES))
    return {"group": group, "reports_per_pair": reports, "recolors": recolors, "recolor_seed": prior["recolor_seed"],
            "plan": prior["plan"], "prior_raw": prior["raw"], "raw": str(raw.relative_to(OUTPUT)),
            "max_archived_exterior_error": float(np.max(np.abs(error))),
            "scores_by_pair": dict(zip(SCORES, means.T.tolist(), strict=True)),
            "recolor_variance_by_pair": dict(zip(SCORES, mean_vars.T.tolist(), strict=True)),
            "positive_reports_by_pair": dict(zip(SCORES, positive.T.tolist(), strict=True)),
            "elapsed_seconds": monotonic()-start}


def summarize_with_archive(rows, prior_case):
    def merged(prior, row):
        return {**prior, "scores_by_pair": {**prior["scores_by_pair"], **row["scores_by_pair"]},
                "recolor_variance_by_pair": {**prior["recolor_variance_by_pair"], **row["recolor_variance_by_pair"]}}

    groups = [merged(prior, row) for prior, row in zip(prior_case["raw"], rows, strict=True)]
    summary = base.summary(groups, prior_case["L"])
    all_estimates = summary["estimates"]
    old_estimates = prior_case["estimates"]
    for key in ("W", "K_over_W", "full_physical_over_W", "exterior_over_W"):
        for stat in ("value", "group_se"):
            if not np.isclose(all_estimates[key][stat], old_estimates[key][stat], atol=2e-15, rtol=2e-13):
                raise ValueError(f"archived {key} {stat} changed")
    return summary


def jackknife(center, omission):
    omission = list(omission)
    return {"value": center, "group_se": float(np.sqrt((len(omission)-1)*np.var(omission)))}


def summarize(rows, prior_case):
    summary = summarize_with_archive(rows, prior_case)
    all_estimates = summary["estimates"]
    estimates, deleted = {}, summary["leave_one_group_out"]

    for mask in MASKS:
        estimates[mask] = {}
        for band in BANDS:
            name = f"{mask}_{band}"
            ratio = f"{name}_over_W"
            estimates[mask][band] = {"sum_T": jackknife(all_estimates[ratio]["value"]*all_estimates["W"]["value"],
                                                       (p[ratio]*p["W"] for p in deleted)),
                                     "sum_T_over_W": all_estimates[ratio],
                                     "linear_K_lower_over_W": all_estimates[f"{name}_linear_K_lower_over_W"],
                                     "sum_T_over_W_by_pair": [all_estimates[f"{ratio}_pair_0{j}"] for j in (1, 2, 3)]}
        full, bounded = (f"{mask}_{band}_over_W" for band in ("full", "k_le_3"))
        estimates[mask]["k_ge_4"] = {"sum_T_over_W": jackknife(all_estimates[full]["value"]-all_estimates[bounded]["value"],
                                                            (p[full]-p[bounded] for p in deleted))}
    return {"R": prior_case["R"], "L": prior_case["L"], "W": all_estimates["W"],
            "archived_K_over_W": all_estimates["K_over_W"], "archived_full_physical_over_W": all_estimates["full_physical_over_W"],
            "estimates": estimates, "groups": rows,
            "leave_one_group_out": [{k: v for k, v in p.items() if k=="W" or any(k==f"{s}_over_W" for s in SCORES)}
                                    for p in deleted]}


def main(workers):
    archive, prior = (json.loads(path.read_text()) for path in (base.ARCHIVE, base.DESTINATION))
    prior_cases = {c["L"]: c for c in prior["cases"]}
    archive_cases = {c["L"]: c for c in archive["cases"]}
    if sorted(prior_cases) != list(base.SIZES) or any(len(c["raw"])!=4 for c in prior_cases.values()):
        raise ValueError("expected four frozen separated-window groups per size")
    first_data = OUTPUT/archive["cases"][0]["raw"][0]["chains"][0]["data"]
    binary, digest = base.build(first_data.parent, red_distance=True)
    start = monotonic()
    cases, groups = {}, {}

    def write_report():
        report = {"format": "native-root-overlap-four-red-distance/1", "source_digest": digest,
                  "elapsed_seconds": monotonic()-start, "original_overlap": base.DESTINATION.name,
                  "equilibrium_archive": base.ARCHIVE.name, "law": prior["law"],
                  "score": "Use the two actual opposite-label exterior window masses left by each red pairing. Count each endpoint pair with coefficient two at its minimum number of distinct red sites on any full conditional FK path. The distance mask restricts only the two endpoint masses to lattice distance at least two from the odd red root S.",
                  "normalization": "For each of the three pairings 0i|jk, the group-mean mixed covariance loss on passive windows j,k is multiplied by that group's original G_H(0,i). Average over the four groups and sum the three pairings to obtain sum_T. The archived independent-group W is the sum of the three products of complementary two-point covariances. The linear lower bound for K/W equals (2/3) sum_T/W.",
                  "uncertainty": "Use the archived four-group delete-one jackknife and recompute W in each deletion. Conditional recolor errors for sum_T/W retain the original reports. The displayed k_ge_4 remainder uses paired group deletions.",
                  "audit": "Verify archived row headers and per-row exact exterior score and its conditional recolor variance. Verify the archived W and original group errors and all nested path and distance scores.",
                  "raw_columns": [*prior["raw_head"], *SCORES, *(f"{name}_mean_variance" for name in SCORES)],
                  "cases": [cases[L] for L in sorted(cases)]}
        pending = DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
        pending.replace(DESTINATION)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {}
        for L, case in sorted(prior_cases.items()):
            archived_groups = {g["group"]: g for g in archive_cases[L]["raw"]}
            for row in case["raw"]:
                jobs[pool.submit(replay, binary, L, archive, archived_groups[row["group"]], row)] = L
        for job in as_completed(jobs):
            row, L = job.result(), jobs[job]
            groups.setdefault(L, []).append(row)
            print(f"R{L//2} group {row['group']} verified in {row['elapsed_seconds']:.1f}s", flush=True)
            if len(groups[L])==4:
                rows = {r["group"]: r for r in groups[L]}
                cases[L] = summarize([rows[r["group"]] for r in prior_cases[L]["raw"]], prior_cases[L])
                write_report()
                for mask in MASKS:
                    e = cases[L]["estimates"][mask]
                    print(f"R{L//2} {mask}, K/W linear bound " + " ".join(
                        f"{band}={e[band]['linear_K_lower_over_W']['value']:.6f}±{e[band]['linear_K_lower_over_W']['group_se']:.6f}"
                        for band in BANDS), flush=True)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    main(parser.parse_args().workers)
