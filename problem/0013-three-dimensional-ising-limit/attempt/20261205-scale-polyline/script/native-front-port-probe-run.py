# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Replay the original four-window reports and probe two-source exterior frontiers."""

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
sweep = import_module("native-four-wired-sweep-run")
SOURCE = base.SCRIPT / "native-front-port-probe.cpp"
DRAW_FIELDS = ("a", "b", "U_size", "V_size", "unqueried_bridges", "queried_closed_crossings", "sum_J",
               "hard_bypass", "single_red_direct", "loose_two_red", "k", "best_carrier_separation")
WITNESS_FIELDS = ("frozen_B_representative", "U_edge", "B_left_edge", "B_right_edge", "V_edge")
WIDE_FIELDS = ("B_first_birth_count", *WITNESS_FIELDS)
LAYER_FIELDS = (*WITNESS_FIELDS, *(f"wide_distinct_{name}" for name in WIDE_FIELDS),
                *(f"wide_any_{name}" for name in WIDE_FIELDS))
BRIDGE_EDGES = (1, 2, 3, 5, 9, 17, 33, 65, 129, np.inf)
P_EDGES = (0., .1, .5, .9, .95, .99, .999, 1.0000001)
P_KEYS = ("lt_.1", ".1_to_.5", ".5_to_.9", ".9_to_.95", ".95_to_.99", ".99_to_.999", "ge_.999")
FIELD = {name: i for i, name in enumerate(DRAW_FIELDS)}
RATIOS = {
    "strict_multilayer_share_of_baseline": ("mass_k_ge_2", "I_distance_ge_2"),
    "strict_multilayer_share_of_hard_bypass_mass": ("mass_k_ge_2", "mass_hard_bypass"),
    "strict_multilayer_gain_share_of_hard_bypass_gain": ("gain_soft_k_ge_2", "gain_hard_bypass"),
    "all_strict_gain_share_of_hard_bypass_gain": ("gain_soft_all", "gain_hard_bypass"),
    "unsaturated_multilayer_share_of_multilayer": ("mass_multilayer_p_.1_to_.9", "mass_k_ge_2"),
    "wide_distinct_multilayer_gain_share_of_hard_bypass_gain": ("gain_soft_wide_distinct_k_ge_2", "gain_hard_bypass"),
    "wide_any_multilayer_gain_share_of_hard_bypass_gain": ("gain_soft_wide_any_k_ge_2", "gain_hard_bypass"),
}


def build(frozen):
    frozen_includes = sorted(frozen.glob("*.inc"))
    if len(frozen_includes) != 9:
        raise ValueError("expected nine frozen archive includes")
    common, marker, _ = sweep.FOREST_SOURCE.read_bytes().partition(b"\nclass ForestReadout")
    if not marker:
        raise ValueError("could not find the archive replay boundary")
    common += b"\n} // namespace native_four_bridge_forest\n"
    archive_sources = ("native-bypass-repeat-soft-seam.cpp", "native-bypass-repeat-calibration-clean.hpp",
                       "native-bypass-repeat-calibration.hpp", "native-bypass-repeat.cpp")
    digest = sha256(SOURCE.read_bytes() + common + b"".join(path.read_bytes() for path in frozen_includes) +
                    b"".join((base.SCRIPT / name).read_bytes() for name in archive_sources)).hexdigest()[:16]
    folder = OUTPUT / "raw" / SOURCE.stem / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / SOURCE.stem
    if not binary.is_file():
        (folder / "native-four-bridge-replay.inc").write_bytes(common)
        pending = binary.with_suffix(".pending")
        cmd = ("c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-Wno-unused-function",
               "-I", folder, "-I", frozen, "-I", base.SCRIPT, SOURCE, "-o", pending)
        subprocess.run(list(map(str, cmd)), check=True)
        pending.replace(binary)
    return binary, digest


def bridge_key(lower, upper):
    if np.isinf(upper):
        return f"ge_{lower}"
    if upper == lower + 1:
        return str(lower)
    return f"{lower}_to_{upper - 1}"


