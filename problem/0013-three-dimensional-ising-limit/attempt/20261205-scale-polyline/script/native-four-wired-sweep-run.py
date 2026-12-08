# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Run one exact exterior FK heat-bath sweep at each real-port release layer."""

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
SOURCE = base.SCRIPT/"native-four-wired-sweep.cpp"
FOREST_SOURCE = base.SCRIPT/"native-four-bridge-forest.cpp"
REWEIGHT = OUTPUT/"native-root-overlap-four-reweight-result.json"
MASKS = replay.MASKS
LEVEL_FIELDS = ("plain_exterior", "plain_distance_ge_2", "wired_exterior", "wired_distance_ge_2",
                "gain_exterior", "gain_distance_ge_2", "extra_open_edges")


def build(frozen):
    frozen_inputs = sorted(frozen.glob("*.inc"))
    if len(frozen_inputs)!=9:
        raise ValueError("expected the nine frozen four-window C++ library includes")
    common, sep, _ = FOREST_SOURCE.read_bytes().partition(b"\nclass ForestReadout")
    if not sep:
        raise ValueError("could not find the common archive replay boundary")
    common += b"\n} // namespace native_four_bridge_forest\n"
    library_sources = ("native-bypass-repeat-soft-seam.cpp", "native-bypass-repeat-calibration-clean.hpp",
                       "native-bypass-repeat-calibration.hpp", "native-bypass-repeat.cpp")
    digest = sha256(SOURCE.read_bytes()+common+b"".join(path.read_bytes() for path in frozen_inputs)+
                    b"".join((base.SCRIPT/name).read_bytes() for name in library_sources)).hexdigest()[:16]
    folder = OUTPUT/"raw"/SOURCE.stem/digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder/SOURCE.stem
    if not binary.is_file():
        (folder/"native-four-bridge-replay.inc").write_bytes(common)
        pending = binary.with_suffix(".pending")
        cmd = ("c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-Wno-unused-function",
               "-I", folder, "-I", frozen, "-I", base.SCRIPT, SOURCE, "-o", pending)
        subprocess.run(list(map(str, cmd)), check=True)
        pending.replace(binary)
    return binary, digest


def select_rows(L, group, reports, cap):
    if not cap or cap>=reports:
        return np.broadcast_to(np.arange(reports), (3, reports))
    selected = []
    for partner in (1, 2, 3):
        rng = np.random.default_rng(base.seed(L, group, f"wired-sweep-uniform-report-{partner}"))
        selected.append(np.sort(rng.permutation(reports)[:cap]))
    return np.asarray(selected)


