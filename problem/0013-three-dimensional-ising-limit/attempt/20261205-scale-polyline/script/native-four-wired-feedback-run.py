# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Replay the exterior sweep with current passive-window magnetic feedback."""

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
SOURCE = base.SCRIPT/"native-four-wired-feedback.cpp"
DESTINATION = OUTPUT/"native-four-wired-feedback-result.json"
BASELINE = OUTPUT/"native-four-wired-sweep-result.json"
MASKS = sweep.MASKS
POLICIES = ("feedback", "feedback_soft_elsewhere")
LEVEL_FIELDS = tuple(f"{name}_{mask}" for name in ("ordinary", "hard", *POLICIES) for mask in MASKS) + tuple(
    f"{policy}_{support}" for policy in POLICIES for support in ("permission", "magnetic_exterior", "magnetic_distance_ge_2"))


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
        subprocess.run(list(map(str,cmd)), check=True)
        pending.replace(binary)
    return binary, digest


def measure(binary, L, archive, source, baseline, levels, timeout):
    start = monotonic()
    group, used, reports = (baseline[k] for k in ("group", "reports_per_pair", "archived_reports_per_pair"))
    if used!=reports:
        raise ValueError("this probe requires the full original sample")
    raw = binary.parent/f"R{L//2}-group{group:02d}-red{reports}.bin"
    if not raw.is_file():
        pending = raw.with_suffix(".bin.pending")
        cmd = (binary, L, archive["burn_per_chain"], archive["retained_per_chain"], *(c["SW"] for c in source["chains"]),
               baseline["coin_seed"], OUTPUT/baseline["plan"], pending)
        subprocess.run(list(map(str,cmd)), check=True, timeout=timeout)
        pending.replace(raw)
    old = np.fromfile(OUTPUT/baseline["raw"], dtype="=f8").reshape(3, used, 10+7*len(levels))
    data = np.fromfile(raw, dtype="=f8").reshape(3, used, 8+len(LEVEL_FIELDS)*len(levels))
    old_slabs = old[..., 10:].reshape(3, used, len(levels), 7)
    slabs = data[..., 8:].reshape(3, used, len(levels), len(LEVEL_FIELDS))
    if not np.array_equal(data[..., :8], old[..., :8]) or not np.array_equal(slabs[..., :4], old_slabs[..., :4]):
        raise ValueError("the original ordinary or hard paths changed")
    plain, hard, feedback, mixed = (slabs[..., i:i+2] for i in (0, 2, 4, 6))
    counts = slabs[..., 8:].reshape(3, used, len(levels), len(POLICIES), 3)
    if (not np.isfinite(data).all() or np.any(slabs<0) or np.any(np.diff(counts, axis=-1)>0) or
            np.any(plain>feedback+2e-13) or np.any(feedback>mixed+2e-13) or np.any(mixed>hard+2e-13)):
        raise ValueError("the feedback paths violated common-coin dominance or magnetic support nesting")
    paths = {"hard": hard-plain, "feedback": feedback-plain, "feedback_soft_elsewhere": mixed-plain,
             "hard_minus_feedback": hard-feedback, "hard_minus_feedback_soft_elsewhere": hard-mixed,
             "soft_elsewhere_minus_feedback": mixed-feedback}
    means = {f"{name}_{layer}_{mask}": path[..., i, j].mean(axis=1).tolist()
             for name,path in paths.items() for i,layer in enumerate(levels) for j,mask in enumerate(MASKS)}
    positive = {name: np.count_nonzero(values>2e-14, axis=(0, 1)).tolist() for name,values in paths.items()}
    return {"group": group, "reports_per_pair": reports, "elapsed_seconds": monotonic()-start,
            "raw": str(raw.relative_to(OUTPUT)), "baseline_raw": baseline["raw"], "plan": baseline["plan"],
            "positive_reports": positive, "event_counts": counts.sum(axis=1).astype(np.int64).tolist(),
            "scores_by_pair": means, "recolor_variance_by_pair": {name: [0., 0., 0.] for name in means}}


