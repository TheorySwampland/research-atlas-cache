# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Repeat the independent blue trial with both sources in the same wide window."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from math import sqrt
from pathlib import Path
import runpy
import subprocess
from time import monotonic

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent/"output"
SEPARATE = runpy.run_path(str(HERE/"native-bypass-repeat-run.py"))
PEEL = SEPARATE["PEEL"]
RAW,SIZES,KEPT,GROUPS,SHIFTS = (SEPARATE[k] for k in ("RAW","SIZES","KEPT","GROUPS","SHIFTS"))
FORMAT = "native-bypass-repeat-wide/1"
COLUMNS = ("wide_W_a","wide_W_b",*(f"red_{color}_{red}_blue_{blue}" for color in range(2) for red in "ab" for blue in "ab"))
OWN = ("separated_W_audit","FK_A_YY_0","FK_A_YY_1","coincident_color_0","coincident_color_1")


def build(peel):
    source = HERE/"native-bypass-repeat-wide.cpp"
    library = OUTPUT/"raw"/"native-bypass-peel"/peel["source_digest"]/"native-bypass-peel-replay.inc"
    include = library.read_bytes()
    digest = sha256(source.read_bytes()+(HERE/"native-bypass-repeat.cpp").read_bytes()+include).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"native-bypass-repeat-wide"
    if not binary.exists():
        (folder/"native-bypass-replay.inc").write_bytes(include)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(folder),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def wide_seed(side,chain,color):
    return int.from_bytes(sha256(f"{FORMAT}:{side}:{chain}:{color}:endpoints-and-parity".encode()).digest()[:8],"big")


def replay(binary,side,group,reference):
    a,b = group
    native = reference["native_seeds"]
    wide = [wide_seed(side,j,k) for j in group for k in range(2)]
    if len(set((*native,*wide)))!=10:
        raise ValueError("wide replay duplicates a seed")
    stem = binary.parent/f"L{side}-wide-repeat-{a:02d}-{b:02d}-n{KEPT}"
    result = stem.with_suffix(".bin")
    audits = [stem.with_name(stem.name+f"-{j}.audit") for j in "ab"]
    own = [stem.with_name(stem.name+f"-{j}-own.bin") for j in "ab"]
    if not all(p.is_file() for p in (result,*audits,*own)):
        pending = stem.with_name(stem.name+"-pending")
        result_pending = pending.with_suffix(".bin")
        audits_old = [(OUTPUT/p).read_bytes() for p in reference["audits"]]
        if len(audits_old[0].splitlines())!=len(audits_old[1].splitlines()):
            raise ValueError("the saved chain audit bins use different sizes")
        bin_size = KEPT//len(audits_old[0].splitlines())
        args = (binary,side,*native,*wide,1024,1024,KEPT,bin_size,result_pending,pending)
        subprocess.run([str(arg) for arg in args],check=True)
        for letter,p,q in zip("ab",audits,own,strict=True):
            pending.with_name(pending.name+f"-{letter}.audit").replace(p)
            pending.with_name(pending.name+f"-{letter}-own.bin").replace(q)
        result_pending.replace(result)
    sources = []
    for p,audit,own_file,old_own in zip(reference["audits"],audits,own,reference["verified_own_odd_probe"],strict=True):
        if (OUTPUT/p).read_bytes()!=audit.read_bytes():
            raise ValueError(f"the window-wide readout changed the original SW replay: {audit}")
        original = np.fromfile(OUTPUT/old_own,dtype="=f8").reshape(KEPT,len(SEPARATE["OWN"]))
        values = np.fromfile(own_file,dtype="=f8").reshape(KEPT,len(OWN))
        if (not np.isfinite(values).all() or not np.array_equal(values[:,0],original[:,0]) or
                np.any(values[:,1:3]<=0) or np.any(values[:,1:3]>16+1e-12)):
            raise ValueError(f"native sweep or wide FK source mass differs: {own_file}")
        sources.append(values)
    rows = np.fromfile(result,dtype="=f8").reshape(len(SHIFTS),KEPT,len(COLUMNS))
    if not np.isfinite(rows).all() or np.any((rows[:,:,2:]!=0)&(rows[:,:,2:]!=1)):
        raise ValueError(f"bad recorded wide repeat outcomes: {result}")
    for j,shift in enumerate(SHIFTS):
        a_w = sources[0][:,1]*sources[0][:,2]
        b_w = sources[1][:,1]*sources[1][:,2]
        if not np.array_equal(rows[j,:,:2],np.column_stack((a_w,b_w[(np.arange(KEPT)+shift)%KEPT]))):
            raise ValueError(f"wrong paired wide-window masses: {result}")
    return rows,np.stack(sources),{
        "group":group,"native_seeds":native,"wide_endpoint_parity_seeds":wide,
        "wide_cross_trials":str(result.relative_to(OUTPUT)),"wide_own_rows":[str(p.relative_to(OUTPUT)) for p in own],
        "original_sw_audit":[str(p.relative_to(OUTPUT)) for p in audits],"matching_separated_reference":reference["cross_trial_rows"],
    }


def statistics(row,diagonal):
    den,x,y,mean_A,coincident_mass = row
    q,m2 = x/den,y/den
    return {"q_single_blue":q,"m2_both_blue":m2,"rho_second_blue_given_first":m2/q,"rho_minus_q":m2/q-q,
            "m2_minus_q_squared":m2-q*q,"E_FK_A_YY":mean_A,
            "observed_source_coincidence_in_weighted_marginal":coincident_mass/mean_A,
            "predicted_source_coincidence_in_weighted_marginal":diagonal/mean_A,
            "observed_minus_predicted_coincidence":(coincident_mass-diagonal)/mean_A}