def measure(binary, L, archive, source, prior, physical_ref, reweight_ref, cap, timeout):
    start = monotonic()
    group, reports = prior["group"], prior["reports_per_pair"]
    burn, kept = archive["burn_per_chain"], archive["retained_per_chain"]
    selected = select_rows(L, group, reports, cap)
    used = selected.shape[-1]
    pairs = np.arange(3)[:, None]
    ordinal = (pairs*reports+selected).ravel().tolist()
    levels = tuple(2**j for j in range(2, L.bit_length()))
    seed = base.seed(L, group, "wired-sweep-common-coins")
    raw = binary.parent/f"R{L//2}-group{group:02d}-used{used}-of{reports}.bin"
    plan = raw.with_suffix(".plan")
    if not raw.is_file():
        old_plan = (OUTPUT/prior["plan"]).read_text().splitlines()
        if int(old_plan[0])!=3*reports or len(old_plan)!=3*reports+1:
            raise ValueError("the archived pairing report count changed")
        plan.write_text(f"{len(ordinal)}\n"+"\n".join(f"{i} {old_plan[i+1]}" for i in ordinal)+"\n")
        pending = raw.with_suffix(".bin.pending")
        cmd = (binary, L, burn, kept, *(c["SW"] for c in source["chains"]), seed, plan, pending)
        subprocess.run(list(map(str, cmd)), check=True, timeout=timeout)
        pending.replace(raw)

    old = np.fromfile(OUTPUT/prior["raw"], dtype="=f8").reshape(3, reports, 42)[pairs, selected, :]
    rows = np.fromfile(raw, dtype="=f8").reshape(3, used, 10+len(levels)*len(LEVEL_FIELDS))
    if not np.array_equal(rows[..., :8], old[..., :8]):
        raise ValueError("the archived red or ordinary blue draw changed")
    initial = rows[..., 8:10]
    by_level = rows[..., 10:].reshape(3, used, len(levels), len(LEVEL_FIELDS))
    if (not np.isfinite(rows).all() or np.any(by_level<0) or
            np.any(by_level[..., 1:6:2]>by_level[..., :6:2]+2e-13) or
            not np.allclose(by_level[..., 2:4]-by_level[..., :2], by_level[..., 4:6], rtol=2e-13, atol=2e-13)):
        raise ValueError("the two FK paths did not preserve exact readout dominance or endpoint nesting")

    rew_report, rew_group = reweight_ref
    rew_cols = rew_report["raw_columns"]
    rew = np.fromfile(OUTPUT/rew_group["raw"], dtype="=f8").reshape(3, reports, len(rew_cols))[pairs, selected, :]
    if not np.array_equal(rew[..., :8], old[..., :8]):
        raise ValueError("the archived exterior reference did not match the draw")
    I_D = rew[..., [rew_cols.index(f"I_D_{mask}") for mask in MASKS]]
    if not np.allclose(initial, I_D, rtol=2e-13, atol=2e-14):
        raise ValueError("the initial red D covariance did not reproduce the archived value")
    pair_full, pair_ext = (rew[..., [rew_cols.index(f"{name}_{mask}") for mask in MASKS]] for name in ("I_full", "I_ext"))
    physical_report, ph_group = physical_ref
    ph_cols = physical_report["raw_columns"]
    physical = np.fromfile(OUTPUT/ph_group["raw"], dtype="=f8").reshape(3, reports, len(ph_cols))[pairs, selected, :]
    if not np.array_equal(physical[..., :8], old[..., :8]):
        raise ValueError("the archived physical loss did not match the draw")
    full = physical[..., [ph_cols.index(f"{mask}_full") for mask in MASKS]]
    B = full-(pair_full-pair_ext)
    sources = {"initial": initial, "archived_B": B, "B_minus_terminal_gain": B-by_level[..., -1, 4:6]}
    counts, extra = {}, {}
    last = np.zeros_like(B)
    for i, layer in enumerate(levels):
        slab = by_level[..., i, :]
        for name, offset in (("plain", 0), ("wired", 2), ("gain", 4)):
            sources[f"{name}_{layer}"] = slab[..., offset:offset+2]
        sources[f"increase_{layer}"] = slab[..., 4:6]-last
        last = slab[..., 4:6]
        counts[str(layer)] = np.count_nonzero(last>2e-14, axis=(0, 1)).tolist()
        extra[str(layer)] = float(slab[..., -1].mean())
    means = {f"{key}_{mask}": value[..., i].mean(axis=1).tolist()
             for key, value in sources.items() for i, mask in enumerate(MASKS)}
    return {"group": group, "archived_reports_per_pair": reports, "reports_per_pair": used,
            "original_row_ordinals": ordinal, "coin_seed": seed, "elapsed_seconds": monotonic()-start,
            "raw": str(raw.relative_to(OUTPUT)), "plan": str(plan.relative_to(OUTPUT)), "prior_raw": prior["raw"],
            "initial_D_archive_max_error": float(np.max(np.abs(initial-I_D))),
            "positive_gain_reports_by_layer": counts, "mean_extra_open_edges_by_layer": extra,
            "scores_by_pair": means, "recolor_variance_by_pair": {name: [0., 0., 0.] for name in means}}


def summarize(rows, prior_case):
    result = replay.summarize_with_archive(rows, prior_case)
    points, deleted = result["estimates"], result["leave_one_group_out"]
    W = points["W"]
    estimates = {}
    for name in rows[0]["scores_by_pair"]:
        key = f"{name}_over_W"
        estimates[name] = {"scaled": points[f"{name}_linear_K_lower_over_W"],
                           "paired_weighted_sum": replay.jackknife(points[key]["value"]*W["value"], (p[key]*p["W"] for p in deleted))}
    support = sum(3*g["reports_per_pair"] for g in rows)
    levels = tuple(2**j for j in range(2, prior_case["L"].bit_length()))
    positive = {str(k): np.sum([r["positive_gain_reports_by_layer"][str(k)] for r in rows], axis=0).tolist() for k in levels}
    extra = {str(k): float(np.mean([r["mean_extra_open_edges_by_layer"][str(k)] for r in rows])) for k in levels}
    return {"R": prior_case["R"], "L": prior_case["L"], "W": W, "levels": levels, "estimates": estimates,
            "reports_used": support, "positive_gain_reports_by_layer": positive, "mean_extra_open_edges_by_layer": extra,
            "groups": rows, "leave_one_group_out": [{"W": p["W"], **{k: 2*p[f"{k}_over_W"]/3 for k in estimates}} for p in deleted]}


