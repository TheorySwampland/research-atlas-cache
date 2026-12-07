# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Replay the weak-seam variance probe using two independently colored FK fields."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import monotonic

import numpy as np


SCRIPT = Path(__file__).resolve().parent
OUTPUT = SCRIPT.parent / "output"
RAW = OUTPUT / "raw/native-root-overlap"
REFERENCE = OUTPUT / "native-bypass-repeat-soft-seam-result.json"
WIDE = OUTPUT / "native-bypass-wide-root-fk-result.json"
DESTINATION = OUTPUT / "native-root-overlap-result.json"
FORMAT = "native-root-overlap/1"
SIZES = (16, 32, 64)
RECOLORS = {16: 8, 32: 6, 64: 4}
ROLES = np.array([(a, b) for a in range(3) for b in range(3) if a != b])
THIRD = 3 - ROLES.sum(axis=-1)
MARKS = (
    "sampled_full", "direct", "multiple", "integrated_full", "exterior",
    "incident_end", "exterior_direct", "exterior_multiple", "one_red_site",
)
OLD = ("archived_exact", "archived_hard_FK", "archived_half_FK")


def build(reference):
    source = SCRIPT / "native-root-overlap.cpp"
    archive = (OUTPUT / reference["cases"][0]["raw"][0]["cross_sources"]).parent
    includes = {p.name: p.read_bytes() for p in sorted(archive.glob("*.inc"))}
    if len(includes) != 5:
        raise ValueError("expected five archived weak-seam C++ includes")
    wide_source = (SCRIPT / "native-bypass-wide-root-fk.cpp").read_text()
    wide, sep, _ = wide_source.partition("\nint main(")
    if not sep:
        raise ValueError("the archived wide replay CLI boundary changed")
    includes["native-bypass-wide-root-fk-lib.inc"] = wide.encode()
    headers = (
        "native-bypass-wide-root-fk.cpp", "native-bypass-repeat-soft-seam.cpp",
        "native-bypass-repeat-calibration-clean.hpp",
        "native-bypass-repeat-calibration.hpp", "native-bypass-repeat.cpp",
    )
    digest = sha256(source.read_bytes() + b"".join(includes.values()) +
                    b"".join((SCRIPT / name).read_bytes() for name in headers)).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "native-root-overlap"
    if not binary.is_file():
        for name, data in includes.items():
            (folder / name).write_bytes(data)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        "-I", str(folder), "-I", str(SCRIPT), str(source), "-o", str(pending)], check=True)
        pending.replace(binary)
    return binary, digest


