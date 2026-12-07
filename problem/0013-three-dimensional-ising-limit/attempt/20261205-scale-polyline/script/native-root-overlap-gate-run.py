# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Measure pair-specific physical red-hub correlations on the archived overlap draws."""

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
DESTINATION = OUTPUT / "native-root-overlap-gate-result.json"
REFERENCE = OUTPUT / "native-root-overlap-result.json"
SOFT = OUTPUT / "native-bypass-repeat-soft-seam-result.json"
FORMAT = "native-root-overlap-gate/1"
SIDES = (16, 32, 64)
ALL_LEVELS = (1, 2, 4, 8, 16, 32, 64)
GATES = ["single_site_potential", *[f"T{l}" for l in ALL_LEVELS], *[f"T{l}_standoff" for l in ALL_LEVELS]]
BASE = ["one_red_site", "exterior_direct", "exterior", "integrated_full", "archived_hard_FK"]


def build(archive):
    sources = [SCRIPT / name for name in (
        "native-root-overlap-gate.cpp", "native-root-overlap.cpp", "native-bypass-wide-root-fk.cpp",
        "native-bypass-repeat-soft-seam.cpp", "native-bypass-repeat-calibration-clean.hpp",
        "native-bypass-repeat-calibration.hpp", "native-bypass-repeat.cpp",
    )]
    includes = {p.name: p.read_bytes() for p in sorted(archive.glob("*.inc"))}
    if len(includes) != 5:
        raise ValueError("expected five archived weak-seam includes")
    for path in sources[1:3]:
        body, delimiter, _ = path.read_bytes().partition(b"\nint main(")
        if not delimiter:
            raise ValueError(f"missing CLI boundary in {path.name}")
        includes[f"{path.stem}-lib.inc"] = body
    digest = sha256(b"".join(p.read_bytes() for p in sources) + b"".join(includes.values())).hexdigest()[:16]
    folder = OUTPUT / "raw/native-root-overlap-gate" / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "native-root-overlap-gate"
    if not binary.is_file():
        for name, contents in includes.items():
            (folder / name).write_bytes(contents)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-Wno-unused-function",
                        "-I", str(folder), "-I", str(SCRIPT), str(sources[0]), "-o", str(pending)], check=True)
        pending.replace(binary)
    return binary, digest


def read_group(binary, L, original, archive, roles, base_columns):
    start = monotonic()
    R, group = L//2, archive["group"]
    n = original["original_SW_kept"] * len(original["old_cyclic_alignments"])
    stored = OUTPUT / archive["overlap_frames"]
    raw = binary.parent / stored.name
    if not raw.is_file():
        pending = raw.with_suffix(".bin.pending")
        args = (binary, L, R, original["original_SW_burn"], original["original_SW_kept"],
                *archive["original_SW_and_wide_seeds"], archive["recolor_seed"], archive["recolors"], pending)
        subprocess.run(list(map(str, args)), check=True, timeout=360)
        pending.replace(raw)

    prior = np.fromfile(stored, dtype="=f8").reshape(n, -1)
    baseline = prior[:, 3:].reshape(n, len(roles), len(base_columns))
    rows = np.fromfile(raw, dtype="=f8").reshape(n, -1)
    data = rows[:, 3:].reshape(n, len(roles), len(base_columns) + 2*len(GATES))
    first = baseline[..., base_columns.index("first_cut")]
    if not np.array_equal(prior[:, :3], rows[:, :3]) or not np.array_equal(baseline, data[..., :len(base_columns)]):
        raise ValueError("the physical gate probe did not reproduce the prior overlap draws exactly")
    gate = data[..., len(base_columns):len(base_columns)+len(GATES)]
    variance = data[..., -len(GATES):]
    if not np.isfinite(data).all() or (gate < 0).any() or (variance < 0).any() or (gate[first==0] != 0).any():
        raise ValueError("invalid physical gate output")
    levels = [l for l in ALL_LEVELS if l <= L]
    scores = gate[..., 1:1+len(levels)]
    standoff = gate[..., 1+len(ALL_LEVELS):1+len(ALL_LEVELS)+len(levels)]
    if ((np.diff(scores, axis=-1)<-2e-12).any() or (np.diff(standoff, axis=-1)<-2e-12).any()
            or (standoff>scores+2e-12).any() or (scores[..., 0]>gate[..., 0]+2e-12).any()):
        raise ValueError("physical gate scores violate the per-configuration inequalities")

    # The baseline manifest normalizes with the bit-matched archived source file.
    source = np.fromfile(OUTPUT / archive["original_triple_frames"], dtype="=f8").reshape(n, -1)[:, :3]
    if not np.allclose(source, prior[:, :3], atol=2e-15, rtol=2e-14):
        raise ValueError("archived source masses changed")
    pair = source[:, roles].prod(axis=-1)
    norm = (pair * source[:, 3-roles.sum(axis=-1)] * first).sum()
    if abs(norm-archive["normalizer"]) > 2e-12*norm:
        raise ValueError("the original normalization changed")
    used = [0, *[GATES.index(f"T{l}") for l in levels], *[GATES.index(f"T{l}_standoff") for l in levels]]
    estimates = (pair[..., None] * gate[..., used]).sum(axis=(0, 1))
    color_var = (pair[..., None]**2 * variance[..., used]).sum(axis=(0, 1))
    support = {}
    for key in ("T1", f"T{L}", "T1_standoff"):
        t = (pair * gate[..., GATES.index(key)]).sum(axis=-1)
        support[key] = {"positive_slots": int(np.count_nonzero(t)), "slot_sum": float(t.sum()), "slot_square_sum": float(t@t),
                        "largest_slot": float(t.max())}
    return {
        "group": group, "norm": float(norm), "overlap_archive": archive["overlap_frames"],
        "original_triple_frames": archive["original_triple_frames"],
        "gate_replay": str(raw.relative_to(OUTPUT)), "recolors": archive["recolors"], "recolor_seed": archive["recolor_seed"],
        "overlap_reports_reproduced_exactly": n*len(roles), "elapsed_seconds": monotonic()-start,
        "numerators": {**{GATES[i]: float(a) for i,a in zip(used, estimates, strict=True)},
                       **{k: archive["numerators"][k] for k in BASE}},
        "conditional_recolor_numerator_variance": {GATES[i]: float(a) for i,a in zip(used, color_var, strict=True)},
        "support": support,
    }


