# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Split the archived wide-law two-open-gate score by the original passive windows."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
from itertools import combinations_with_replacement
import json
from pathlib import Path
import subprocess
from time import monotonic

import numpy as np


SCRIPT = Path(__file__).resolve().parent
OUTPUT = SCRIPT.parent / "output"
DESTINATION = OUTPUT / "native-star-window-result.json"
OVERLAP = OUTPUT / "native-root-overlap-result.json"
INCIDENCE = OUTPUT / "native-root-overlap-incident-moment-result.json"
SOFT = OUTPUT / "native-bypass-repeat-soft-seam-result.json"
OVERLAP_L128 = OUTPUT / "native-root-overlap-L128-result.json"
DESTINATION_L128 = OUTPUT / "native-star-window-L128-result.json"
UNCOLORED_DESTINATION = OUTPUT / "native-star-open-uncolored-result.json"
BRIDGE_DESTINATION = OUTPUT / "native-star-open-bridge-result.json"
PAIRS = tuple(combinations_with_replacement(range(1, 5), 2))
DIAGONAL = [k for k, (i, j) in enumerate(PAIRS) if i == j]
DISTINCT = [k for k, (i, j) in enumerate(PAIRS) if i != j]
PARTITIONS = ("open", "open_far", "contact")
TAIL = ("bulk_contact_total", "bulk_contact_distinct", "host_opposite_U1")
COLUMNS = tuple(f"{name}_{i}{j}" for name in PARTITIONS for i, j in PAIRS) + TAIL
UNCOLORED_COLUMNS = tuple(f"{name}_{i}{j}" for name in ("uncolored", "uncolored_far") for i, j in PAIRS)
BRIDGE_COLUMNS = tuple(f"{name}_{i}{j}" for name in ("bridge", "bridge_far") for i, j in PAIRS)


def build(weak_seam, *, large=False, uncolored=False, bridge=False, red_distance=False):
    source = SCRIPT / ("native-star-window-L128.cpp" if large else "native-star-window.cpp")
    archive = (OUTPUT / weak_seam["cases"][0]["raw"][0]["cross_sources"]).parent
    includes = {p.name: p.read_bytes() for p in sorted(archive.glob("*.inc"))}
    if len(includes) != 5:
        raise ValueError("expected five archived weak-seam C++ includes")
    for name in ("native-bypass-wide-root-fk", "native-root-overlap"):
        body, marker, _ = (SCRIPT / f"{name}.cpp").read_bytes().partition(b"\nint main(")
        if not marker:
            raise ValueError(f"could not reuse the original {name} library")
        includes[f"{name}-lib.inc"] = body
    if large:
        includes["native-root-overlap-lib.inc"] = b"#pragma once\n" + includes["native-root-overlap-lib.inc"]
        observer, marker, _ = (SCRIPT / "native-star-window.cpp").read_bytes().partition(b"\nint main(")
        stream, separator, _ = (SCRIPT / "native-root-overlap-L128.cpp").read_bytes().partition(b"\nvoid run(")
        if not marker or not separator:
            raise ValueError("could not reuse the original streaming classes and window observer")
        includes["native-star-window-lib.inc"] = observer
        includes["native-root-overlap-L128-stream.inc"] = stream + b"\n} // namespace native_root_overlap_L128\n"
    headers = ("native-bypass-repeat-soft-seam.cpp", "native-bypass-repeat-calibration-clean.hpp",
               "native-bypass-repeat-calibration.hpp", "native-bypass-repeat.cpp", "native-star-window-mass.hpp")
    if bridge and large:
        raise ValueError("the bridge replay uses the smaller-box archived snapshots")
    flags = ["-DNATIVE_STAR_UNCOLORED"] if uncolored or bridge else []
    if bridge:
        flags.append("-DNATIVE_STAR_BRIDGE")
    if red_distance:
        if uncolored or bridge:
            raise ValueError("red distance uses its own window observer")
        flags.append("-DNATIVE_STAR_RED_DISTANCE")
        headers += ("native-star-red-distance.hpp",)
    digest = sha256(source.read_bytes() + b"".join(includes.values()) +
                    b"".join((SCRIPT / name).read_bytes() for name in headers) +
                    " ".join(flags).encode()).hexdigest()[:16]
    suffix = "-red-distance" if red_distance else "-bridge" if bridge else "-uncolored" if uncolored else ""
    folder = OUTPUT / "raw" / (source.stem + suffix) / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / source.stem
    if not binary.is_file():
        for name, data in includes.items():
            (folder / name).write_bytes(data)
        pending = binary.with_suffix(".pending")
        args = ("c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-Wno-unused-function", *flags,
                "-I", folder, "-I", SCRIPT, source, "-o", pending)
        subprocess.run(list(map(str, args)), check=True)
        pending.replace(binary)
    return binary, digest


