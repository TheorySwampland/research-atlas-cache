# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Read the actual hard-root exterior magnetic loss by minimum red-site path length."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from importlib import import_module
import json
from time import monotonic

import numpy as np


archive = import_module("native-star-window-run")
OUTPUT = archive.OUTPUT
DESTINATION = OUTPUT / "native-star-red-distance-result.json"
BANDS = ("k_le_1", "k_le_2", "k_le_3", "full")
MASKS = ("exterior", "distance_ge_2")
PAIRS = archive.PAIRS
REGIONS = {"all_windows": (0, list(range(len(PAIRS)))),
           "different_windows": (0, archive.DISTINCT),
           "all_windows_distance_ge_2": (1, list(range(len(PAIRS)))),
           "different_windows_distance_ge_2": (1, archive.DISTINCT)}
EXTRA = len(BANDS)*len(MASKS)*len(PAIRS)


def audit_group(binary, reference, L, source, prior):
    start = monotonic()
    raw, audit = archive.generate_extension(binary, reference, L, source)
    layout = reference["raw_layout"]
    large = L == 128
    head = len(layout["heads" if large else "head"])
    base_fields = layout["per_role" if large else "each_role"]
    base = len(base_fields)
    roles = np.array(layout["roles" if large else "ordered_roles"])
    third = 3 - roles.sum(axis=-1)
    data = np.fromfile(raw, dtype="=f8").reshape(-1, head+len(roles)*(base+2*EXTRA))
    trials = data[:, head:].reshape(len(data), len(roles), base+2*EXTRA)
    old = np.fromfile(OUTPUT / prior["raw"], dtype="=f8").reshape(len(data), -1)
    old_trials = old[:, head:].reshape(len(data), len(roles), base+2*len(archive.COLUMNS))
    if (not np.array_equal(data[:, :head], old[:, :head]) or
            not np.array_equal(trials[..., :base], old_trials[..., :base])):
        raise ValueError("the archived FK overlap readout changed")
    if large:
        if audit.read_bytes() != (OUTPUT / source["raw_thermal_audit"]).read_bytes():
            raise ValueError("the archived R64 thermal audit changed")
        masses = data[:, 2:head]
    else:
        masses = np.fromfile(OUTPUT / source["original_triple_frames"], dtype="=f8").reshape(len(data), -1)[:, :3]

    first = trials[..., 0]
    scores = trials[..., base:base+EXTRA].reshape(len(data), len(roles), len(BANDS), len(MASKS), len(PAIRS))
    baseline = old_trials[..., base:base+2*len(PAIRS)].reshape(len(data), len(roles), len(MASKS), len(PAIRS))
    full = trials[..., base_fields.index("exterior")]
    full_error = scores[..., -1, 0, :].sum(axis=-1)-full
    one_site_error = scores[..., 0, :, :]-baseline
    if (not np.isfinite(data).all() or np.any(trials[..., base:] < 0) or np.any(trials[first == 0]) or
            np.any(np.diff(scores, axis=-3) < -2e-13) or
            np.any(scores[..., 1, :] > scores[..., 0, :]+2e-13) or
            not np.allclose(scores[..., 0, :, :], baseline, rtol=2e-13, atol=2e-13) or
            not np.allclose(scores[..., -1, 0, :].sum(axis=-1), full, rtol=2e-13, atol=2e-13)):
        raise ValueError("invalid path scores or mismatch with the archived exterior and one-site identities")

    weight = masses[:, roles].prod(axis=-1)
    denominator = (weight*masses[:, third]*first).sum()
    if not np.isclose(denominator, prior["normalizer"], atol=0, rtol=2e-13):
        raise ValueError("the original first-cut normalizer changed")
    weighted = weight[..., None, None, None]*scores
    numerators = {region: weighted[..., mask, indices].sum(axis=(0, 1, 3)).tolist()
                  for region, (mask, indices) in REGIONS.items()}

    support = {}
    if large:
        for region, (mask, indices) in REGIONS.items():
            score = weighted[..., mask, indices].sum(axis=(1, 3))
            clock = score.reshape(reference["kept_per_chain"], len(reference["stream_offsets"]), len(BANDS)).sum(axis=1)
            support[region] = {"weight": clock.sum(axis=0).tolist(), "squared_slot_weights": (clock**2).sum(axis=0).tolist(),
                               "largest_slot_weight": clock.max(axis=0).tolist()}
    return {"group": source["group"], "normalizer": float(denominator), "numerators": numerators,
            "window_pair_numerators": weighted.sum(axis=(0, 1)).tolist(), "nonzero_first_cuts": int(np.count_nonzero(first)),
            "max_one_site_archive_error": float(np.max(np.abs(one_site_error))),
            "max_full_exterior_archive_error": float(np.max(np.abs(full_error))),
            "raw": str(raw.relative_to(OUTPUT)), "prior_raw": prior["raw"], "support": support,
            "elapsed_seconds": monotonic()-start}


