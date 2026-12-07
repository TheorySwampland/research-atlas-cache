# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Replay the old conditional gate measure and estimate shared-site witness moments."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import monotonic

import numpy as np


SCRIPT = Path(__file__).resolve().parent
OUTPUT = SCRIPT.parent / "output"
DESTINATION = OUTPUT / "native-root-overlap-incident-moment-result.json"
OVERLAP = OUTPUT / "native-root-overlap-result.json"
GATE = OUTPUT / "native-root-overlap-gate-result.json"
SOFT = OUTPUT / "native-bypass-repeat-soft-seam-result.json"
FORMAT = "native-root-overlap-incident-moment/1"
THRESHOLDS = (1,2,4,8,16)
MOMENTS = ("U0","U1","U2","host_spin_disagreement_U0","host_spin_disagreement_U1",
           "uncolored_U0","uncolored_U1","uncolored_U2",
           *(f"U{p}_N_gt_{n}" for n in THRESHOLDS for p in (0,1,2)))


def build(archive):
    dependencies = [SCRIPT / name for name in (
        "native-root-overlap-incident-moment.cpp", "native-root-overlap.cpp", "native-bypass-wide-root-fk.cpp",
        "native-bypass-repeat-soft-seam.cpp", "native-bypass-repeat-calibration-clean.hpp",
        "native-bypass-repeat-calibration.hpp", "native-bypass-repeat.cpp",
    )]
    includes = {p.name:p.read_bytes() for p in sorted(archive.glob("*.inc"))}
    if len(includes)!=5:
        raise ValueError("expected five archived weak-seam replay includes")
    for src in dependencies[1:3]:
        body, sep, _ = src.read_bytes().partition(b"\nint main(")
        if not sep:
            raise ValueError(f"archived CLI boundary changed for {src.name}")
        includes[src.stem+"-lib.inc"] = body
    digest = sha256(b"".join(p.read_bytes() for p in dependencies)+b"".join(includes.values())).hexdigest()[:16]
    folder = OUTPUT / "raw/native-root-overlap-incident-moment" / digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder / "native-root-overlap-incident-moment"
    if not binary.is_file():
        for name,b in includes.items():
            (folder/name).write_bytes(b)
        pending = binary.with_suffix(".pending")
        command = ("c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-Wno-unused-function",
                   "-I",folder,"-I",SCRIPT,dependencies[0],"-o",pending)
        subprocess.run(list(map(str,command)),check=True)
        pending.replace(binary)
    return binary,digest