def summarize(groups, L):
    levels = [l for l in ALL_LEVELS if l <= L]

    def point(rows):
        norm = sum(x["norm"] for x in rows)
        z = {k: sum(x["numerators"][k] for x in rows)/norm for k in rows[0]["numerators"]}
        z |= {
            "T1_minus_quarter_sampled_one_red_site": z["T1"]-z["one_red_site"]/4,
            "sampled_one_red_site_minus_T1": z["one_red_site"]-z["T1"],
            "exterior_minus_full_red_gate": z["exterior"]-z[f"T{L}"],
            "full_loss_minus_full_red_gate": z["integrated_full"]-z[f"T{L}"],
            "T1_share_of_sampled_one_red_site": z["T1"]/z["one_red_site"],
            "T1_share_of_single_site_potential": z["T1"]/z["single_site_potential"],
            "T1_standoff_share": z["T1_standoff"]/z["T1"],
            "full_red_gate_share_of_exterior": z[f"T{L}"]/z["exterior"],
            "full_red_gate_share_of_full_loss": z[f"T{L}"]/z["integrated_full"],
            "full_red_gate_minus_archived_hard_FK": z[f"T{L}"]-z["archived_hard_FK"],
        }
        z |= {f"T{b}_minus_T{a}": z[f"T{b}"]-z[f"T{a}"] for a,b in zip(levels[:-1], levels[1:], strict=True)}
        return z

    center = point(groups)
    leave = [point([x for x in groups if x["group"] != g["group"]]) for g in groups]
    error = np.sqrt((len(groups)-1)*np.var([list(z.values()) for z in leave], axis=0))
    estimates = {k: {"value": float(v), "group_se": float(s)} for (k,v),s in zip(center.items(),error,strict=True)}
    norm = sum(x["norm"] for x in groups)
    for k in groups[0]["conditional_recolor_numerator_variance"]:
        var = sum(z["conditional_recolor_numerator_variance"][k] for z in groups)
        estimates[k]["conditional_recolor_se"] = float(np.sqrt(var)/norm)
    support = {}
    for k in groups[0]["support"]:
        parts = [x["support"][k] for x in groups]
        weight = sum(z["slot_sum"] for z in parts)
        squared = sum(z["slot_square_sum"] for z in parts)
        support[k] = {
            "positive_slots": sum(z["positive_slots"] for z in parts),
            "slot_weight_ESS": weight**2/squared if squared else None,
            "largest_slot_share": max(z["largest_slot"] for z in parts)/weight if weight else None,
        }
    return {"R": L//2, "L": L, "levels": levels, "estimates": estimates, "support": support,
            "leave_one_group_out": leave, "raw": groups}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, nargs="+", choices=SIDES, default=SIDES, help="periodic sides L=2R")
    parser.add_argument("--workers", type=int, choices=(1,2), default=2)
    args = parser.parse_args()
    start = monotonic()
    prior = json.loads(REFERENCE.read_text())
    source = json.loads(SOFT.read_text())
    binary, digest = build((OUTPUT / source["cases"][0]["raw"][0]["cross_sources"]).parent)
    roles = np.array(prior["raw_layout"]["ordered_roles"])
    cols = prior["raw_layout"]["each_role"]
    cases = {}
    if DESTINATION.is_file():
        old = json.loads(DESTINATION.read_text())
        if old.get("source_digest")==digest and old.get("overlap_source_digest")==prior["source_digest"]:
            cases = {c["L"]: c for c in old["cases"]}
    groups = {L: [] for L in args.size}

    def write_report():
        report = {
            "format": FORMAT, "source_digest": digest, "overlap_source_digest": prior["source_digest"],
            "overlap_manifest": str(REFERENCE.relative_to(OUTPUT)), "last_invocation_wall_seconds": monotonic()-start,
            "workers": args.workers, "raw_layout": {"head": prior["raw_layout"]["head"], "ordered_roles": roles.tolist(),
                                                   "each_role": cols+GATES+[f"{k}_recolor_mean_variance" for k in GATES]},
            "law": "Freeze the exterior overlap FK bonds and product colors, leaving a residual ferromagnetic model with actual modified bond strengths J on all original physical edges incident to S. For each opposite-colored exterior pair A,B with positive Y mass, keep only its physical legs to red hubs and delete all other interactions. A hub contributes effective pair coupling atanh(tanh(J_Ahub)*tanh(J_Bhub)). Sum over hubs and take tanh for the exact pair correlation. Multiply by four times the exterior pair mass. Every physical edge to a retained hub is counted, independent of its saved open flag.",
            "levels": "At level l, reveal only red-internal bonds with both endpoints in the same aligned l-by-l-by-l lattice cell. Contract open bonds, and treat closed bonds as absent. Within the residual model delete all unrevealed red-red interactions. The measured pair correlation is monotone in l on every draw. The l=L case contracts all open red-red overlap FK bonds, including wraps.",
            "scores": "T1 uses individual red sites. single_site_potential counts an opposite-color pair once if it has any physical two-leg contact with the same red site. The standoff columns only take Y endpoints at graph distance at least two from S, retaining the original exterior clusters and gates. Gate mobilities are finite-size estimates of lower bounds on the same conditional hard exterior variance loss.",
            "replay": "All source masses, first flags, original overlap results, and recoloring variances were verified bit-for-bit against the baseline overlap replay on every row. The same original red and first-blue source weights and ordinary third-frame susceptibility normalize every gate score. No further equilibrium samples were drawn.",
            "uncertainty": "Group uncertainties are a four-group delete-one jackknife. Conditional recolor uncertainties preserve the original frames and average the exact gate scores across the same independent recolors.",
            "cases": [cases[L] for L in sorted(cases)],
        }
        pending = DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
        pending.replace(DESTINATION)

    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        jobs = {workers.submit(read_group,binary,L,prior,row,roles,cols): L
                for L in sorted(groups) for case in prior["cases"] if case["L"]==L for row in case["raw"]}
        for job in as_completed(jobs):
            L = jobs[job]
            row = job.result()
            groups[L].append(row)
            print(f"R{L//2} group {row['group']:02d}: {row['elapsed_seconds']:.2f}s, overlap replay equal", flush=True)
            if len(groups[L]) == prior["independent_groups_per_size"]:
                cases[L] = summarize(sorted(groups[L],key=lambda g: g["group"]),L)
                write_report()
                e = cases[L]["estimates"]
                names = ["T1", "T2", "T4", f"T{L}", "T1_standoff", f"T{L}_standoff",
                         "T1_minus_quarter_sampled_one_red_site", "sampled_one_red_site_minus_T1"]
                print(f"R{L//2}, " + ", ".join(f"{k}={e[k]['value']:.6f}±{e[k]['group_se']:.6f}" for k in names), flush=True)


if __name__ == "__main__":
    main()