def quantify(rows, draws, layers_raw, L):
    a, b, u, v, n_bridge, queried, total_J, hard, direct, loose, k, distance = (
        draws[..., FIELD[name]] for name in DRAW_FIELDS)
    active = a >= 0
    far = rows[..., 9]
    witnesses = layers_raw[..., :len(WITNESS_FIELDS)]
    present = witnesses[..., 0] >= 0
    valid_ports = (witnesses[..., 1:] >= 0).all(axis=-1)
    if (not np.array_equal(active, np.broadcast_to((far > 0.)[..., None], active.shape)) or
            not np.array_equal(present, valid_ports) or not np.array_equal(present.sum(axis=-1), k) or
            np.any(k > loose * witnesses.shape[-2]) or np.any(direct > hard) or np.any(loose > hard) or
            np.any(active & ((a == b) | (u <= 0) | (v <= 0) | (n_bridge <= 0) | (total_J <= 0))) or
            np.any((k < 2) != (distance < 0)) or np.any(queried < 0)):
        raise ValueError("magnetic endpoint, frontier or parallel-path audit failed")
    layers = witnesses.shape[-2]
    k1, k2 = k >= 1, k >= 2
    separated = k2 & (distance >= L / 16)
    # Compute 1-p from the log coupling even when tanh would round to one.
    q = np.exp(-2 * total_J)
    one_minus_p = 2 * q / (1 + q)
    p = 1 - one_minus_p
    soft = np.tanh(k * np.arctanh(1 / layers))
    gain = one_minus_p * soft / (1 + p * soft)
    hard_gain = one_minus_p / (1 + p)
    if np.any(gain > hard_gain):
        raise ValueError("soft response exceeded hard response")
    non_saturated = (p >= .1) & (p <= .9)
    conditions = {
        "k_eq_0": active & ~k1, "k_eq_1": k == 1, "k_ge_1": k1, "k_ge_2": k2,
        "hard_bypass": hard > 0, "single_red_direct": direct > 0, "loose_two_red": loose > 0,
        "strict_without_direct": k1 & (direct == 0), "multilayer_without_direct": k2 & (direct == 0),
        "multilayer_separated": separated, "multilayer_p_.1_to_.9": k2 & non_saturated,
        "eligible_separated_unsaturated": separated & non_saturated,
        "p_.1_to_.9": active & non_saturated, "p_ge_.99": active & (p >= .99),
        "p_ge_.999": active & (p >= .999), "had_queried_closed_crossing": active & (queried > 0),
    }
    for j in range(layers):
        conditions[f"selected_birth_{2 ** (j + 2)}"] = present[..., j]
    for low, high in zip(BRIDGE_EDGES[:-1], BRIDGE_EDGES[1:], strict=True):
        interval = (n_bridge >= low) & (n_bridge < high)
        key = bridge_key(low, high)
        conditions[f"bridges_{key}"] = interval
        conditions[f"multilayer_bridges_{key}"] = interval & k2
    for low, high, key in zip(P_EDGES[:-1], P_EDGES[1:], P_KEYS, strict=True):
        interval = active & (p >= low) & (p < high)
        conditions[f"p_{key}"] = interval
        conditions[f"multilayer_p_{key}"] = interval & k2
    sample_scores = {f"mass_{name}": incidence for name, incidence in conditions.items()}
    sample_scores.update({"gain_soft_all": gain, "gain_soft_k_eq_1": gain * (k == 1), "gain_soft_k_ge_2": gain * k2,
                          "gain_soft_without_direct": gain * (direct == 0), "gain_soft_k_ge_2_without_direct": gain * k2 * (direct == 0),
                          "gain_soft_k_ge_2_separated": gain * separated,
                          "gain_soft_eligible_separated_unsaturated": gain * separated * non_saturated,
                          "gain_hard_bypass": hard_gain * hard, "gain_hard_single_red_direct": hard_gain * direct,
                          "gain_hard_loose_two_red": hard_gain * loose, "gain_hard_strict": hard_gain * k1,
                          "gain_hard_multilayer": hard_gain * k2})
    wide_counts = {}
    for j, kind in enumerate(("wide_distinct", "wide_any")):
        offset = len(WITNESS_FIELDS) + j * len(WIDE_FIELDS)
        block = layers_raw[..., offset:offset + len(WIDE_FIELDS)]
        counts = block[..., 0]
        wide_counts[kind] = counts
        on_layer = counts > 0
        stored = block[..., 1:] >= 0
        if np.any(counts < 0) or not np.array_equal(stored, np.broadcast_to(on_layer[..., None], stored.shape)):
            raise ValueError("wide birth counts disagree with their geometric witnesses")
        number = counts.sum(axis=-1)
        k_wide = on_layer.sum(axis=-1)
        multi = k_wide >= 2
        no_direct = direct == 0
        same = (counts >= 2).any(axis=-1)
        if np.any((k_wide > 0) & (hard == 0)) or (j == 0 and not np.array_equal(loose > 0, k_wide > 0)):
            raise ValueError("wide witnesses have no frozen hard bypass or disagree with the loose comparator")
        t_wide = np.tanh(k_wide * np.arctanh(1 / layers))
        wide_gain = one_minus_p * t_wide / (1 + p * t_wide)
        indicators = {"k_ge_1": k_wide >= 1, "k_ge_2": multi, "k_ge_2_without_direct": multi & no_direct,
                      "k_ge_2_p_.1_to_.9": multi & non_saturated, "B_ge_2_anywhere": number >= 2,
                      "B_ge_2_same_birth_layer": same, "B_ge_2_only_same_birth_layer": same & ~multi}
        for n, indicator in indicators.items():
            sample_scores[f"mass_{kind}_{n}"] = indicator
        for level in range(layers):
            sample_scores[f"mass_{kind}_birth_{2 ** (level + 2)}"] = on_layer[..., level]
        for reward_name, reward in (("soft", wide_gain), ("hard", hard_gain)):
            sample_scores[f"gain_{reward_name}_{kind}_k_ge_2"] = reward * multi
            sample_scores[f"gain_{reward_name}_{kind}_k_ge_2_without_direct"] = reward * multi * no_direct
        sample_scores[f"gain_soft_{kind}_all"] = wide_gain
    if np.any(np.cumsum(wide_counts["wide_any"], axis=-1) < np.cumsum(wide_counts["wide_distinct"], axis=-1)):
        raise ValueError("wider criteria lost an already eligible middle component")
    pair_means = {"I_exterior": rows[..., 8].mean(axis=1).tolist(), "I_distance_ge_2": far.mean(axis=1).tolist()}
    means_var = {name: [0., 0., 0.] for name in pair_means}
    support = {"endpoint_draws_with_positive_I": active.sum(axis=(1, 2)).tolist()}
    for name, reward in sample_scores.items():
        pair_means[name] = (far * reward.mean(axis=-1)).mean(axis=1).tolist()
        if reward.shape[-1] > 1:
            means_var[name] = ((far ** 2 * reward.var(axis=-1, ddof=1)).sum(axis=1) /
                               (reward.shape[-1] * far.shape[-1] ** 2)).tolist()
        else:
            means_var[name] = [0., 0., 0.]
        if name.startswith("mass_"):
            support[name[5:]] = reward.sum(axis=(1, 2)).tolist()
    return pair_means, means_var, support