def summarize(rows, L):
    def point(groups):
        denominator = sum(g["normalizer"] for g in groups)
        result = {}
        for region in REGIONS:
            values = np.sum([g["numerators"][region] for g in groups], axis=0)/denominator
            result[region] = dict(zip(BANDS, values, strict=True))
            result[region].update(zip(("k_eq_2", "k_eq_3", "k_ge_4"), np.diff(values), strict=True))
            result[region].update({f"{band}_share": score/values[-1] for band, score in zip(BANDS[:3], values[:3], strict=True)})
        return result

    center = point(rows)
    leave = [point([r for r in rows if r["group"] != omitted["group"]]) for omitted in rows]
    estimates = {region: {name: {"value": float(value),
                                "group_se": float(np.sqrt((len(rows)-1)*np.var([x[region][name] for x in leave])))}
                          for name, value in measures.items()} for region, measures in center.items()}
    support = {}
    if L == 128:
        for region in REGIONS:
            weight = np.sum([r["support"][region]["weight"] for r in rows], axis=0)
            squares = np.sum([r["support"][region]["squared_slot_weights"] for r in rows], axis=0)
            largest = np.max([r["support"][region]["largest_slot_weight"] for r in rows], axis=0)
            support[region] = {"nominal_chronological_weight_ess": (weight**2/squares).tolist(),
                               "largest_slot_weight_share": (largest/weight).tolist()}
    return {"R": L//2, "L": L, "estimates": estimates, "groups": rows, "leave_one_group_out": leave,
            "support": support}


def main(workers):
    small, large, weak = (json.loads(path.read_text()) for path in (archive.OVERLAP, archive.OVERLAP_L128, archive.SOFT))
    prior_small, prior_large = (json.loads(path.read_text()) for path in (archive.DESTINATION, archive.DESTINATION_L128))
    priors = {c["L"]: c for c in (*prior_small["cases"], prior_large)}
    prior_groups = {(L, r["group"]): r for L, case in priors.items() for r in case["groups"]}
    plan = [(large, 128, row) for row in large["raw"]]
    plan += [(small, case["L"], row) for case in small["cases"] for row in case["raw"]]
    if any(sum(item[1]==L for item in plan)!=4 for L in priors):
        raise ValueError("expected four original archive groups at every size")
    binaries = {big: archive.build(weak, large=big, red_distance=True) for big in (False, True)}
    start = monotonic()
    cases, groups = {}, {}

    def write_report():
        report = {"format": "native-star-red-distance/1", "elapsed_seconds": monotonic()-start,
                  "archive": [archive.OVERLAP.name, archive.OVERLAP_L128.name],
                  "replay_build_digests": {"small": binaries[False][1], "large": binaries[True][1]},
                  "law": "Replay the original wide Y,Y source weight and first cut B, the original third FK snapshot, and its overlap recolors. Keep the archived susceptibility-weighted denominator.",
                  "path": "On the full conditional FK graph, contract open monochromatic exterior components. Every traversal into a red site costs one and every traversal into an exterior component costs zero. Count a pair of opposite exterior labels only once, at their minimum red-site distance. The full value sums all connected opposite exterior labels in final components.",
                  "window_weights": "An off-diagonal window score is four times the sum of both assignments of the two passive windows to the opposite exterior labels. The distance mask only restricts endpoint masses to vertices of lattice distance at least two from S.",
                  "audit": "Archive overlap scores remain bit-for-bit equal in every role. The k=1 window partition including the original distance mask and the full all-window exterior mass reproduce the prior replay up to floating-point accumulation order.",
                  "uncertainty": "Four-group delete-one jackknife, including all paired differences and shares. Nominal R64 weight support combines both lags and all roles at each chronological slot.",
                  "bands": BANDS, "masks": MASKS, "window_pairs": PAIRS,
                  "cases": [cases[L] for L in sorted(cases)]}
        pending = DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
        pending.replace(DESTINATION)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {pool.submit(audit_group, binaries[L==128][0], ref, L, row,
                            prior_groups[L, row["group"]]): L for ref, L, row in plan}
        for job in as_completed(jobs):
            L = jobs[job]
            row = job.result()
            groups.setdefault(L, []).append(row)
            print(f"R{L//2} group {row['group']} verified in {row['elapsed_seconds']:.1f}s", flush=True)
            if len(groups[L])==4:
                cases[L] = summarize(sorted(groups[L], key=lambda r: r["group"]), L)
                write_report()
                for region in ("different_windows", "different_windows_distance_ge_2"):
                    estimates = cases[L]["estimates"][region]
                    print(f"R{L//2} {region} " + " ".join(f"{key}={estimates[key]['value']:.6f}±{estimates[key]['group_se']:.6f}"
                                                          for key in BANDS), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=6)
    main(parser.parse_args().workers)