def summarize(side,jobs):
    blocks,weights,single,double = [],[],[],[]
    for group,sources,_ in jobs:
        flat = group.reshape(-1,len(COLUMNS))
        score = flat[:,2:].reshape(-1,2,2,2)
        w = flat[:,0]*flat[:,1]
        q,m2 = score.mean(axis=(1,2,3)),(score[:,:,:,0]*score[:,:,:,1]).mean(axis=(1,2))
        blocks.append([w.sum(),w@q,w@m2,sources[:,:,1:3].mean(),(sources[:,:,1:3]*sources[:,:,3:5]).mean()])
        weights.append(w)
        single.append(w*q)
        double.append(w*m2)
    blocks = np.asarray(blocks)
    # The four compact window supports are disjoint. This is sum_x Y(x)^2
    # for the exact normalized product bumps shared by the original sampler.
    radius = (side-1)//6
    x = 6*np.arange(-radius,radius+1)/side
    a = np.exp(1-1/(1-x*x))
    diagonal = 4*np.sum((a/a.sum())**2)**3
    center = statistics(blocks.mean(axis=0),diagonal)
    deleted = [statistics((blocks.sum(axis=0)-r)/(len(blocks)-1),diagonal) for r in blocks]
    error = np.sqrt((len(blocks)-1)*np.array([tuple(t.values()) for t in deleted]).var(axis=0))
    out = {key:{"value":float(value),"group_se":float(se)} for (key,value),se in zip(center.items(),error,strict=True)}
    cov,_,native_refs,_ = PEEL["OLD"]["ARCHIVE"]["baseline"]("periodic",side)
    spin = cov.sum(axis=(1,2))
    spin_se = spin.std(ddof=1)/sqrt(len(spin))
    return {"L":side,"estimates":out,"fixed_diagonal_source_mass":float(diagonal),"old_independent_spin_calibration":{
                "E_Y_squared":float(spin.mean()),"chain_se":float(spin_se),"archives":native_refs,
                "paired_SW_mean_A_minus_independent_spin_variance":float(center["E_FK_A_YY"]-spin.mean()),
                "combined_SE":float(np.hypot(out["E_FK_A_YY"]["group_se"],spin_se)),
            },"nominal_weight_support":{
                "cross_slots":PEEL["OLD"]["support"](np.concatenate(weights)),
                "four_groups":PEEL["OLD"]["support"](blocks[:,0]),
                "first_blue_success":PEEL["OLD"]["support"](np.concatenate(single)),
                "two_blue_success":PEEL["OLD"]["support"](np.concatenate(double)),
            },"per_group_estimates":[{"chain_pair":g,"estimates":statistics(r,diagonal)} for g,r in zip(GROUPS,blocks,strict=True)],
            "uncensored_wide_current_draws":2*2*len(GROUPS)*KEPT,"raw":[j[-1] for j in jobs]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    args = parser.parse_args()
    prior,peel = (json.loads((OUTPUT/f).read_text()) for f in ("native-bypass-repeat-result.json","native-bypass-peel-result.json"))
    saved = {case["L"]:case["raw"] for case in prior["cases"]}
    binary,digest = build(peel)
    start = monotonic()
    groups = {side:[None]*len(GROUPS) for side in SIZES}
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        pending = {workers.submit(replay,binary,side,g,saved[side][i]):(side,i)
                   for side in SIZES for i,g in enumerate(GROUPS)}
        for task in as_completed(pending):
            side,i = pending[task]
            groups[side][i] = task.result()
            print(f"L{side} wide-window repeat group {GROUPS[i]} verified",flush=True)
    timing = binary.parent/"execution-meta.json"
    if not timing.is_file():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":args.workers})+"\n")
    result = {"format":FORMAT,"source_digest":digest,"boundary":"periodic","beta":prior["beta"],
              **json.loads(timing.read_text()),"retained_per_native_chain_pair":KEPT,"burn_per_native_chain":1024,
              "paired_archive_groups":GROUPS,"frozen_cyclic_shifts":SHIFTS,
              "law":"Keep unconditioned archived zero-field SW graphs at each retained sweep, including sweeps with zero separated-window weight. On each independently generated original FK graph set Y=f_1+f_2+f_3+f_4, choose a cluster with chance proportional to its squared Y mass, then draw two independent Y-weighted sites there and sample uniform compatible edge parity. The marginal current weight is A_YY=sum_C m_Y(C)^2. Native SW and wide endpoints/parity have separate RNG seeds. Wide windows have their own independent normalization in the four-current reweighting.",
              "coincident_endpoints":"A coincident blue draw has its one-site path and is cut precisely when the shared mark belongs to the red root. A coincident red draw uses the actual source-marked odd component, including its isolated mark if it has no odd edge. The expected weighted marginal coincidence chance is sum_x Y(x)^2 / E[A_YY], which is tabulated next to the sampled value.",
              "repeat_and_error":"Each paired time slot uses the product of all four A_YY factors; the fourth current weight cancels in expectation. Test each red owner on the same two independently seeded blue graphs, then average orientations and owners. The matched leave-one jackknife has four disjoint original chain groups. Within-group shifts do not add independent groups.",
              "raw_binary_layout":{"dtype":"native-endian IEEE 754 binary64","columns":COLUMNS,"own_columns":OWN},
              "cases":[summarize(side,groups[side]) for side in SIZES]}
    dest = OUTPUT/"native-bypass-repeat-wide-result.json"
    pending = dest.with_suffix(".pending")
    pending.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    pending.replace(dest)


if __name__ == "__main__":
    main()