def measure(binary, L, archive, source, prior, reweight, K, timeout):
    start = monotonic()
    group, reports = prior["group"], prior["reports_per_pair"]
    seed = base.seed(L, group, "front-port-magnetic-pairs")
    levels = L.bit_length() - 2
    per_draw = len(DRAW_FIELDS) + levels * len(LAYER_FIELDS)
    raw = binary.parent / f"R{L // 2}-group{group:02d}-all{reports}-K{K}.bin"
    if not raw.is_file():
        pending = raw.with_suffix(".bin.pending")
        command = (binary, L, archive["burn_per_chain"], archive["retained_per_chain"], *(c["SW"] for c in source["chains"]),
                   seed, K, OUTPUT / prior["plan"], pending)
        subprocess.run(list(map(str, command)), check=True, timeout=timeout)
        pending.replace(raw)
    rows = np.fromfile(raw, dtype="=f8").reshape(3, reports, 10 + K * per_draw)
    old = np.fromfile(OUTPUT / prior["raw"], dtype="=f8").reshape(3, reports, 42)
    report, group_reweight = reweight
    cols = report["raw_columns"]
    expected = np.fromfile(OUTPUT / group_reweight["raw"], dtype="=f8").reshape(3, reports, len(cols))
    D = expected[..., [cols.index(f"I_D_{mask}") for mask in replay.MASKS]]
    if not np.array_equal(rows[..., :8], old[..., :8]) or not np.array_equal(old[..., :8], expected[..., :8]):
        raise ValueError("archived draws or red samples did not replay")
    if not np.isfinite(rows).all() or not np.allclose(D, rows[..., 8:10], rtol=2e-13, atol=2e-14):
        raise ValueError("archived exterior magnetic masses did not replay")
    draws = rows[..., 10:].reshape(3, reports, K, per_draw)
    layers_raw = draws[..., len(DRAW_FIELDS):].reshape(3, reports, K, levels, len(LAYER_FIELDS))
    means, variances, support = quantify(rows, draws, layers_raw, L)
    return {"group": group, "reports_per_pair": reports, "endpoint_draws_per_positive_I": K, "coin_seed": seed,
            "elapsed_seconds": monotonic() - start, "plan": prior["plan"], "raw": str(raw.relative_to(OUTPUT)),
            "prior_raw": prior["raw"], "I_D_archive_max_error": float(np.max(np.abs(D - rows[..., 8:10]))),
            "scores_by_pair": means, "recolor_variance_by_pair": variances, "counts_by_pair": support}