def generate_extension(binary, reference, L, row):
    """Populate the separate score cache from the original chain and recolor clocks."""
    group = row["group"]
    if L == 128:
        burn, kept, repeats = (reference[k] for k in ("burn_per_chain", "kept_per_chain", "recolors_per_first_hit"))
        raw = binary.parent / f"R64-L128-g{group:02d}-b{burn}-n{kept}-c{repeats}.bin"
        audit = raw.with_suffix(".audit")
        if raw.is_file() and audit.is_file():
            return raw, audit
        pending = raw.with_suffix(".bin.pending")
        pending_audit = audit.with_suffix(".audit.pending")
        seeds = [row["seeds"][k] for k in ("SW0", "SW1", "SW2", "wide0", "wide1", "wide2", "recolor")]
        args = (binary, burn, kept, repeats, *seeds, pending, pending_audit)
        subprocess.run(list(map(str, args)), check=True, timeout=720)
        pending.replace(raw)
        pending_audit.replace(audit)
        return raw, audit
    burn, kept = reference["original_SW_burn"], reference["original_SW_kept"]
    raw = binary.parent / f"R{L//2}-group{group:02d}-kept{kept}-k{row['recolors']}.bin"
    if not raw.is_file():
        pending = raw.with_suffix(".bin.pending")
        args = (binary, L, L//2, burn, kept, *row["original_SW_and_wide_seeds"],
                row["recolor_seed"], row["recolors"], pending)
        subprocess.run(list(map(str, args)), check=True, timeout=240)
        pending.replace(raw)
    return raw, None


def replay(binary, overlap, incidence, L, row, incidence_row):
    start = monotonic()
    burn, kept = overlap["original_SW_burn"], overlap["original_SW_kept"]
    slots = kept * len(overlap["old_cyclic_alignments"])
    roles = np.array(overlap["raw_layout"]["ordered_roles"])
    third = 3 - roles.sum(axis=-1)
    original_columns = overlap["raw_layout"]["each_role"]
    base = len(original_columns)
    group = row["group"]
    raw = binary.parent / f"R{L//2}-group{group:02d}-kept{kept}-k{row['recolors']}.bin"
    if not raw.is_file():
        pending = raw.with_suffix(".bin.pending")
        args = (binary, L, L//2, burn, kept, *row["original_SW_and_wide_seeds"],
                row["recolor_seed"], row["recolors"], pending)
        subprocess.run(list(map(str, args)), check=True, timeout=240)
        pending.replace(raw)
    data = np.fromfile(raw, dtype="=f8").reshape(slots, -1)
    reports = data[:, 3:].reshape(slots, len(roles), base + 2 * len(COLUMNS))
    old = np.fromfile(OUTPUT / row["overlap_frames"], dtype="=f8").reshape(slots, -1)
    m = np.fromfile(OUTPUT / row["original_triple_frames"], dtype="=f8").reshape(slots, -1)[:, :3]
    first = reports[..., 0]
    scores = reports[..., base:base+len(COLUMNS)]
    partitions = scores[..., :3*len(PAIRS)].reshape(slots, len(roles), len(PARTITIONS), len(PAIRS))
    recolor_variances = reports[..., base+len(COLUMNS):]
    if (not np.array_equal(data[:, :3], old[:, :3]) or
            not np.array_equal(reports[..., :base].reshape(slots, -1), old[:, 3:])):
        raise ValueError("original source masses, first cuts or overlap scores changed under replay")
    if (not np.isfinite(data).all() or np.any(scores < -2e-14) or
            np.any(recolor_variances < 0) or np.any(reports[first == 0])):
        raise ValueError("invalid window scores or nonzero score outside the first cut")
    old_one = reports[..., original_columns.index("one_red_site")]
    partition_error = np.max(np.abs(partitions[..., 0, :].sum(axis=-1) - old_one))
    if not np.allclose(partitions[..., 0, :].sum(axis=-1), old_one, atol=2e-13, rtol=2e-13):
        raise ValueError("sum of the ten open window masses differs from the archived same-site score")
    if np.any(partitions[..., 1, :] > partitions[..., 0, :] + 2e-13):
        raise ValueError("distance cutoff increased the open score")

    incidence_columns = incidence["raw_layout"]["per_role"]
    old_incidence = np.fromfile(OUTPUT / incidence_row["moment_raw"], dtype="=f8").reshape(slots, -1)
    old_U1 = old_incidence[:, 3:].reshape(slots, len(roles), len(incidence_columns))[
        ..., incidence_columns.index("host_spin_disagreement_U1")]
    if not np.allclose(old_U1, scores[..., -1], atol=2e-13, rtol=2e-13):
        raise ValueError("unweighted host-opposite site contacts did not reproduce the archived U1")
    contact = partitions[..., 2, :]
    if (np.any(scores[..., -3] > contact.sum(axis=-1) + 2e-13) or
            np.any(scores[..., -2] > contact[..., DISTINCT].sum(axis=-1) + 2e-13)):
        raise ValueError("the bulk-gate bound exceeded the full-strength contact bound")

    pair = m[:, roles].prod(axis=-1)
    normalizer = (pair * m[:, third] * first).sum()
    if not np.isclose(normalizer, row["normalizer"], atol=0, rtol=2e-13):
        raise ValueError("original susceptibility-weighted first-cut normalizer changed")
    nums = (pair[..., None] * scores).sum(axis=(0, 1))
    variances = (pair[..., None]**2 * recolor_variances).sum(axis=(0, 1))
    return {"group": group, "normalizer": float(normalizer),
            "numerators": dict(zip(COLUMNS, map(float, nums), strict=True)),
            "conditional_recolor_numerator_variances": dict(zip(COLUMNS, map(float, variances), strict=True)),
            "archived_one_red_site_numerator": row["numerators"]["one_red_site"],
            "open_partition_max_absolute_error_per_role": float(partition_error),
            "original_U1_max_absolute_error_per_role": float(np.max(np.abs(old_U1 - scores[..., -1]))),
            "original_slots_and_roles_checked": int(first.size),
            "first_cut_slots_and_roles": int(np.count_nonzero(first)),
            "original_overlap_raw": row["overlap_frames"], "original_incidence_raw": incidence_row["moment_raw"],
            "original_source_triples": row["original_triple_frames"], "raw": str(raw.relative_to(OUTPUT)),
            "elapsed_seconds": monotonic()-start}