def read_group(binary, reference, wide, size, original, repeats):
    start = monotonic()
    group = original["group"]
    kept = reference["retained_per_chain"]
    shifts = reference["shifts"]
    n = len(shifts) * kept
    source_seeds = [original["seeds"][f"{tag}{j}"] for tag in ("SW", "wide") for j in range(3)]
    recolor = int.from_bytes(sha256(f"{FORMAT}:L{size}:group{group}:recolor".encode()).digest()[:8], "big")
    raw = binary.parent / f"R{size//2}-group{group:02d}-kept{kept}-k{repeats}.bin"
    if not raw.is_file():
        pending = raw.with_suffix(".bin.pending")
        args = (binary, size, size//2, reference["burn_per_chain"], kept, *source_seeds, recolor, repeats, pending)
        subprocess.run(list(map(str, args)), check=True, timeout=360)
        pending.replace(raw)

    legacy = np.fromfile(OUTPUT / original["cross_sources"], dtype="=f8").reshape(n, -1)
    heads = len(reference["raw_layout"]["cross_head"])
    old_trials = legacy[:, heads:].reshape(n, len(ROLES), -1)
    wide_trials = np.fromfile(OUTPUT / wide["blue_FK_losses"], dtype="=f8").reshape(n, -1)
    saved = wide_trials[:, 3:].reshape(n, len(ROLES), -1)
    rows = np.fromfile(raw, dtype="=f8").reshape(n, -1)
    readout = rows[:, 3:].reshape(n, len(ROLES), 2+2*len(MARKS))
    first, signed = readout[..., :2].transpose(2, 0, 1)
    scores = readout[..., 2:2+len(MARKS)]
    recolor_variances = readout[..., 2+len(MARKS):]
    m = legacy[:, :3]
    if (not np.isfinite(rows).all() or not np.allclose(rows[:, :3], m, atol=2e-15, rtol=2e-14)
            or not np.array_equal(first, old_trials[..., 0]) or not np.array_equal(first, saved[..., 0])
            or not np.allclose(wide_trials[:, :3], m, atol=2e-15, rtol=2e-14)):
        raise ValueError("FK masses or first-cut flags changed under replay")
    if ((scores < 0).any() or (recolor_variances < 0).any() or (readout[first == 0] != 0).any()):
        raise ValueError("overlap data must be finite, nonnegative and gated by first cuts")
    full, direct, multiple, exact, exterior, ends, ext_dir, ext_mult, one = scores.transpose(2, 0, 1)
    for lhs, rhs in ((full, direct+multiple), (exact, exterior+ends), (exterior, ext_dir+ext_mult)):
        if not np.allclose(lhs, rhs, atol=2e-12):
            raise ValueError("overlap component masses do not partition")
    if (one > ext_dir+2e-12).any() or (ext_dir > direct+2e-12).any():
        raise ValueError("direct exterior certificates are not nested")
    pair = m[:, ROLES].prod(axis=-1)
    triple = pair * m[:, THIRD]
    weights = pair * first
    denom = (triple * first).sum()
    numerators = {
        "archived_exact": (triple * old_trials[..., 1]).sum(),
        "archived_hard_FK": (pair * saved[..., 2]).sum(),
        "archived_half_FK": (pair * saved[..., 1]).sum(),
        "signed_variance_difference": (pair * signed).sum(),
        **dict(zip(MARKS, (pair[..., None] * scores).sum(axis=(0, 1)), strict=True)),
    }
    color_var = (pair[..., None]**2 * recolor_variances).sum(axis=(0, 1))
    support = {}
    for name, score in {"first": weights * m[:, THIRD], "integrated_full": pair * exact,
                        "exterior": pair * exterior, "direct": pair * direct,
                        "exterior_multiple": pair * ext_mult, "one_red_site": pair * one}.items():
        t = score.sum(axis=-1)
        support[name] = {"positive_roles": int(np.count_nonzero(score)), "positive_slots": int(np.count_nonzero(t)),
                         "weight": float(t.sum()), "squared_slot_weight": float(t@t), "max_slot_weight": float(t.max())}
    single = np.fromfile(OUTPUT / original["single_FK"], dtype="=f8").reshape(3, kept, -1)
    return {
        "group": group, "recolors": repeats, "original_SW_and_wide_seeds": source_seeds, "recolor_seed": recolor,
        "original_single_frames": original["single_FK"], "original_triple_frames": original["cross_sources"],
        "original_FK_certificates": wide["blue_FK_losses"], "overlap_frames": str(raw.relative_to(OUTPUT)),
        "elapsed_seconds": monotonic()-start, "first_cut_flags_checked": int(first.size),
        "source_mass_max_roundoff": float(np.max(np.abs(m-rows[:, :3]))),
        "normalizer": float(denom), "pair_first": float(weights.sum()),
        "unconditional_source_mass": float(single[..., 0].mean()), "triple_weight": float(triple.sum()),
        "numerators": {k: float(v) for k, v in numerators.items()},
        "conditional_recolor_numerator_variance": {k: float(v) for k, v in zip(MARKS, color_var, strict=True)},
        "support": support,
    }


def summarize(groups):
    names = list(groups[0]["numerators"])

    def point(rows):
        normalizer = sum(x["normalizer"] for x in rows)
        pair_first = sum(x["pair_first"] for x in rows)
        result = {k: sum(x["numerators"][k] for x in rows) / normalizer for k in names}
        result |= {
            "first_cut_rate": normalizer / sum(x["triple_weight"] for x in rows),
            "same_B_third_V": normalizer / pair_first,
            "ordinary_V_from_all_archived_frames": np.mean([x["unconditional_source_mass"] for x in rows]),
        }
        full = result["integrated_full"]
        result |= {
            "integrated_full_minus_archived_exact": full - result["archived_exact"],
            "integrated_full_minus_archived_hard_FK": full - result["archived_hard_FK"],
            "integrated_full_minus_signed_variance_difference": full - result["signed_variance_difference"],
            "signed_variance_difference_minus_archived_exact": result["signed_variance_difference"] - result["archived_exact"],
            "integrated_full_using_unweighted_V": full * result["same_B_third_V"] / result["ordinary_V_from_all_archived_frames"],
            "direct_share_of_sampled_full": result["direct"] / result["sampled_full"],
            "exterior_share_of_integrated_full": result["exterior"] / full,
            "direct_share_of_exterior": result["exterior_direct"] / result["exterior"],
            "one_red_site_share_of_exterior": result["one_red_site"] / result["exterior"],
            "exterior_direct_minus_archived_hard_FK": result["exterior_direct"] - result["archived_hard_FK"],
            "one_red_site_minus_archived_hard_FK": result["one_red_site"] - result["archived_hard_FK"],
        }
        return result

    center = point(groups)
    leave_one = [point([x for x in groups if x["group"] != row["group"]]) for row in groups]
    se = np.sqrt((len(groups)-1)*np.var([list(x.values()) for x in leave_one], axis=0))
    estimates = {k: {"value": float(x), "group_se": float(s), "group_variance": float(s*s)}
                 for (k, x), s in zip(center.items(), se, strict=True)}
    denom = sum(x["normalizer"] for x in groups)
    for k in MARKS:
        if min(x["recolors"] for x in groups) > 1:
            var = sum(x["conditional_recolor_numerator_variance"][k] for x in groups) / denom**2
            estimates[k]["conditional_recolor_se"] = var**0.5
    support = {}
    for key in groups[0]["support"]:
        parts = [g["support"][key] for g in groups]
        weight = sum(x["weight"] for x in parts)
        squared = sum(x["squared_slot_weight"] for x in parts)
        support[key] = {
            "positive_roles": sum(x["positive_roles"] for x in parts),
            "positive_slots": sum(x["positive_slots"] for x in parts),
            "nominal_slot_weight_ESS": weight**2/squared if squared else None,
            "largest_slot_weight_share": max(x["max_slot_weight"] for x in parts)/weight if weight else None,
        }
    return {"estimates": estimates, "support": support, "leave_one_group_out": leave_one, "raw": groups}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, nargs="+", choices=SIZES, default=SIZES, help="periodic side L (R=L/2)")
    parser.add_argument("--recolors", type=int, help="set the same recolor count at all selected sizes")
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    args = parser.parse_args()
    if args.recolors is not None and args.recolors < 2:
        parser.error("--recolors must be at least 2")
    start = monotonic()
    reference = json.loads(REFERENCE.read_text())
    wide = json.loads(WIDE.read_text())
    if not np.array_equal(reference["raw_layout"]["roles"], ROLES):
        raise ValueError("the original ordered role layout changed")
    old_certs = {(c["L"], x["group"]): x for c in wide["cases"] for x in c["raw"]}
    binary, digest = build(reference)
    groups = {L: [] for L in args.size}
    prior = json.loads(DESTINATION.read_text()) if DESTINATION.is_file() else {"cases": []}
    cases = {c["L"]: c for c in prior["cases"]} if prior.get("source_digest") == digest else {}

    def write_report():
        report = {
            "format": FORMAT, "source_digest": digest, "last_invocation_wall_seconds": monotonic()-start,
            "workers": args.workers, "original_reference": str(REFERENCE.relative_to(OUTPUT)),
            "original_FK_certificate_reference": str(WIDE.relative_to(OUTPUT)),
            "boundary": reference["boundary"], "bulk_beta": reference["bulk_beta"],
            "independent_groups_per_size": reference["independent_groups"], "original_SW_burn": reference["burn_per_chain"],
            "original_SW_kept": reference["retained_per_chain"], "old_cyclic_alignments": reference["shifts"],
            "law": "Reconstruct the original SW frames deterministically from the saved seeds. No additional equilibrium samples are generated. Use the magnetic-weighted red FK restricted to edges with neither endpoint in its marked odd root S and the unweighted, independent third-role original FK on H. Conditional on the red root and first blue cut, the red restriction has the zero-field FK law on the hard domain D with S isolated. This restriction claim uses the red source-weighted frame. The first blue odd root cut exactly matches all old rows.",
            "overlap": "Give each cluster of D and H an independent fair sign. With epsilon the product field, keep the union of their occupied physical bonds outside S when epsilon is constant across the bond and all occupied third-role bonds incident to S. Unaffected edges have K=0 or 2J. Incident edges have K=J. Conditional on the two spin fields the retained bonds are the satisfied-bond FK tosses at K. For each joined cluster, sample four times its opposite-sign Y mass product or integrate the free D signs at S analytically. Y is the sum of the same four archived windows, with diagonals retained in all susceptibilities.",
            "partition": "Direct means the opposite-sign components are adjacent in the quotient by all monochromatic open bonds. Unique unordered quotient pairs count once. The remaining connected opposite-sign components require at least three crossing bonds. Exterior mass has both endpoints outside S. One-red-site mass joins opposite-sign components of the restricted exterior through incident H bonds reaching the same site of S and counts each exterior component pair once.",
            "normalization": "Each absolute loss takes the two original source masses for the red and first blue roles. The unchanged denominator is their product times the first flag times the original third FK mass. The latter is the unweighted ordinary FK estimate of the host variance. The archived exact reference uses its old three-source flags and weights; the hard and half FK references read the old saved third-role absolute certificates.",
            "uncertainty": "Group SE and variance use delete-one-original-group jackknife, keeping every role and time alignment together. Conditional recolor SE uses only independent within-role recolors and estimates their contribution at fixed archived configurations. Nominal slot weight ESS ignores group and shared-frame dependence.",
            "raw_layout": {"head": ["source_mass0", "source_mass1", "source_mass2"],
                           "ordered_roles": ROLES.tolist(), "each_role": ["first_cut", "signed_variance_difference", *MARKS,
                                                                          *[f"{k}_recolor_mean_variance" for k in MARKS]]},
            "cases": [cases[L] for L in sorted(cases)],
        }
        pending = DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
        pending.replace(DESTINATION)

    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        jobs = {
            workers.submit(read_group, binary, reference, old_certs[L, row["group"]], L, row,
                           args.recolors or RECOLORS[L]): L
            for L in sorted(groups) for case in reference["cases"] if case["L"] == L for row in case["raw"]
        }
        for job in as_completed(jobs):
            L = jobs[job]
            row = job.result()
            groups[L].append(row)
            print(f"R{L//2} group {row['group']:02d}: {row['elapsed_seconds']:.2f} seconds, first flags verified", flush=True)
            if len(groups[L]) == reference["independent_groups"]:
                data = summarize(sorted(groups[L], key=lambda x: x["group"]))
                cases[L] = {"R": L//2, "L": L, "seam_J": L**(-0.75), **data}
                write_report()
                e = data["estimates"]
                keys = ("integrated_full", "archived_exact", "exterior", "exterior_direct", "exterior_multiple",
                        "one_red_site", "integrated_full_minus_archived_exact")
                print(f"R{L//2} " + ", ".join(f"{k}={e[k]['value']:.6f}±{e[k]['group_se']:.6f}" for k in keys), flush=True)


if __name__ == "__main__":
    main()