def summarize(groups, prior):
    summary = replay.summarize_with_archive(groups, prior)
    raw_estimates, deleted = summary["estimates"], summary["leave_one_group_out"]
    estimates = {name: {**raw_estimates[f"{name}_linear_K_lower_over_W"],
                        "endpoint_mc_se": 2 * raw_estimates[f"{name}_over_W"]["conditional_recolor_se"] / 3}
                 for name in groups[0]["scores_by_pair"]}
    ratio_estimates = {}
    for ratio, (n, d) in RATIOS.items():
        if estimates[d]["value"] > 0. and all(p[f"{d}_over_W"] > 0 for p in deleted):
            ratio_estimates[ratio] = replay.jackknife(estimates[n]["value"] / estimates[d]["value"],
                                                        (p[f"{n}_over_W"] / p[f"{d}_over_W"] for p in deleted))
        else:
            ratio_estimates[ratio] = None
    counts = {name: np.sum([g["counts_by_pair"][name] for g in groups], axis=0).tolist()
              for name in groups[0]["counts_by_pair"]}
    return {"L": prior["L"], "R": prior["R"], "W": raw_estimates["W"],
            "archived_K_over_W": raw_estimates["K_over_W"], "levels": summary["levels"][2:],
            "reports": 3 * sum(g["reports_per_pair"] for g in groups), "estimates": estimates,
            "ratios": ratio_estimates, "counts_by_pair": counts, "groups": groups,
            "leave_one_group_out": [{"W": p["W"], **{name: 2 * p[f"{name}_over_W"] / 3 for name in estimates}} for p in deleted]}


