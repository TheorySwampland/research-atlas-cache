# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Use the full-root two-current read as a control for the frozen H64 physical experiment."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
from time import monotonic

import numpy as np


HERE=Path(__file__).resolve().parent
OUTPUT=HERE.parent/"output"
RAW=OUTPUT/"raw/native-bypass-repeat-calibration-64-control"
REFERENCE=runpy.run_path(str(HERE/"native-bypass-repeat-calibration-64-run.py"))
TRIAL_FIELDS,ROLES,SHIFTS=(REFERENCE[k] for k in ("TRIAL_FIELDS","ROLES","SHIFTS"))
FORMAT="native-bypass-repeat-calibration-64-control/1"
HALF_TRIGGER,EXTRA_RETAINED=0.02,256
HEAD=(*REFERENCE["PHYSICAL_FIELDS"][:8],"full_root_isolated_sites","full_root_deleted_edges")
FIELDS=(*HEAD,*(f"{start}_{half}_{arm}" for start in ("hot","cold") for half in ("first","second") for arm in ("full","full_far")))


def build(old):
    source=HERE/"native-bypass-repeat-calibration-64-control.cpp"
    archived=(OUTPUT/old["raw"][0]["first_hits"]).parent
    includes={p.name:p.read_bytes() for p in sorted(archived.glob("*.inc"))}
    if len(includes)!=5:
        raise ValueError("expected the archived H64 source libraries")
    headers=("native-bypass-repeat-calibration-clean.hpp","native-bypass-repeat-calibration.hpp","native-bypass-repeat.cpp")
    digest=sha256(source.read_bytes()+b"".join(includes.values())+
                  b"".join((HERE/name).read_bytes() for name in headers)).hexdigest()[:16]
    folder=RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary=folder/"native-bypass-repeat-calibration-64-control"
    if not binary.exists():
        for name,data in includes.items():
            (folder/name).write_bytes(data)
        pending=binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(folder),"-I",str(HERE),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def run_cached(destination,*command):
    if not destination.exists():
        pending=destination.with_suffix(destination.suffix+".pending")
        subprocess.run([str(x) for x in (*command,pending)],check=True)
        pending.replace(destination)


def replay(binary,old,row,retained):
    group=row["group"]
    stem=binary.parent/f"R16-L64-group{group:02d}"
    seeds=row["seeds"]
    count,burn,kept=(old[k] for k in ("physical_reports_per_group","burn_per_SW_chain","kept_per_SW_chain"))
    warm=old["physical_burn_per_start"]
    physical=OUTPUT/row["physical_SW"]
    native=OUTPUT/row["unconditioned_native_reflection"]
    frozen=stem.with_suffix(".frozen")
    run_cached(frozen,binary,"freeze",*(seeds[f"SW{k}"] for k in range(3)),*(seeds[f"wide{k}"] for k in range(3)),
               burn,kept,count,native,physical)
    measured=stem.with_name(stem.name+f"-warm{warm}-kept{retained}.bin")
    run_cached(measured,binary,"measure",seeds["SW calibration"],count,warm,retained,frozen)
    original=np.fromfile(physical,dtype="=f8").reshape(count,len(REFERENCE["PHYSICAL_FIELDS"]))
    paired=np.fromfile(measured,dtype="=f8").reshape(count,len(FIELDS))
    if (not np.array_equal(paired[:,:8],original[:,:8]) or np.any(paired[:,8:10]<paired[:,5:7])
            or not np.array_equal(original[:,:8],np.asarray(row["frozen_slots_and_probabilities"]))):
        raise ValueError("physical control failed to match the archived first-cut report")
    prior=original[:,8:].reshape(count,2,2,2)
    variances=paired[:,len(HEAD):].reshape(count,2,2,2)
    old_T=variances[...,1]
    max_delta=float(np.max(np.abs(old_T-prior[...,1])))
    if retained==old["physical_retained_per_start"] and max_delta!=0:
        raise ValueError("the temperatures/start/half moments for the original continuation graph changed")
    if not np.isfinite(variances).all() or np.any(variances<=0):
        raise ValueError("nonpositive or nonfinite measured FK variance")
    same=paired[:,6]==paired[:,9]
    if not np.array_equal(variances[same,...,0],variances[same,...,1]):
        raise ValueError("identical edge-deletion counts for nested graphs should share the exact same variance")
    raw=(np.fromfile(OUTPUT/row["first_hits"],dtype="=f8")
         .reshape(len(SHIFTS),kept,1+len(TRIAL_FIELDS)*len(ROLES)))
    role=raw[...,1:].reshape(len(SHIFTS),kept,len(ROLES),len(TRIAL_FIELDS))
    w=raw[...,0]
    first=w*role[...,0].mean(axis=-1)
    exact=w*role[...,1].mean(axis=-1)
    for r in original:
        shift,draw,red,blue=map(int,r[:4])
        slot=SHIFTS.index(shift)
        j=ROLES.index((red,blue))
        if role[slot,draw,j,0]!=1 or not np.isclose(r[7],w[slot,draw]/(len(ROLES)*first.sum()),atol=0,rtol=2e-12):
            raise ValueError("original sample is outside the first-blue weight stratum")
    v=np.fromfile(native,dtype="=f8").reshape(3,kept,4)[...,0].mean()
    meta={"group":group,"archived_first_hits":row["first_hits"],"archived_native":row["unconditioned_native_reflection"],
          "archived_old_physical":row["physical_SW"],"full_far_max_abs_diff_from_archived_128_96":max_delta,
          "physical_slots":paired[:,:len(HEAD)].tolist(),"frozen":str(frozen.relative_to(OUTPUT)),
          "paired":str(measured.relative_to(OUTPUT))}
    return np.array([w.sum(),first.sum(),exact.sum(),v]),prior,variances,meta


