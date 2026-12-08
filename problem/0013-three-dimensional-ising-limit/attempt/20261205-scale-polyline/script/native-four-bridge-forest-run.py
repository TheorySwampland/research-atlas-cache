# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Measure exact passive-window transmission gains from licensed exterior FK bridges."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
from importlib import import_module
import json
import subprocess
from time import monotonic

import numpy as np


replay = import_module("native-root-overlap-four-red-distance-run")
base, OUTPUT = replay.base, replay.OUTPUT
DESTINATION = OUTPUT/"native-four-bridge-forest-result.json"
SOURCE = base.SCRIPT/"native-four-bridge-forest.cpp"
MASKS = replay.MASKS
MEASURES = ("Q_old", "Q_new", "gain", "priority_half_gain", "fixed_half_gain")
SCORES = tuple(f"{measure}_{mask}" for measure in MEASURES for mask in MASKS)
DIAGNOSTICS = ("reserved", "cycle_queries", "tree_edges", "licensed", "half_budget", "cycle_rounds", "open_incident")


def build(frozen):
    inputs = sorted(frozen.glob("*.inc"))
    if len(inputs)!=9:
        raise ValueError("expected the nine frozen four-window C++ library includes")
    library_sources = ("native-bypass-repeat-soft-seam.cpp", "native-bypass-repeat-calibration-clean.hpp",
                       "native-bypass-repeat-calibration.hpp", "native-bypass-repeat.cpp")
    digest = sha256(SOURCE.read_bytes()+b"".join(path.read_bytes() for path in inputs)+
                    b"".join((base.SCRIPT/name).read_bytes() for name in library_sources)).hexdigest()[:16]
    folder = OUTPUT/"raw"/SOURCE.stem/digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder/SOURCE.stem
    if not binary.is_file():
        pending = binary.with_suffix(".pending")
        cmd = ("c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-Wno-unused-function",
               "-I", frozen, "-I", base.SCRIPT, SOURCE, "-o", pending)
        subprocess.run(list(map(str, cmd)), check=True)
        pending.replace(binary)
    return binary, digest


def measure(binary, L, archive, source, prior):
    start = monotonic()
    group, reports = prior["group"], prior["reports_per_pair"]
    burn, kept = archive["burn_per_chain"], archive["retained_per_chain"]
    raw = binary.parent/f"R{L//2}-group{group:02d}-red{reports}.bin"
    if not raw.is_file():
        pending = raw.with_suffix(".bin.pending")
        cmd = (binary, L, burn, kept, *(c["SW"] for c in source["chains"]), OUTPUT/prior["plan"], pending)
        subprocess.run(list(map(str, cmd)), check=True, timeout=75)
        pending.replace(raw)
    old = np.fromfile(OUTPUT/prior["raw"], dtype="=f8").reshape(3, reports, 42)
    rows = np.fromfile(raw, dtype="=f8").reshape(3, reports, 8+len(SCORES)+len(DIAGNOSTICS))
    if not np.array_equal(rows[..., :8], old[..., :8]):
        raise ValueError("the archived red report or ordinary blue draw changed")
    for j, pairing in enumerate(rows[..., :5].astype(int), 1):
        rng = np.random.default_rng(base.seed(L, group, f"unweighted-blue-for-{j}"))
        for a, _, partner, b, draw in pairing:
            expected = rng.choice([i for i in range(3) if i!=a]), rng.integers(kept)
            if partner!=j or expected!=(b, draw):
                raise ValueError("the ordinary blue clock differed from the uniform archived plan")

    stats = rows[..., 8+len(SCORES):]
    scores = rows[..., 8:8+len(SCORES)].reshape(3, reports, len(MEASURES), len(MASKS))
    q_old, q_new, gain, priority, fixed = np.moveaxis(scores, -2, 0)
    if (not np.isfinite(rows).all() or np.any(scores < -2e-13) or np.any(scores[..., 1]>scores[..., 0]+2e-13) or
            np.any(priority>gain+2e-13) or np.any(fixed>gain+2e-13) or
            not np.allclose(q_new-q_old, gain, rtol=2e-13, atol=2e-13) or
            np.any(stats[..., 0]!=stats[..., 1]+stats[..., 2]) or
            np.any(stats[..., 3]>stats[..., 2]) or np.any(2*stats[..., 4]>stats[..., 3])):
        raise ValueError("forest masks, rates, or half-budget consistency failed")
    difference = priority-fixed
    means = dict(zip(SCORES, scores.mean(axis=1).reshape(3, -1).T.tolist(), strict=True))
    means.update({f"priority_minus_fixed_{mask}": difference[..., i].mean(axis=1).tolist() for i, mask in enumerate(MASKS)})
    totals = {name: float(stats[..., j].mean()) for j, name in enumerate(DIAGNOSTICS)}
    return {"group": group, "reports_per_pair": reports, "elapsed_seconds": monotonic()-start,
            "raw": str(raw.relative_to(OUTPUT)), "plan": prior["plan"], "prior_raw": prior["raw"],
            "scores_by_pair": means, "recolor_variance_by_pair": {name: [0., 0., 0.] for name in means},
            "mean_diagnostics": totals, "positive_far_full_gain": int(np.count_nonzero(gain[..., 1]>2e-14)),
            "positive_far_half_gain": int(np.count_nonzero(priority[..., 1]>2e-14))}