def replay(binary, overlap, gate, L, row, gate_row):
    start = monotonic()
    kept,burn = overlap["original_SW_kept"],overlap["original_SW_burn"]
    slots = kept*len(overlap["old_cyclic_alignments"])
    roles = np.array(overlap["raw_layout"]["ordered_roles"])
    third = 3-roles.sum(axis=-1)
    base_count = len(overlap["raw_layout"]["each_role"])
    raw = binary.parent/f"R{L//2}-group{row['group']:02d}-kept{kept}-k{row['recolors']}.bin"
    if not raw.is_file():
        pending = raw.with_suffix(".bin.pending")
        args = (binary,L,L//2,burn,kept,*row["original_SW_and_wide_seeds"],row["recolor_seed"],row["recolors"],pending)
        subprocess.run(list(map(str,args)),check=True,timeout=240)
        pending.replace(raw)
    data = np.fromfile(raw,dtype="=f8").reshape(slots,-1)
    reports = data[:,3:].reshape(slots,len(roles),base_count+2*len(MOMENTS))
    m = np.fromfile(OUTPUT/row["original_triple_frames"],dtype="=f8").reshape(slots,-1)[:,:3]
    old_overlap = np.fromfile(OUTPUT/row["overlap_frames"],dtype="=f8").reshape(slots,-1)
    old_gate = np.fromfile(OUTPUT/gate_row["gate_replay"],dtype="=f8").reshape(slots,-1)
    archived_gate_columns = gate["raw_layout"]["each_role"]
    M1 = old_gate[:,3:].reshape(slots,len(roles),len(archived_gate_columns))[...,archived_gate_columns.index("single_site_potential")]
    first = reports[...,0]
    score = reports[...,base_count:base_count+len(MOMENTS)]
    recolor_var = reports[...,base_count+len(MOMENTS):]
    if (not np.array_equal(data[:,:3],old_overlap[:,:3])
            or not np.array_equal(reports[...,:base_count].reshape(slots,-1),old_overlap[:,3:])):
        raise ValueError("old first cuts, sources or overlap recolor scores changed")
    if not np.allclose(score[...,0],M1,atol=2e-13,rtol=2e-13):
        raise ValueError("U0 does not equal the older magnetic contact mass M1")
    if (not np.isfinite(score).all() or not np.isfinite(recolor_var).all() or (score<0).any() or (recolor_var<0).any()
            or np.any(score[first==0]) or np.any(score[...,1]**2>score[...,0]*score[...,2]+2e-12)):
        raise ValueError("invalid conditional witness moments")
    if (score[...,3:5]>score[...,:2]+2e-12).any() or (score[...,:3]>score[...,5:8]+2e-12).any():
        raise ValueError("colored/spin-filtered submeasure exceeds its parent measure")
    tail = score[...,8:].reshape(slots,len(roles),len(THRESHOLDS),3)
    if ((np.diff(tail,axis=-2)>2e-12).any() or (tail>score[...,None,:3]+2e-12).any()):
        raise ValueError("weighted witness tails must be nested")
    pair = m[:,roles].prod(axis=-1)
    normalizer = (pair*m[:,third]*first).sum()
    if abs(normalizer-row["normalizer"])>2e-13*normalizer:
        raise ValueError("conditional magnetic normalization changed")
    weighted = (pair[...,None]*score).sum(axis=(0,1))
    within_var = (pair[...,None]**2*recolor_var).sum(axis=(0,1))
    return {
        "group":row["group"],"normalizer":float(normalizer),
        "numerators":dict(zip(MOMENTS,map(float,weighted),strict=True)),
        "recolor_numerator_variances":dict(zip(MOMENTS,map(float,within_var),strict=True)),
        "original_M1_numerator":float((pair*M1).sum()),
        "M1_max_absolute_error_per_role":float(np.max(np.abs(M1-score[...,0]))),
        "original_slots_and_roles_checked":int(first.size),"first_cut_slots":int(np.count_nonzero(first)),
        "original_gate_raw":gate_row["gate_replay"],"original_overlap_raw":row["overlap_frames"],
        "original_source_triples":row["original_triple_frames"],"moment_raw":str(raw.relative_to(OUTPUT)),
        "recolors":row["recolors"],"recolor_seed":row["recolor_seed"],"elapsed_seconds":monotonic()-start,
    }


def summarize(rows,L):
    def point(groups):
        norm = sum(g["normalizer"] for g in groups)
        s = {k:sum(g["numerators"][k] for g in groups)/norm for k in MOMENTS}
        m,u1,u2 = (s[k] for k in ("U0","U1","U2"))
        old = sum(g["original_M1_numerator"] for g in groups)/norm
        ratio = u1*u1/u2
        s |= {"archived_M1":old,"U0_minus_archived_M1":m-old,
              "Cauchy_lower":ratio,"Cauchy_fraction_of_M1":ratio/m,
              "mean_N_weighted":u1/m,"mean_N_size_biased":u2/u1,
              "host_spin_disagreement_fraction_of_U0":s["host_spin_disagreement_U0"]/m,
              "host_spin_disagreement_fraction_of_U1":s["host_spin_disagreement_U1"]/u1,
              "colored_fraction_of_uncolored_U0":m/s["uncolored_U0"],
              "colored_fraction_of_uncolored_U1":u1/s["uncolored_U1"]}
        for t in THRESHOLDS:
            s[f"magnetic_mass_N_le_{t}"]=m-s[f"U0_N_gt_{t}"]
            s[f"magnetic_fraction_N_le_{t}"]=1-s[f"U0_N_gt_{t}"]/m
            s[f"U1_tail_fraction_N_gt_{t}"]=s[f"U1_N_gt_{t}"]/u1
            s[f"U2_tail_fraction_N_gt_{t}"]=s[f"U2_N_gt_{t}"]/u2
        return s

    center = point(rows)
    leave = [point([r for r in rows if r["group"]!=row["group"]]) for row in rows]
    se = np.sqrt((len(rows)-1)*np.var([list(x.values()) for x in leave],axis=0))
    estimates = {k:{"value":float(v),"group_se":float(s)} for (k,v),s in zip(center.items(),se,strict=True)}
    norm = sum(g["normalizer"] for g in rows)
    for k in MOMENTS:
        variance = sum(g["recolor_numerator_variances"][k] for g in rows)
        estimates[k]["conditional_recolor_se"] = float(np.sqrt(variance)/norm)
    return {"R":L//2,"L":L,"estimates":estimates,"raw":rows,"leave_one_group_out":leave}


def main():
    source = json.loads(SOFT.read_text())
    overlap = json.loads(OVERLAP.read_text())
    gate = json.loads(GATE.read_text())
    if overlap["source_digest"]!=gate["overlap_source_digest"]:
        raise ValueError("the archived gate and overlap reports refer to different recolors")
    binary,digest = build((OUTPUT/source["cases"][0]["raw"][0]["cross_sources"]).parent)
    gate_items = {(c["L"],r["group"]):r for c in gate["cases"] for r in c["raw"]}
    start = monotonic()
    groups, cases = {},{}

    def write_report():
        report = {
            "format":FORMAT,"source_digest":digest,"old_gate_manifest":str(GATE.relative_to(OUTPUT)),
            "old_overlap_manifest":str(OVERLAP.relative_to(OUTPUT)),"elapsed_seconds":monotonic()-start,
            "law":"Reuse the exact weak-seam red, first-blue and ordinary third-blue FK snapshots and recolors. The original red-by-first-blue weights multiply scores with cut B, using the same denominator of their product times the ordinary third-frame original susceptibility.",
            "moments":"N counts distinct original S sites with physical edges to both marked exterior components, regardless of FK opening. Include 4 m_A m_B once per unordered opposite-overlap pair for U0 and multiply by N or N^2 for U1, U2. U0 is the old M1 and is audited on every report. Uncolored scores use the same mass convention for all different neighboring exterior components irrespective of overlap color.",
            "host_spin":"Read the actual sigma sign used in the original H-cluster recolor from the saved seeds and host labels. Sigma is constant on each connected exterior overlap component. Host-spin disagreement is scored only on opposite-overlap pairs.",
            "uncertainty":"Four-group delete-one errors preserve the actual chain, color and role dependencies. Conditional recolor errors use the within-role independent recolors on the fixed reports. The Cauchy ratio is a diagnostic Monte Carlo estimate, and no scaling assertion follows.",
            "raw_layout":{"head":overlap["raw_layout"]["head"],"roles":overlap["raw_layout"]["ordered_roles"],
                          "per_role":[*overlap["raw_layout"]["each_role"],*MOMENTS,*[f"{k}_mean_variance" for k in MOMENTS]]},
            "cases":[cases[L] for L in sorted(cases)],
        }
        pending = DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
        pending.replace(DESTINATION)

    with ThreadPoolExecutor(max_workers=2) as pool:
        jobs = {pool.submit(replay,binary,overlap,gate,c["L"],r,gate_items[c["L"],r["group"]]):c["L"]
                for c in overlap["cases"] for r in c["raw"]}
        for task in as_completed(jobs):
            L=jobs[task]
            row=task.result()
            groups.setdefault(L,[]).append(row)
            print(f"R{L//2} group {row['group']:02d}: {row['elapsed_seconds']:.2f}s, old M1 and overlap verified",flush=True)
            if len(groups[L])==overlap["independent_groups_per_size"]:
                cases[L]=summarize(sorted(groups[L],key=lambda x:x["group"]),L)
                write_report()
                e=cases[L]["estimates"]
                print(f"R{L//2} "+" ".join(f"{k}={e[k]['value']:.6f}±{e[k]['group_se']:.6f}" for k in
                      ("U0","U1","U2","Cauchy_lower","mean_N_weighted","host_spin_disagreement_fraction_of_U1")),flush=True)


if __name__=="__main__":
    main()