def summarize(rows, prior, baseline):
    summary = replay.summarize_with_archive(rows, prior)
    points, deleted = summary["estimates"], summary["leave_one_group_out"]
    W = points["W"]
    estimates = {}
    for name in rows[0]["scores_by_pair"]:
        key = f"{name}_over_W"
        estimates[name] = {"scaled": points[f"{name}_linear_K_lower_over_W"],
                           "paired_weighted_sum": replay.jackknife(points[key]["value"]*W["value"], (p[key]*p["W"] for p in deleted))}

    def frequencies(keep):
        counts = np.sum([g["event_counts"] for g in keep], axis=(0, 1))
        counts = np.concatenate((counts, counts.sum(axis=0, keepdims=True)))
        return counts, counts[..., 1:]/counts[..., :1]

    totals, fractions = frequencies(rows)
    omissions = [frequencies([g for g in rows if g["group"]!=drop["group"]])[1] for drop in rows]
    permission = {}
    for k, layer in enumerate((*baseline["levels"], "all")):
        permission[str(layer)] = {}
        for i, policy in enumerate(POLICIES):
            permission[str(layer)][policy] = {"permission_updates": int(totals[k, i, 0]),
                                             "magnetic": {m: {"updates": int(totals[k,i,j+1]),
                                                               **replay.jackknife(fractions[k,i,j], (d[k,i,j] for d in omissions))}
                                                          for j,m in enumerate(MASKS)}}
    positive = {name: np.sum([g["positive_reports"][name] for g in rows], axis=0).tolist() for name in rows[0]["positive_reports"]}
    return {"R": prior["R"], "L": prior["L"], "W": W, "levels": baseline["levels"], "estimates": estimates,
            "reports_used": sum(3*g["reports_per_pair"] for g in rows), "groups": rows, "positive_reports": positive,
            "permission_support": permission,
            "leave_one_group_out": [{"W": p["W"], **{k: 2*p[f"{k}_over_W"]/3 for k in estimates}} for p in deleted]}


def main(workers, sizes, timeout):
    archive, saved, prior_sweep = (json.loads(p.read_text()) for p in (base.ARCHIVE, base.DESTINATION, BASELINE))
    originals = {c["L"]: c for c in archive["cases"]}
    baseline = {c["L"]: c for c in prior_sweep["cases"] if c["R"] in sizes}
    prior = {c["L"]: c for c in saved["cases"] if c["L"] in baseline}
    frozen = (OUTPUT/saved["cases"][0]["raw"][0]["raw"]).parent
    binary, digest = build(frozen)
    start = monotonic()
    cases, groups = {}, {}

    def write_report():
        report = {"format": "native-four-wired-feedback/1", "source_digest": digest, "elapsed_seconds": monotonic()-start,
                  "baseline": BASELINE.name, "raw_head": saved["raw_head"], "raw_level_fields": LEVEL_FIELDS,
                  "law": "Replay the same full-D archive paths, dyadic port releases, physical edge order, and one set of common uniforms. Maintain a rollback union find for the pure exterior and its two pairs of passive-window masses in each feedback replica. At an edge visit only the other current edges are included. A permission is actionable when its ends are separate in the pure exterior but together with the currently released ports. The feedback installs the full conditional rate if the two exterior components have positive cross-weight in the distance-at-least-two windows, and the free disconnected rate otherwise. The secondary feedback gives the latter permissions the half-strength rate. Only actual exterior edges are used for magnetic measurements.",
                  "diagnostics": "The unconditional update fractions count positive crossings among actionable permission visits in the corresponding feedback path. Both window masks are recorded, and the far mask drives both policies. The four nested trajectories were checked at every update, and the ordinary and hard observables agree with the archived sweep bit for bit.",
                  "normalization": "Use the original W and the same 2/3 three-pairing normalization. Paired four-group delete-one errors recompute W and each score difference. Permission support is pooled across update opportunities and jackknifed by the same four groups.",
                  "cases": [cases[L] for L in sorted(cases)]}
        pending = DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
        pending.replace(DESTINATION)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {}
        for L, case in sorted(baseline.items()):
            sources = {g["group"]: g for g in originals[L]["raw"]}
            for row in case["groups"]:
                jobs[pool.submit(measure, binary, L, archive, sources[row["group"]], row, case["levels"], timeout)] = L
        for job in as_completed(jobs):
            row, L = job.result(), jobs[job]
            groups.setdefault(L, {})[row["group"]] = row
            print(f"R{L//2} group {row['group']} verified in {row['elapsed_seconds']:.1f}s", flush=True)
            if len(groups[L])==4:
                rows = [groups[L][g["group"]] for g in prior[L]["raw"]]
                cases[L] = summarize(rows, prior[L], baseline[L])
                write_report()
                c = cases[L]
                for layer in c["levels"]:
                    fields = ("hard", *POLICIES, "hard_minus_feedback", "hard_minus_feedback_soft_elsewhere")
                    estimates = {key: c["estimates"][f"{key}_{layer}_distance_ge_2"]["scaled"] for key in fields}
                    print(f"R{L//2} far layer {layer} "+" ".join(f"{k}={e['value']:.6f}±{e['group_se']:.6f}"
                                                                for k,e in estimates.items()), flush=True)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--size", type=int, nargs="+", choices=(8, 16), default=(8,))
    parser.add_argument("--timeout", type=int, default=70)
    args = parser.parse_args()
    main(args.workers, args.size, args.timeout)