def summarize(rows, prior_case):
    result = replay.summarize_with_archive(rows, prior_case)
    points, deleted = result["estimates"], result["leave_one_group_out"]
    W = points["W"]
    estimates = {}
    for name in rows[0]["scores_by_pair"]:
        key = f"{name}_over_W"
        estimates[name] = {"scaled": points[f"{name}_linear_K_lower_over_W"],
                           "paired_weighted_sum": replay.jackknife(points[key]["value"]*W["value"], (p[key]*p["W"] for p in deleted)),
                           "scaled_by_pair": [{k: 2*v/3 for k, v in points[f"{key}_pair_0{i}"].items()} for i in (1, 2, 3)]}
    return {"R": prior_case["R"], "L": prior_case["L"], "W": W, "estimates": estimates, "groups": rows,
            "mean_diagnostics": {key: float(np.mean([g["mean_diagnostics"][key] for g in rows])) for key in DIAGNOSTICS},
            "leave_one_group_out": [{"W": p["W"], **{k: 2*p[f"{k}_over_W"]/3 for k in estimates}} for p in deleted]}


def main(workers, sizes):
    archive, old = (json.loads(p.read_text()) for p in (base.ARCHIVE, base.DESTINATION))
    prior_cases = {c["L"]: c for c in old["cases"] if c["R"] in sizes}
    archive_cases = {c["L"]: c for c in archive["cases"]}
    if len(prior_cases)!=len(set(sizes)) or any(len(c["raw"])!=4 for c in prior_cases.values()):
        raise ValueError("the selected scales must each have four original groups")
    frozen = (OUTPUT/old["cases"][0]["raw"][0]["raw"]).parent
    binary, digest = build(frozen)
    start = monotonic()
    cases, groups = {}, {}

    def write_report():
        report = {"format": "native-four-bridge-forest/1", "source_digest": digest,
                  "elapsed_seconds": monotonic()-start, "archive": [base.ARCHIVE.name, base.DESTINATION.name],
                  "reveal": "Hold all physical D edges incident to an exterior nearest neighbor of S in reserve. Query the rest from the original red FK and contract the opens. Choose a spanning forest of the current unqueried quotient edges in ascending physical edge order, then query only its complement, contracting opens and deleting shuts. Repeat to a forest. All the terminal forest states are unread.",
                  "port_partition": "The independent, uniformly retained ordinary H-FK frame is only queried on edges touching S, including red-red. Its open edges and the revealed open D edges generate the welding permission. Upgrade tanh(J) to 2 tanh(J)/(1+tanh(J)) only on edges with equal upper endpoints under that closure.",
                  "scores": "Evaluate path transmission products on the final forest using both passive windows. Strengthening every licensed bridge yields gain. The half-budget groups licensed bridges in side-four physical cubes by their smaller original endpoint. Process the cubes in coordinate order, upgrade floor(licensed/2) in each cube, and propagate the current rates exactly between cubes. Priority uses the current distance-at-least-two single-edge marginal at the start of each cube. The fixed control uses ascending physical edge order and the same budget in every cube.",
                  "normalization": "The scaled column is two thirds of the original red-weighted three-pairing sum divided by W. Recompute W and each paired difference within the four-group delete-one errors.",
                  "raw_columns": [*old["raw_head"], *SCORES, *DIAGNOSTICS], "cases": [cases[L] for L in sorted(cases)]}
        pending = DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
        pending.replace(DESTINATION)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {}
        for L, case in sorted(prior_cases.items()):
            source = {g["group"]: g for g in archive_cases[L]["raw"]}
            for row in case["raw"]:
                jobs[pool.submit(measure, binary, L, archive, source[row["group"]], row)] = L
        for job in as_completed(jobs):
            row, L = job.result(), jobs[job]
            groups.setdefault(L, {})[row["group"]] = row
            print(f"R{L//2} group {row['group']} verified in {row['elapsed_seconds']:.1f}s", flush=True)
            if len(groups[L])==4:
                rows = [groups[L][r["group"]] for r in prior_cases[L]["raw"]]
                cases[L] = summarize(rows, prior_cases[L])
                write_report()
                for mask in MASKS:
                    estimates = {name: cases[L]["estimates"][f"{name}_{mask}"]["scaled"]
                                 for name in ("gain", "priority_half_gain", "fixed_half_gain", "priority_minus_fixed")}
                    print(f"R{L//2} {mask} "+" ".join(f"{k}={e['value']:.6f}±{e['group_se']:.6f}"
                                                     for k, e in estimates.items()), flush=True)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--size", type=int, nargs="+", choices=(8, 16, 32), default=(8, 16))
    args = parser.parse_args()
    main(args.workers, args.size)
