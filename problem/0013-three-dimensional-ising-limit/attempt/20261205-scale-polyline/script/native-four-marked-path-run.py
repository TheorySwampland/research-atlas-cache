# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Read connected exterior-window pairs whose residual forest path meets a wired cycle."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
from importlib import import_module
import json
import subprocess
from time import monotonic

import numpy as np


forest = import_module("native-four-bridge-forest-run")
replay, base, OUTPUT = forest.replay, forest.base, forest.OUTPUT
DESTINATION = OUTPUT/"native-four-marked-path-result.json"
MASKS = forest.MASKS
MARKED = ("open_T_exterior", "open_T_distance_ge_2", "clean_T_exterior", "clean_T_distance_ge_2",
          "marked_path_exterior", "marked_path_distance_ge_2", "open_T_edges", "marked_T_edges")


def build(frozen):
    sources = sorted(frozen.glob("*.inc"))
    library_sources = ("native-bypass-repeat-soft-seam.cpp", "native-bypass-repeat-calibration-clean.hpp",
                       "native-bypass-repeat-calibration.hpp", "native-bypass-repeat.cpp")
    flag = "-DNATIVE_FOUR_MARKED_PATH"
    digest = sha256(flag.encode()+forest.SOURCE.read_bytes()+b"".join(p.read_bytes() for p in sources)+
                    b"".join((base.SCRIPT/name).read_bytes() for name in library_sources)).hexdigest()[:16]
    folder = OUTPUT/"raw/native-four-marked-path"/digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder/"native-four-marked-path"
    if not binary.is_file():
        pending = binary.with_suffix(".pending")
        cmd = ("c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-Wno-unused-function", flag,
               "-I", frozen, "-I", base.SCRIPT, forest.SOURCE, "-o", pending)
        subprocess.run(list(map(str,cmd)), check=True)
        pending.replace(binary)
    return binary, digest


def measure(binary, L, archive, source, prior, baseline, coefficient, timeout):
    start = monotonic()
    group, reports = prior["group"], prior["reports_per_pair"]
    raw = binary.parent/f"R{L//2}-group{group:02d}-red{reports}.bin"
    if not raw.is_file():
        pending = raw.with_suffix(".bin.pending")
        cmd = (binary, L, archive["burn_per_chain"], archive["retained_per_chain"], *(c["SW"] for c in source["chains"]),
               OUTPUT/prior["plan"], pending)
        subprocess.run(list(map(str,cmd)), check=True, timeout=timeout)
        pending.replace(raw)
    n_old = 8+len(forest.SCORES)+len(forest.DIAGNOSTICS)
    prior_rows = np.fromfile(OUTPUT/baseline["raw"], dtype="=f8").reshape(3, reports, n_old)
    data = np.fromfile(raw, dtype="=f8").reshape(3, reports, n_old+len(MARKED))
    if not np.array_equal(data[..., :n_old], prior_rows):
        raise ValueError("the adaptive forest or direct-bridge readout changed")
    scores = data[..., n_old:]
    if (not np.isfinite(scores).all() or np.any(scores<-2e-13) or
            np.any(scores[..., 1:6:2]>scores[..., :6:2]+2e-13) or
            np.any(scores[..., -1]>scores[..., -2]) or
            not np.allclose(scores[..., :2]-scores[..., 2:4], scores[..., 4:6], rtol=2e-13, atol=2e-13)):
        raise ValueError("the marked-path partition did not close")
    certificate = coefficient*np.maximum(0., scores[..., 4:6])
    direct_columns = [8+forest.SCORES.index(f"gain_{mask}") for mask in MASKS]
    direct = prior_rows[..., direct_columns]
    sources = {"certificate": certificate, "direct": direct, "certificate_minus_direct": certificate-direct,
               "marked_path_mass": scores[..., 4:6], "open_T": scores[..., :2]}
    means = {f"{key}_{mask}": values[..., i].mean(axis=1).tolist()
             for key, values in sources.items() for i, mask in enumerate(MASKS)}
    return {"group": group, "reports_per_pair": reports, "elapsed_seconds": monotonic()-start,
            "raw": str(raw.relative_to(OUTPUT)), "prior_raw": baseline["raw"],
            "mean_open_T_edges": float(scores[..., -2].mean()), "mean_marked_T_edges": float(scores[..., -1].mean()),
            "positive_certificate_reports": np.count_nonzero(certificate>2e-14, axis=(0, 1)).tolist(),
            "scores_by_pair": means, "recolor_variance_by_pair": {key: [0., 0., 0.] for key in means}}