def summarize(rows, L):
    def point(groups):
        denominator = sum(g["normalizer"] for g in groups)
        values = {k: sum(g["numerators"][k] for g in groups) / denominator for k in COLUMNS}
        for name in PARTITIONS:
            vals = [values[f"{name}_{i}{j}"] for i, j in PAIRS]
            values[f"{name}_total"] = sum(vals)
            values[f"{name}_same"] = sum(vals[k] for k in DIAGONAL)
            values[f"{name}_distinct"] = sum(vals[k] for k in DISTINCT)
        values["archived_b_R"] = sum(g["archived_one_red_site_numerator"] for g in groups) / denominator
        values["closure_difference"] = values["open_total"] - values["archived_b_R"]
        for k in ("same", "distinct", *(f"{i}{j}" for i, j in PAIRS)):
            values[f"open_{k}_share_of_b_R"] = values[f"open_{k}"] / values["archived_b_R"]
        values["open_far_share_of_b_R"] = values["open_far_total"] / values["archived_b_R"]
        values["open_far_distinct_share_of_open_distinct"] = values["open_far_distinct"] / values["open_distinct"]
        values["contact_distinct_share_of_contact_total"] = values["contact_distinct"] / values["contact_total"]
        values["contact_distinct_share_of_open_distinct"] = values["contact_distinct"] / values["open_distinct"]
        return values

    center = point(rows)
    leave = [point([r for r in rows if r["group"] != g["group"]]) for g in rows]
    se = np.sqrt((len(rows)-1) * np.var([list(x.values()) for x in leave], axis=0))
    estimates = {k: {"value": float(v), "group_se": float(s)}
                 for (k, v), s in zip(center.items(), se, strict=True)}
    denominator = sum(g["normalizer"] for g in rows)
    for k in COLUMNS:
        variance = sum(g["conditional_recolor_numerator_variances"][k] for g in rows)
        estimates[k]["conditional_recolor_se"] = float(np.sqrt(variance) / denominator)
    return {"R": L//2, "L": L, "estimates": estimates, "groups": rows, "leave_one_group_out": leave}


def main(workers):
    overlap = json.loads(OVERLAP.read_text())
    incidence = json.loads(INCIDENCE.read_text())
    weak_seam = json.loads(SOFT.read_text())
    binary, digest = build(weak_seam)
    incident_rows = {(c["L"], r["group"]): r for c in incidence["cases"] for r in c["raw"]}
    groups, cases = {}, {}
    start = monotonic()

    def write_report():
        report = {
            "format": "native-star-window/1", "source_digest": digest, "elapsed_seconds": monotonic()-start,
            "overlap_reference": OVERLAP.name, "incidence_reference": INCIDENCE.name,
            "law": "Exact seeded replay of the original wide Y,Y red and first blue, cut B, and independent third blue FK. All parameters, chain frames and recolors match the archived overlap run.",
            "normalization": "Multiply each score by the red and first blue source masses and divide their sum by the unchanged sum of those masses times B times the normalizing third FK susceptibility. Each share of b_R uses the archived full wide one-site numerator.",
            "open": "Count opposite-overlap exterior cluster pairs with two actually open original gates to any common site of S, once per pair. A diagonal window category has weight 4 m_Ai m_Ci; an off-diagonal category has weight 4 (m_Ai m_Cj + m_Aj m_Ci). The graph-distance cutoff keeps only passive sites at distance at least two from S and retains the same cluster pairs and gates.",
            "contact": "Sum 2 times the same window weights times lambda_v over all physical shared red sites when the host spins of the opposite-overlap pair differ. Lambda_v uses actual summed leg strengths including weak seams. Bulk contact uses 2 lambda_* times the window weights and counts a site only if each leg has a bulk bond.",
            "window_center_signs_xyz": ["---", "-++", "+-+", "++-"],
            "uncertainty": "Four-group delete-one jackknife preserves shared time, role and recolor dependence. Conditional recolor uncertainties for individual categories keep the original FK frames fixed.",
            "raw_layout": {"head": overlap["raw_layout"]["head"], "roles": overlap["raw_layout"]["ordered_roles"],
                           "per_role": [*overlap["raw_layout"]["each_role"], *COLUMNS,
                                        *(f"{k}_mean_variance" for k in COLUMNS)]},
            "cases": [cases[L] for L in sorted(cases)],
        }
        pending = DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
        pending.replace(DESTINATION)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {pool.submit(replay, binary, overlap, incidence, c["L"], r, incident_rows[c["L"], r["group"]]): c["L"]
                for c in overlap["cases"] for r in c["raw"]}
        for job in as_completed(jobs):
            L = jobs[job]
            row = job.result()
            groups.setdefault(L, []).append(row)
            print(f"R{L//2} group {row['group']:02d}: {row['elapsed_seconds']:.2f}s, archived overlap and U1 verified", flush=True)
            if len(groups[L]) == overlap["independent_groups_per_size"]:
                cases[L] = summarize(sorted(groups[L], key=lambda r: r["group"]), L)
                write_report()
                e = cases[L]["estimates"]
                keys = ("archived_b_R", "open_distinct", "open_distinct_share_of_b_R", "contact_distinct",
                        "bulk_contact_distinct", "open_far_distinct")
                print(f"R{L//2} " + " ".join(f"{k}={e[k]['value']:.6f}±{e[k]['group_se']:.6f}" for k in keys), flush=True)


def replay_l128(binary, overlap, row):
    start = monotonic()
    burn, kept, repeats = (overlap[k] for k in ("burn_per_chain", "kept_per_chain", "recolors_per_first_hit"))
    group = row["group"]
    raw = binary.parent / f"R64-L128-g{group:02d}-b{burn}-n{kept}-c{repeats}.bin"
    audit = raw.with_suffix(".audit")
    original = OUTPUT / row["raw_scores"]
    original_audit = OUTPUT / row["raw_thermal_audit"]
    if not (raw.is_file() and audit.is_file()):
        pending = raw.with_suffix(".bin.pending")
        pending_audit = audit.with_suffix(".audit.pending")
        seeds = [row["seeds"][k] for k in ("SW0", "SW1", "SW2", "wide0", "wide1", "wide2", "recolor")]
        args = (binary, burn, kept, repeats, *seeds, pending, pending_audit)
        subprocess.run(list(map(str, args)), check=True, timeout=720)
        pending.replace(raw)
        pending_audit.replace(audit)

    layout = overlap["raw_layout"]
    base, head = len(layout["per_role"]), len(layout["heads"])
    roles = np.array(layout["roles"])
    third = 3 - roles.sum(axis=-1)
    n_lags = len(overlap["stream_offsets"])
    data = np.fromfile(raw, dtype="=f8").reshape(kept, n_lags, -1)
    old = np.fromfile(original, dtype="=f8").reshape(kept, n_lags, -1)
    reports = data[..., head:].reshape(kept, n_lags, len(roles), base + 2 * len(COLUMNS))
    if (audit.read_bytes() != original_audit.read_bytes() or
            not np.array_equal(data[..., :head], old[..., :head]) or
            not np.array_equal(reports[..., :base].reshape(kept, n_lags, -1), old[..., head:])):
        raise ValueError("the L128 stream's archived scores or its thermal audit changed")
    first = reports[..., 0]
    old_one = reports[..., layout["per_role"].index("one_red_site")]
    scores = reports[..., base:base+len(COLUMNS)]
    recolor_variances = reports[..., base+len(COLUMNS):]
    partitions = scores[..., :3*len(PAIRS)].reshape(kept, n_lags, len(roles), len(PARTITIONS), len(PAIRS))
    open_score, far, contact = np.moveaxis(partitions, -2, 0)
    part_error = np.max(np.abs(open_score.sum(axis=-1) - old_one))
    if (not np.isfinite(data).all() or np.any(scores < -2e-14) or np.any(recolor_variances < 0) or
            np.any(reports[first == 0]) or not np.allclose(open_score.sum(axis=-1), old_one, atol=2e-13, rtol=2e-13) or
            np.any(far > open_score + 2e-13) or np.any(scores[..., -3] > contact.sum(axis=-1) + 2e-13) or
            np.any(scores[..., -2] > contact[..., DISTINCT].sum(axis=-1) + 2e-13)):
        raise ValueError("invalid L128 window partition")
    masses = data[..., 2:head]
    pair = masses[..., roles].prod(axis=-1)
    denom = pair * masses[..., third] * first
    weighted = pair[..., None] * scores
    old_weighted = pair * old_one
    normalizer = denom.sum()
    if (not np.isclose(normalizer, row["totals"]["first_mass"], atol=0, rtol=2e-13) or
            not np.isclose(old_weighted.sum(), row["totals"]["one_red_site"], atol=0, rtol=2e-13)):
        raise ValueError("L128 first-cut normalizer or original one-site numerator changed")
    nums = weighted.sum(axis=(0, 1, 2))
    variances = (pair[..., None]**2 * recolor_variances).sum(axis=(0, 1, 2))
    distinct = pair * open_score[..., DISTINCT].sum(axis=-1)
    far_distinct = pair * far[..., DISTINCT].sum(axis=-1)
    contact_distinct = pair * contact[..., DISTINCT].sum(axis=-1)
    weights = {"archived_b_R": old_weighted, "open_distinct": distinct,
               "open_far_distinct": far_distinct, "contact_distinct": contact_distinct}
    support = {}
    for key, w in weights.items():
        clock = w.sum(axis=(1, 2))
        support[key] = {"positive_chronological_slots": int(np.count_nonzero(clock)),
                        "weight": float(clock.sum()), "squared_slot_weights": float(clock @ clock),
                        "largest_slot_weight": float(clock.max())}
    def half(span):
        return {"normalizer": float(denom[span].sum()), **{k: float(v[span].sum()) for k, v in weights.items()}}

    return {"group": group, "normalizer": float(normalizer),
            "numerators": dict(zip(COLUMNS, map(float, nums), strict=True)),
            "conditional_recolor_numerator_variances": dict(zip(COLUMNS, map(float, variances), strict=True)),
            "archived_one_red_site_numerator": row["totals"]["one_red_site"],
            "first_half": half(slice(kept//2)), "second_half": half(slice(kept//2, None)), "support": support,
            "open_partition_max_absolute_error_per_role": float(part_error),
            "original_slots_and_roles_checked": int(first.size), "first_cut_slots_and_roles": int(np.count_nonzero(first)),
            "original_overlap_raw": row["raw_scores"], "original_thermal_audit": row["raw_thermal_audit"],
            "raw": str(raw.relative_to(OUTPUT)), "thermal_audit": str(audit.relative_to(OUTPUT)),
            "elapsed_seconds": monotonic()-start}


def main_l128(workers):
    overlap = json.loads(OVERLAP_L128.read_text())
    weak_seam = json.loads(SOFT.read_text())
    if overlap["status"] != "complete" or len(overlap["raw"]) != 4:
        raise ValueError("expected the original four completed L128 groups")
    binary, digest = build(weak_seam, large=True)
    start = monotonic()
    rows = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = [pool.submit(replay_l128, binary, overlap, row) for row in overlap["raw"]]
        for job in as_completed(jobs):
            row = job.result()
            rows.append(row)
            print(f"R64 group {row['group']:02d}: {row['elapsed_seconds']:.2f}s, archived scores and thermal audit verified", flush=True)
    rows.sort(key=lambda r: r["group"])
    summary = summarize(rows, overlap["L"])
    support = {}
    for key in rows[0]["support"]:
        s = [r["support"][key] for r in rows]
        weight = sum(x["weight"] for x in s)
        support[key] = {"positive_chronological_slots": sum(x["positive_chronological_slots"] for x in s),
                        "nominal_chronological_weight_ESS": weight**2 / sum(x["squared_slot_weights"] for x in s),
                        "largest_slot_weight_share": max(x["largest_slot_weight"] for x in s) / weight}

    def retained_halves(groups):
        def read(label):
            halves = [r[label] for r in groups]
            scores = {k: sum(x[k] for x in halves) / sum(x["normalizer"] for x in halves) for k in support}
            scores["open_distinct_share_of_b_R"] = scores["open_distinct"] / scores["archived_b_R"]
            return scores
        first, second = read("first_half"), read("second_half")
        return {k: second[k] - first[k] for k in first}

    effects = retained_halves(rows)
    omit = [retained_halves([r for r in rows if r["group"] != g["group"]]) for g in rows]
    effect_se = np.sqrt((len(rows)-1) * np.var([list(x.values()) for x in omit], axis=0))
    summary["second_half_minus_first"] = {k: {"value": v, "group_se": float(se)}
                                          for (k, v), se in zip(effects.items(), effect_se, strict=True)}
    report = {"format": "native-star-window-L128/1", "source_digest": digest, "elapsed_seconds": monotonic()-start,
              "workers": workers, "original_L128_report": OVERLAP_L128.name, "smaller_replay_report": DESTINATION.name,
              "burn_per_chain": overlap["burn_per_chain"], "kept_per_chain": overlap["kept_per_chain"],
              "recolors_per_first_hit": overlap["recolors_per_first_hit"], "stream_offsets": overlap["stream_offsets"],
              "thermal_limit": overlap["thermal_limit"], "nominal_support": support,
              "normalization": "Reuse the exact original L128 first-cut susceptibility-weighted denominator and all original SW, wide source and recolor seeds. Each emitted score uses the same two source mass weights and window definitions as the smaller replay.",
              "uncertainty": "Four-group delete-one jackknife. Nominal weight ESS combines both lags and all roles at the same chronological slot, without correcting for time dependence or shared frames.",
              "raw_layout": {**overlap["raw_layout"], "per_role": [*overlap["raw_layout"]["per_role"], *COLUMNS,
                                                                   *(f"{k}_mean_variance" for k in COLUMNS)]}, **summary}
    pending = DESTINATION_L128.with_suffix(".pending")
    pending.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    pending.replace(DESTINATION_L128)
    e = summary["estimates"]
    keys = ("archived_b_R", "open_distinct", "open_distinct_share_of_b_R", "contact_distinct",
            "bulk_contact_distinct", "open_far_distinct")
    print("R64 " + " ".join(f"{k}={e[k]['value']:.6f}±{e[k]['group_se']:.6f}" for k in keys), flush=True)


OPEN_REGIONS = {
    "full": ("open", "uncolored", list(range(len(PAIRS)))),
    "different_windows": ("open", "uncolored", DISTINCT),
    "distance_ge_2": ("open_far", "uncolored_far", list(range(len(PAIRS)))),
    "different_windows_distance_ge_2": ("open_far", "uncolored_far", DISTINCT),
}


def read_appended_scores(raw, legacy, head, base, role_count, prior_count, appended_count):
    n_all = prior_count+appended_count
    data = np.fromfile(raw, dtype="=f8").reshape(-1, head+role_count*(base+2*n_all))
    old = np.fromfile(legacy, dtype="=f8").reshape(len(data), -1)
    trials = data[:, head:].reshape(len(data), role_count, base+2*n_all)
    old_trials = old[:, head:].reshape(len(data), role_count, base+2*prior_count)
    if (not np.array_equal(data[:, :head], old[:, :head]) or
            not np.array_equal(trials[..., :base+prior_count], old_trials[..., :base+prior_count]) or
            not np.array_equal(trials[..., base+n_all:base+n_all+prior_count], old_trials[..., base+prior_count:])):
        raise ValueError("the replay changed a previously recorded score or recolor variance")
    return data, trials


def audit_uncolored(binary, reference, L, source_group, old_group):
    raw, audit = generate_extension(binary, reference, L, source_group)
    layout = reference["raw_layout"]
    large = L == 128
    head = len(layout["heads" if large else "head"])
    base = len(layout["per_role" if large else "each_role"])
    roles = np.array(layout["roles" if large else "ordered_roles"])
    third = 3 - roles.sum(axis=-1)
    legacy = OUTPUT / old_group["raw"]
    n_old, n_extra = len(COLUMNS), len(UNCOLORED_COLUMNS)
    n_all = n_old+n_extra
    data, trials = read_appended_scores(raw, legacy, head, base, len(roles), n_old, n_extra)
    if large:
        if audit.read_bytes() != (OUTPUT / source_group["raw_thermal_audit"]).read_bytes():
            raise ValueError("the uncolored L128 replay changed the archived thermal audit")
        masses = data[:, 2:head]
    else:
        masses = np.fromfile(OUTPUT / source_group["original_triple_frames"], dtype="=f8").reshape(len(data), -1)[:, :3]
    first = trials[..., 0]
    colored = trials[..., base:base+2*len(PAIRS)]
    uncolored = trials[..., base+n_old:base+n_all]
    extra_var = trials[..., base+n_all+n_old:]
    if (not np.isfinite(data).all() or np.any(uncolored < 0) or np.any(extra_var < 0) or
            np.any(trials[first == 0]) or np.any(colored > uncolored+2e-13) or
            np.any(uncolored[..., len(PAIRS):] > uncolored[..., :len(PAIRS)]+2e-13)):
        raise ValueError("uncolored witness mass violates the pointwise upper bound or distance restriction")
    pair = masses[:, roles].prod(axis=-1)
    denominator = (pair * masses[:, third] * first).sum()
    if not np.isclose(denominator, old_group["normalizer"], atol=0, rtol=2e-13):
        raise ValueError("the original first-cut normalizer changed")
    scores = np.concatenate((colored, uncolored), axis=-1)
    names = (*COLUMNS[:2*len(PAIRS)], *UNCOLORED_COLUMNS)
    nums = dict(zip(names, map(float, (pair[..., None]*scores).sum(axis=(0, 1))), strict=True))
    variances = dict(zip(UNCOLORED_COLUMNS, map(float, (pair[..., None]**2*extra_var).sum(axis=(0, 1))), strict=True))
    group = {"group": source_group["group"], "normalizer": float(denominator), "numerators": nums,
             "conditional_recolor_numerator_variances": variances,
             "prior_window_raw": old_group["raw"], "uncolored_raw": str(raw.relative_to(OUTPUT)),
             "original_slots_and_roles_checked": int(first.size), "first_cut_slots_and_roles": int(np.count_nonzero(first))}
    if large:
        group.update({"seeds": source_group["seeds"], "original_overlap_raw": source_group["raw_scores"],
                      "original_thermal_audit": source_group["raw_thermal_audit"], "uncolored_thermal_audit": str(audit.relative_to(OUTPUT))})
    else:
        for name in ("original_SW_and_wide_seeds", "recolor_seed", "recolors", "original_triple_frames", "overlap_frames"):
            group[name] = source_group[name]
    return group


def summarize_uncolored(rows, L, prior):
    def point(groups):
        denominator = sum(g["normalizer"] for g in groups)
        def score(name, indices):
            keys = [f"{name}_{PAIRS[k][0]}{PAIRS[k][1]}" for k in indices]
            return sum(g["numerators"][k] for g in groups for k in keys) / denominator
        result = {}
        for region, (colored, uncolored, indices) in OPEN_REGIONS.items():
            b, U = score(colored, indices), score(uncolored, indices)
            result[region] = {"b": b, "U": U, "U_half": U/2, "b_over_U": b/U,
                              "b_minus_U_half": b-U/2, "U_minus_b": U-b}
        return result

    center = point(rows)
    leave = [point([r for r in rows if r["group"] != row["group"]]) for row in rows]
    estimates = {}
    for region, center_items in center.items():
        estimates[region] = {key: {"value": value, "group_se": float(np.sqrt((len(rows)-1)*np.var([p[region][key] for p in leave])))}
                             for key, value in center_items.items()}
    audits = {"full": "archived_b_R", "different_windows": "open_distinct", "distance_ge_2": "open_far_total",
              "different_windows_distance_ge_2": "open_far_distinct"}
    for region, name in audits.items():
        for key in ("value", "group_se"):
            if not np.isclose(estimates[region]["b"][key], prior["estimates"][name][key], rtol=2e-13, atol=2e-15):
                raise ValueError(f"the prior {name} {key} was not reproduced by the paired replay")
    return {"R": L//2, "L": L, "estimates": estimates, "groups": rows, "leave_one_group_out": leave}


def main_uncolored(workers):
    small, large, weak = (json.loads(path.read_text()) for path in (OVERLAP, OVERLAP_L128, SOFT))
    prior_small, prior_large = (json.loads(path.read_text()) for path in (DESTINATION, DESTINATION_L128))
    priors = {c["L"]: c for c in (*prior_small["cases"], prior_large)}
    old_groups = {(L, r["group"]): r for L, case in priors.items() for r in case["groups"]}
    binaries = {big: build(weak, large=big, uncolored=True) for big in (False, True)}
    start = monotonic()
    pending_groups, cases = {}, {}
    plan = [(large, 128, row) for row in large["raw"]]
    plan.extend((small, case["L"], row) for case in small["cases"] for row in case["raw"])
    if any(sum(item[1] == L for item in plan) != 4 for L in priors):
        raise ValueError("the archives must have four independent groups at each size")

    def write_report():
        report = {
            "format": "native-star-open-uncolored/1", "last_invocation_elapsed_seconds": monotonic()-start,
            "prior_window_split": {"R8_R16_R32": DESTINATION.name, "R64": DESTINATION_L128.name},
            "original_overlap": {"R8_R16_R32": OVERLAP.name, "R64": OVERLAP_L128.name},
            "replay_build_digests": {"R8_R16_R32": binaries[False][1], "R64": binaries[True][1]},
            "normalization": "Same original wide Y,Y first-cut law, source weights and susceptibility denominator as the archived colored score b. Reuse original FK frames and recolors with deterministic seeded replay.",
            "U": "Count unordered pairs of distinct exterior clusters with actual open bonds to any common original red site, once per cluster pair across all red sites. Use the exterior partition before joining any incident bond. Each pair contributes four times its passive window masses, irrespective of its overlap labels. The colored score b uses this same pair set filtered by opposite overlap labels.",
            "regions": "The different-window split collects the six off-diagonal original window pairs. The distance cutoff keeps endpoints each at graph distance at least two from the red root S without changing open witnesses or components.",
            "uncertainty": "Four independent original groups per size. Delete one original group at a time and recompute every ratio and difference jointly from the paired scores. The lower bound U/2 is a claim about expectations, not individual reports.",
            "R64_archive_diagnostics": {"burn_per_chain": large["burn_per_chain"], "kept_per_chain": large["kept_per_chain"],
                                        "recolors_per_first_hit": large["recolors_per_first_hit"], "thermal_limit": large["thermal_limit"],
                                        "prior_nominal_support": prior_large["nominal_support"]},
            "raw_layout": "Use the corresponding prior window split header, roles and original overlap fields. Per role append the prior window score means, the uncolored score means, the prior mean variances, then the uncolored mean variances.",
            "uncolored_columns": UNCOLORED_COLUMNS, "cases": [cases[L] for L in sorted(cases)],
        }
        pending = UNCOLORED_DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
        pending.replace(UNCOLORED_DESTINATION)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {pool.submit(audit_uncolored, binaries[L==128][0], ref, L, row, old_groups[L, row["group"]]): L
                for ref, L, row in plan}
        for job in as_completed(jobs):
            L = jobs[job]
            row = job.result()
            pending_groups.setdefault(L, []).append(row)
            print(f"R{L//2} group {row['group']:02d}: prior window scores and recolor variances verified", flush=True)
            if len(pending_groups[L]) == 4:
                cases[L] = summarize_uncolored(sorted(pending_groups[L], key=lambda r: r["group"]), L, priors[L])
                write_report()
                for name, vals in cases[L]["estimates"].items():
                    keys = ("b", "U", "U_half", "b_over_U", "b_minus_U_half")
                    print(f"R{L//2} {name} " + " ".join(f"{k}={vals[k]['value']:.6f}±{vals[k]['group_se']:.6f}" for k in keys), flush=True)


def audit_bridge(binary, reference, L, source, prior):
    raw, _ = generate_extension(binary, reference, L, source)
    layout = reference["raw_layout"]
    head, base = len(layout["head"]), len(layout["each_role"])
    roles = np.array(layout["ordered_roles"])
    third = 3 - roles.sum(axis=-1)
    legacy = OUTPUT / prior["uncolored_raw"]
    old_count, new_count = len(COLUMNS)+len(UNCOLORED_COLUMNS), len(BRIDGE_COLUMNS)
    data, trials = read_appended_scores(raw, legacy, head, base, len(roles), old_count, new_count)
    first = trials[..., 0]
    w = trials[..., base+old_count:base+old_count+new_count]
    w_var = trials[..., base+2*old_count+new_count:]
    if (not np.isfinite(data).all() or np.any(w < 0) or np.any(w_var < 0) or np.any(trials[first == 0]) or
            np.any(w[..., len(PAIRS):] > w[..., :len(PAIRS)]+2e-13)):
        raise ValueError("invalid mass across witnessed exterior bridges")
    masses = np.fromfile(OUTPUT / source["original_triple_frames"], dtype="=f8").reshape(len(data), -1)[:, :3]
    pair = masses[:, roles].prod(axis=-1)
    denominator = (pair * masses[:, third] * first).sum()
    if not np.isclose(denominator, prior["normalizer"], atol=0, rtol=2e-13):
        raise ValueError("the original first-cut normalizer changed")
    support = {}
    for region, (colored, _, indices) in OPEN_REGIONS.items():
        offset = len(PAIRS) if colored == "open_far" else 0
        support[region] = int(np.count_nonzero(w[..., [offset+i for i in indices]].sum(axis=-1)))
    nums = (pair[..., None]*w).sum(axis=(0, 1))
    variances = (pair[..., None]**2*w_var).sum(axis=(0, 1))
    return {"group": source["group"], "normalizer": float(denominator),
            "numerators": {**prior["numerators"], **dict(zip(BRIDGE_COLUMNS, map(float, nums), strict=True))},
            "bridge_conditional_recolor_numerator_variances": dict(zip(BRIDGE_COLUMNS, map(float, variances), strict=True)),
            "bridge_positive_role_slots": support, "original_slots_and_roles_checked": int(first.size),
            "first_cut_slots_and_roles": int(np.count_nonzero(first)), "recolors_per_cut": source["recolors"],
            "original_triple_frames": source["original_triple_frames"], "prior_uncolored_raw": prior["uncolored_raw"],
            "bridge_raw": str(raw.relative_to(OUTPUT))}


def summarize_bridge(rows, L, coefficient):
    def point(groups):
        denominator = sum(g["normalizer"] for g in groups)
        def score(name, indices):
            keys = [f"{name}_{PAIRS[k][0]}{PAIRS[k][1]}" for k in indices]
            return sum(g["numerators"][k] for g in groups for k in keys) / denominator
        result = {}
        for region, (colored, uncolored, indices) in OPEN_REGIONS.items():
            w_name = "bridge_far" if colored == "open_far" else "bridge"
            b, U, W = (score(name, indices) for name in (colored, uncolored, w_name))
            bound = U/2 + coefficient*W
            result[region] = {"b": b, "U_half": U/2, "W": W, "bridge_addition": coefficient*W,
                              "lower_bound": bound, "b_minus_lower_bound": b-bound}
        return result

    center = point(rows)
    leave = [point([r for r in rows if r["group"] != row["group"]]) for row in rows]
    estimates = {region: {key: {"value": value,
                               "group_se": float(np.sqrt((len(rows)-1)*np.var([p[region][key] for p in leave])))}
                          for key, value in center_items.items()}
                 for region, center_items in center.items()}
    return {"R": L//2, "L": L, "estimates": estimates, "groups": rows, "leave_one_group_out": leave,
            "recolors_total": sum(r["recolors_per_cut"] * r["first_cut_slots_and_roles"] for r in rows)}


def main_bridge(workers):
    reference, weak, prior = (json.loads(path.read_text()) for path in (OVERLAP, SOFT, UNCOLORED_DESTINATION))
    prior_groups = {(c["L"], r["group"]): r for c in prior["cases"] for r in c["groups"]}
    binary, digest = build(weak, bridge=True)
    coefficient = float((1-np.tanh(reference["bulk_beta"]))/4)
    start = monotonic()
    groups, cases = {}, {}

    def write_report():
        report = {"format": "native-star-open-bridge/1", "bridge_build_digest": digest,
                  "last_invocation_elapsed_seconds": monotonic()-start,
                  "prior_uncolored_replay": UNCOLORED_DESTINATION.name, "original_overlap": OVERLAP.name,
                  "bulk_beta": reference["bulk_beta"], "bound_coefficient": coefficient,
                  "law": "Replay all the archived wide first-cut role slots and recolors, weighted by the original two source masses and normalized by the unchanged susceptibility-weighted first cut.",
                  "W": "Deduplicate the physical exterior bonds of the two FK snapshots and keep the open union where overlap labels agree. An exterior bridge is witnessed if the two resulting sides contain actual open gates to the same original red site. Count a passive pair from the same original exterior component once if it is separated after removing all witnessed bridges. Use four times its two passive endpoint weights, summing both off-diagonal window assignments. The distance cutoff applies to both endpoints before assigning their mass to fragments and leaves the bridge set unchanged.",
                  "replay_audit": "All prior colored, uncolored, and other window scores and recolor variances agree bit-for-bit on every role. The new measurements use the same paired groups and full normalization.",
                  "uncertainty": "Four-group delete-one errors recompute W, U/2, b, and the gap jointly on each deletion.",
                  "raw_layout": "Prior uncolored means, then bridge means, then prior mean variances, then bridge mean variances, with the same original overlap fields, role order and headers as the uncolored replay.",
                  "bridge_columns": BRIDGE_COLUMNS, "cases": [cases[L] for L in sorted(cases)]}
        pending = BRIDGE_DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
        pending.replace(BRIDGE_DESTINATION)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {pool.submit(audit_bridge, binary, reference, c["L"], row, prior_groups[c["L"], row["group"]]): c["L"]
                for c in reference["cases"] for row in c["raw"]}
        for job in as_completed(jobs):
            L = jobs[job]
            row = job.result()
            groups.setdefault(L, []).append(row)
            if len(groups[L]) == 4:
                cases[L] = summarize_bridge(sorted(groups[L], key=lambda r: r["group"]), L, coefficient)
                write_report()
                for region, vals in cases[L]["estimates"].items():
                    keys = ("W", "U_half", "bridge_addition", "lower_bound", "b_minus_lower_bound")
                    print(f"R{L//2} {region} " + " ".join(f"{k}={vals[k]['value']:.6f}±{vals[k]['group_se']:.6f}" for k in keys), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--L128", action="store_true", help="replay the separate four-group L128 archive")
    mode.add_argument("--uncolored", action="store_true", help="compare colored and uncolored open gates across all four sizes")
    mode.add_argument("--bridge", action="store_true", help="measure witnessed exterior bridges at R8, R16 and R32")
    parser.add_argument("--workers", type=int, choices=(1, 2, 3, 4, 5, 6),
                        help="parallel replay workers (default 2 for the small window split, 4 otherwise)")
    options = parser.parse_args()
    if options.bridge:
        main_bridge(options.workers or 4)
    elif options.uncolored:
        main_uncolored(options.workers or 4)
    elif options.L128:
        main_l128(options.workers or 4)
    else:
        main(options.workers or 2)