def summarize(results):
    exposure=np.array([r[0] for r in results])
    original=np.array([r[1].mean(axis=0) for r in results])
    pair=np.array([r[2].mean(axis=0) for r in results])
    groups=np.arange(len(results))

    def point(keep):
        den,q,full=exposure[keep,:3].sum(axis=0)
        V_H=exposure[keep,3].mean()
        share=exposure[keep,1]/q
        p=np.einsum("g,ghba->hba",share,pair[keep])
        direct=np.einsum("g,ghba->a",share,original[keep])/4
        difference=p[...,1]-p[...,0]
        delta=difference.mean()/V_H
        a_full=full/q
        a_control=a_full-delta
        direct_old=1-direct[1]/direct[0]
        return {"q_first_cut":q/den,"V_H":V_H,"a_full_exact":a_full,"V_S_SW":p[...,0].mean(),
                "V_T_SW":p[...,1].mean(),"V_T_minus_V_S":difference.mean(),"paired_loss_difference":delta,
                "a_control_a_full_minus_paired_loss_difference":a_control,"old_direct_loss":direct_old,
                "a_control_minus_old_direct":a_control-direct_old,
                "direct_H_normalized_full_SW_loss":1-p[...,0].mean()/V_H,
                "direct_H_normalized_far_SW_loss":1-p[...,1].mean()/V_H,
                "a_control_cold_minus_hot":-(difference[1].mean()-difference[0].mean())/V_H,
                "a_control_second_half_minus_first_half":-(difference[:,1].mean()-difference[:,0].mean())/V_H}

    center=point(groups>=0)
    deletes=np.array([list(point(groups!=i).values()) for i in groups])
    err=np.sqrt((len(results)-1)*deletes.var(axis=0))
    return {"estimates":{k:{"value":float(v),"group_se":float(s)} for (k,v),s in zip(center.items(),err,strict=True)},
            "four_group_sums_and_variances":exposure.tolist(),"raw":[r[-1] for r in results]}


def main():
    reference=OUTPUT/"native-bypass-repeat-calibration-L64-result.json"
    old=json.loads(reference.read_text())
    binary,digest=build(old)
    begin=monotonic()
    retained=old["physical_retained_per_start"]

    def run(kept):
        result=[None]*len(old["raw"])
        with ThreadPoolExecutor(max_workers=2) as workers:
            jobs={workers.submit(replay,binary,old,row,kept):i for i,row in enumerate(old["raw"])}
            for job in as_completed(jobs):
                i=jobs[job]
                result[i]=job.result()
                print(f"R16 L64 control group {i:02d}, retained {kept} verified",flush=True)
        return summarize(result)

    initial=run(retained)
    initial["retained_per_start"]=retained
    half=initial["estimates"]["a_control_second_half_minus_first_half"]["value"]
    print(f"Original retained half contrast for the control = {half:+.6f}",flush=True)
    extension=None
    if abs(half)>HALF_TRIGGER:
        extension=run(retained+EXTRA_RETAINED)
        extension["retained_per_start"]=retained+EXTRA_RETAINED
    timing=binary.parent/"execution-meta.json"
    if not timing.exists():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-begin,"workers":2})+"\n")
    report={"format":FORMAT,"source_digest":digest,"R":16,"L":64,"m":1,"beta":old["beta"],"boundary":"periodic",
            **json.loads(timing.read_text()),"original_reference":str(reference.relative_to(OUTPUT)),
            "original_source_digest":old["source_digest"],"physical_reports":12,"independent_groups":len(old["raw"]),
            "physical_initial_burn_per_start":old["physical_burn_per_start"],
            "column_order":FIELDS,"source_group_columns":["W","W_first","W_first_and_exact_full_root","V_H"],
            "selection":"Exactly replay the original twelve first-cut reports and full/far edge deletions, without replacement of any report or change to its old selection probability. Keep all spins including deleted-incident isolated sites. Use the original hot/cold seeds and common SW edge and recoloring randomness. Check the continued deletion moments at the old 128/96 schedule against the original archived moments report by report and half by half.",
            "control":"Compute a_full from all original first hits and the independent full two-current exact read. Take the expectation of the paired difference V_T-V_S over the original conditional first-hit law, using the group source first-hit masses for weighting. Divide by V_H estimated from the unconditioned FK sweeps. The control estimate for a_T is a_full minus this normalized difference. Recompute every factor on each independent-group deletion. The result is a finite Monte Carlo estimate with four original groups and twelve physical reports.",
            "extension_rule":f"If the absolute second-half minus first-half contrast in the initial control exceeds {HALF_TRIGGER}, use the same reports, burn and seeds with another {EXTRA_RETAINED} retained sweeps per start in one extension.",
            "initial":initial,"extension":extension,"estimates":(extension or initial)["estimates"]}
    destination=OUTPUT/"native-bypass-repeat-calibration-64-control-result.json"
    pending=destination.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(destination)


if __name__=="__main__":
    main()