def summarize(rows, prior_case):
    result = replay.summarize_with_archive(rows, prior_case)
    points, deleted = result["estimates"], result["leave_one_group_out"]
    W = points["W"]
    estimates = {}
    for name in rows[0]["scores_by_pair"]:
        key = f"{name}_over_W"
        estimates[name] = {"scaled": points[f"{name}_linear_K_lower_over_W"],
                           "paired_weighted_sum": replay.jackknife(points[key]["value"]*W["value"], (p[key]*p["W"] for p in deleted))}
    return {"R": prior_case["R"], "L": prior_case["L"], "W": W, "estimates": estimates, "groups": rows,
            "reports_used": sum(3*g["reports_per_pair"] for g in rows),
            "positive_certificate_reports": np.sum([g["positive_certificate_reports"] for g in rows], axis=0).tolist(),
            "mean_open_T_edges": float(np.mean([g["mean_open_T_edges"] for g in rows])),
            "mean_marked_T_edges": float(np.mean([g["mean_marked_T_edges"] for g in rows])),
            "leave_one_group_out": [{"W": p["W"], **{k: 2*p[f"{k}_over_W"]/3 for k in estimates}} for p in deleted]}


def main(workers, sizes, timeout):
    archive, old, baseline = (json.loads(p.read_text()) for p in (base.ARCHIVE, base.DESTINATION, forest.DESTINATION))
    prior_cases = {c["L"]: c for c in old["cases"] if c["R"] in sizes}
    archive_cases = {c["L"]: c for c in archive["cases"]}
    prior_forest = {(c["L"], g["group"]): g for c in baseline["cases"] for g in c["groups"]}
    frozen = (OUTPUT/old["cases"][0]["raw"][0]["raw"]).parent
    binary, digest = build(frozen)
    beta = archive["bulk_beta"]
    coefficient = float((1-np.tanh(beta))/(1+np.tanh(beta)))
    start = monotonic()
    groups, cases = {}, {}

    def write_report():
        report = {"format": "native-four-marked-path/1", "source_digest": digest, "elapsed_seconds": monotonic()-start,
                  "baseline": forest.DESTINATION.name, "coefficient": coefficient, "bulk_beta": beta,
                  "law": "Reproduce the original adaptive D exterior forest, permissions, and direct-bridge readout. Only then read the archived red open states of the terminal T edges. Contract the already revealed D opens and all open ordinary-blue incident edges for the bridge test. In this multigraph mark every open T edge that is not a bridge, including self-loops and the members of parallel pairs.",
                  "observable": "In the ordinary open T forest assign the original passive endpoint weights to their revealed components. Subtract the mixed mass still connected after removing all marked T edges. Multiply the resulting marked-path mass by the bulk bond coefficient. Compare this lower bound in a paired difference with the old direct-bridge gain.",
                  "normalization": "Both lower bounds use the same original red weights and 2/(3W) normalization, with four-group paired delete-one standard errors.",
                  "raw_columns": [*baseline["raw_columns"], *MARKED], "cases": [cases[L] for L in sorted(cases)]}
        pending = DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
        pending.replace(DESTINATION)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {}
        for L, case in sorted(prior_cases.items()):
            source = {g["group"]: g for g in archive_cases[L]["raw"]}
            for row in case["raw"]:
                i = row["group"]
                jobs[pool.submit(measure, binary, L, archive, source[i], row, prior_forest[L, i], coefficient, timeout)] = L
        for job in as_completed(jobs):
            row, L = job.result(), jobs[job]
            groups.setdefault(L, {})[row["group"]] = row
            print(f"R{L//2} group {row['group']} verified in {row['elapsed_seconds']:.1f}s", flush=True)
            if len(groups[L])==4:
                rows = [groups[L][r["group"]] for r in prior_cases[L]["raw"]]
                cases[L] = summarize(rows, prior_cases[L])
                write_report()
                for mask in MASKS:
                    e = {name: cases[L]["estimates"][f"{name}_{mask}"]["scaled"]
                         for name in ("certificate", "direct", "certificate_minus_direct")}
                    print(f"R{L//2} {mask} "+" ".join(f"{name}={v['value']:.7f}±{v['group_se']:.7f}" for name,v in e.items()), flush=True)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--size", type=int, nargs="+", choices=(8, 16, 32), default=(8, 16))
    parser.add_argument("--timeout", type=int, default=65)
    args = parser.parse_args()
    main(args.workers, args.size, args.timeout)