def main(workers, sizes, cap, timeout):
    archive, old, physical, reweight = (json.loads(p.read_text()) for p in (base.ARCHIVE, base.DESTINATION, replay.DESTINATION, REWEIGHT))
    prior_cases = {c["L"]: c for c in old["cases"] if c["R"] in sizes}
    archive_cases = {c["L"]: c for c in archive["cases"]}
    ph_groups, rew_groups = ({(c["L"], g["group"]): (p, g) for c in p["cases"] for g in c["groups"]}
                             for p in (physical, reweight))
    if len(prior_cases)!=len(set(sizes)) or any(len(c["raw"])!=4 for c in prior_cases.values()):
        raise ValueError("each selected size must use all four original groups")
    frozen = (OUTPUT/old["cases"][0]["raw"][0]["raw"]).parent
    binary, digest = build(frozen)
    start = monotonic()
    cases, groups = {}, {}
    selected_sizes = sorted(set(sizes))
    size_label = "-".join(map(str, selected_sizes))
    suffix = ""
    if cap:
        suffix = f"-cap{cap}-R{size_label}"
    elif selected_sizes != [8, 16]:
        suffix = f"-R{size_label}"
    destination = OUTPUT/f"native-four-wired-sweep{suffix}-result.json"

    def write_report():
        report = {"format": "native-four-wired-sweep/1", "source_digest": digest, "elapsed_seconds": monotonic()-start,
                  "archive": [base.ARCHIVE.name, base.DESTINATION.name, replay.DESTINATION.name, REWEIGHT.name],
                  "plan": "Use the original red and independent ordinary blue archive rows. If a row cap is applied, select a uniform subset of original ordinal indices independently for each size, group and red pairing, without reading source weights or either FK graph.",
                  "sweep": "Start both states from the actual red D exterior. Use one full sweep per dyadic cube side 4,8,...,L, fixed origin, in ascending physical exterior edge order. At each stage add only the actually open independent-blue edges touching S whose endpoints are in a common dyadic cube. Keep all previous stage permissions. For each D edge use the same fresh uniform in both replicas, with probability tanh(J) if its ends are disconnected after its deletion or 1-exp(-2J) if connected. In the modified replica only, this test includes the already released incident edges. Rollback union finds implement the actual ordered single-bond updates, without a batch approximation.",
                  "observables": "Measure g*h on clusters formed solely by actual open D bonds in each state after every sweep, with passive endpoints outside S or at lattice distance at least two. Gain is modified minus ordinary, and increase is the paired change in this gain since the previous layer. The matching B reference is the archived physical loss minus ordinary blue reconnection on the same selected original reports.",
                  "normalization": "Scaled values use the original 2/(3W) weighted three-pairing sum. Every difference and W is recomputed with the original four-group delete-one errors.",
                  "raw_head": [*old["raw_head"], "initial_exterior", "initial_distance_ge_2"], "raw_level_fields": LEVEL_FIELDS,
                  "cases": [cases[L] for L in sorted(cases)]}
        pending = destination.with_suffix(".pending")
        pending.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
        pending.replace(destination)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {}
        for L, case in sorted(prior_cases.items()):
            source = {g["group"]: g for g in archive_cases[L]["raw"]}
            for row in case["raw"]:
                i = row["group"]
                jobs[pool.submit(measure, binary, L, archive, source[i], row, ph_groups[L, i], rew_groups[L, i], cap, timeout)] = L
        for job in as_completed(jobs):
            row, L = job.result(), jobs[job]
            groups.setdefault(L, {})[row["group"]] = row
            print(f"R{L//2} group {row['group']} verified {row['reports_per_pair']} rows/pair in {row['elapsed_seconds']:.1f}s", flush=True)
            if len(groups[L])==4:
                rows = [groups[L][r["group"]] for r in prior_cases[L]["raw"]]
                cases[L] = summarize(rows, prior_cases[L])
                write_report()
                for mask in MASKS:
                    case = cases[L]
                    fields = [*(f"gain_{k}" for k in case["levels"]), "archived_B"]
                    estimates = {key: case["estimates"][f"{key}_{mask}"]["scaled"] for key in fields}
                    print(f"R{L//2} {mask} "+" ".join(f"{k}={e['value']:.6f}±{e['group_se']:.6f}"
                                                     for k, e in estimates.items()), flush=True)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--size", type=int, nargs="+", choices=(8, 16, 32), default=(8, 16))
    parser.add_argument("--cap", type=int, default=0, help="report cap per original group and pairing; 0 keeps all archive rows")
    parser.add_argument("--timeout", type=int, default=100, help="subprocess timeout in seconds per original group")
    args = parser.parse_args()
    if args.cap<0 or args.timeout<1:
        parser.error("the report cap must be nonnegative and the timeout positive")
    main(args.workers, args.size, args.cap, args.timeout)