def main(workers, sizes, K, timeout):
    archive, prior, reweight = (json.loads(p.read_text()) for p in (base.ARCHIVE, base.DESTINATION, sweep.REWEIGHT))
    old = {c["L"]: c for c in prior["cases"] if c["R"] in sizes}
    chains = {(c["L"], g["group"]): g for c in archive["cases"] for g in c["raw"]}
    rew = {(c["L"], g["group"]): (reweight, g) for c in reweight["cases"] for g in c["groups"]}
    if len(old) != len(set(sizes)) or any(len(c["raw"]) != 4 for c in old.values()):
        raise ValueError("expected all four original groups for each size")
    frozen = (OUTPUT / prior["cases"][0]["raw"][0]["raw"]).parent
    binary, digest = build(frozen)
    groups, cases = {}, {}
    start = monotonic()
    size_label = "-".join(map(str, sorted(set(sizes))))
    destination = OUTPUT / f"native-front-port-probe-R{size_label}-K{K}-wide-result.json"

    def write_report():
        report = {"format": "native-front-port-probe/2", "elapsed_seconds": monotonic() - start,
                  "source_digest": digest, "archives": [base.ARCHIVE.name, base.DESTINATION.name, sweep.REWEIGHT.name],
                  "endpoint_sampling": f"All original red reports and pairings. In each report with I>0, draw {K} pairs independently with replacement from the actual D-connected g(a)h(b) distribution; both original passive windows are masked to lattice distance at least 2 from S. Every score uses I times its endpoint average.",
                  "frontier": "Start one fixed FIFO queue with g endpoint then h endpoint. Query D edges only when the opposite endpoint is unassigned, in physical bond-index order. Assign open arrivals to the side of the popped vertex. F consists of cross-side bonds excluding those already examined closed. Keep all other D bonds fixed. Audits verify every sampled connected pair has a physically open bond in F. One closed state found by the adaptive exploration stays frozen even if its two endpoints are later assigned opposite sides.",
                  "parallel": "At each side 4,8,...,L use only the actual independently sampled H-FK bonds touching S and released by that tile. A strict witness is U-C-B-D-V with distinct final red components C,D and one frozen ordinary exterior component B. On each red leg its two boundary bonds use distinct red carriers. The four exterior ports are distinct because the B-side ports belong to distinct red components, and U,V,B are disjoint. Select at most one new (B,C_final,D_final) at its first eligible layer, regardless of whether a witness was selected when it first appeared. Selected witnesses cannot reuse B or either final red component. Prefer the greatest minimum periodic Manhattan distance between the candidate's four red carriers and the carriers of any previously selected witness. Separation for a pair is the minimum of its sixteen carrier-pair distances, and an event is separated if some selected pair has this minimum at least R/8.",
                  "comparators": "Hard bypass uses any U-to-V path in the final union of actual frozen D components and actual incident H bonds, with F withheld. Single-red direct uses a common red component between U and V. Loose two-red requires an actual U-C-B-D-V at a layer with C != D at that layer, permitting a common carrier within either red leg and allowing eventual coalescence of C and D.",
                  "wide_parallel": "The same draws also record the first qualifying layer separately for each distinct frozen middle component B. Each middle component must have two distinct physical exterior contact sites, one connected to U and one to V by actual red bonds released on the layer. Different middles may reuse red components, red carriers and magnetic terminal contacts. The wide_distinct variant requires separate red components for the two legs on the birth layer. The wide_any variant lets the two legs use the same red component. Use one distinct B per occupied birth layer. A same-birth diagnostic counts at least two distinct B first qualifying together, with a separate subset where every eligible B was born on that one layer. Wide variants report multicandidate gains with and without a direct red connection, plus the most available gain on the multicandidate subset obtained by taking t=1 there.",
                  "reward": "For p=tanh(sum_F J) and n dyadic layers, parallel selected k gives t=tanh(k*atanh(1/n)). Conditional unweighted gain is p(1-p)t/(1+pt). The connected endpoint sampling already supplies p, so use only (1-p)t/(1+pt) in the draw average. Use t=1 for eligible hard comparisons. Residual B is held open, so its spin transmission in its selected leg is one. The eligible-separated-unsaturated subset requires k>=2, a selected pair separated by R/8, and p in [.1,.9].",
                  "normalization": "All magnetizations and gains are reported in the archived four-window units (2/3) sum_i G_red_i score_i/W. Original group red weights and cross-group W are recomputed in each of the four delete-one omissions. endpoint_mc_se gives only the additional within-report endpoint draw component.",
                  "raw_layout": {"row_prefix": [*prior["raw_head"], "I_exterior", "I_distance_ge_2"],
                                 "draw_columns": DRAW_FIELDS, "layer_witness_columns": LAYER_FIELDS,
                                 "source_and_witness_encoding": "Each draw has its draw fields followed by one witness block per layer, earliest first. Site and physical edge indices are zero-based original archive IDs. Missing draws or witnesses have index -1. The four stored incident edge IDs locate the actual exterior ports and red carriers. Each wide block stores the count of B components with first birth at that layer and the first such witness in the fixed ordering."},
                  "cases": [cases[L] for L in sorted(cases)]}
        pending = destination.with_suffix(".pending")
        pending.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
        pending.replace(destination)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {}
        for L, case in sorted(old.items()):
            for row in case["raw"]:
                group = row["group"]
                jobs[pool.submit(measure, binary, L, archive, chains[L, group], row, rew[L, group], K, timeout)] = L
        for job in as_completed(jobs):
            row, L = job.result(), jobs[job]
            groups.setdefault(L, {})[row["group"]] = row
            print(f"R{L // 2} group {row['group']}: {row['reports_per_pair']} archive rows/pair, {row['elapsed_seconds']:.1f}s", flush=True)
            if len(groups[L]) == 4:
                cases[L] = summarize([groups[L][r["group"]] for r in old[L]["raw"]], old[L])
                write_report()
                e = cases[L]["estimates"]
                fields = ("I_distance_ge_2", "mass_hard_bypass", "mass_k_eq_1", "mass_k_ge_2", "gain_soft_all",
                          "gain_soft_k_ge_2", "gain_hard_bypass", "mass_wide_distinct_k_ge_2", "mass_wide_any_k_ge_2")
                print(f"R{L // 2} " + " ".join(f"{name}={e[name]['value']:.7f}±{e[name]['group_se']:.7f}" for name in fields), flush=True)
    print(destination, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--size", type=int, nargs="+", default=(8, 16, 32), choices=(8, 16, 32))
    parser.add_argument("--endpoint-count", type=int, default=16)
    parser.add_argument("--timeout", type=int, default=600)
    args = parser.parse_args()
    if min(args.endpoint_count, args.workers, args.timeout) < 1:
        parser.error("worker, endpoint and timeout counts must be positive")
    main(args.workers, args.size, args.endpoint_count, args.timeout)
