# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Pilot a single-worker streaming L128 continuation of the original exact root-overlap probe."""

from hashlib import sha256
import json
from pathlib import Path
import re
import resource
import subprocess
from time import monotonic

import numpy as np


HERE=Path(__file__).resolve().parent
OUTPUT=HERE.parent/"output"
RAW=OUTPUT/"raw/native-root-overlap-L128"
PREVIOUS=OUTPUT/"native-root-overlap-result.json"
SOFT=OUTPUT/"native-bypass-repeat-soft-seam-result.json"
DESTINATION=OUTPUT/"native-root-overlap-L128-result.json"
FORMAT="native-root-overlap-L128/1"
BURN,KEPT,RECOLORS,GROUPS=256,96,3,4
SHIFTS=(0,7)
BUDGET_SECONDS=720
PILOT_SECONDS=180
MEMORY_BYTES=4*1024**3
ROLES=np.array([(a,b) for a in range(3) for b in range(3) if a!=b])
THIRD=3-ROLES.sum(axis=1)
MARKS=("sampled_full","direct","multiple","integrated_full","exterior","incident_end","exterior_direct","exterior_multiple","one_red_site")
HEAD=("chronological_slot","lag","mass_0","mass_1","mass_2")


def build(soft):
    source=HERE/"native-root-overlap-L128.cpp"
    archive=(OUTPUT/soft["cases"][0]["raw"][0]["cross_sources"]).parent
    includes={p.name:p.read_bytes() for p in sorted(archive.glob("*.inc"))}
    if len(includes)!=5:
        raise ValueError("expected the five archived SW and parity libraries")
    for name in ("native-bypass-wide-root-fk","native-root-overlap"):
        body,marker,_=(HERE/f"{name}.cpp").read_text().partition("\nint main(")
        if not marker:
            raise ValueError(f"could not reuse the original {name} library")
        includes[f"{name}-lib.inc"]=(body+"\n").encode()
    headers=("native-bypass-repeat-soft-seam.cpp","native-bypass-repeat-calibration-clean.hpp",
             "native-bypass-repeat-calibration.hpp","native-bypass-repeat.cpp")
    digest=sha256(source.read_bytes()+b"".join(includes.values())+
                  b"".join((HERE/name).read_bytes() for name in headers)).hexdigest()[:16]
    folder=RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary=folder/"native-root-overlap-L128"
    if not binary.exists():
        for name,value in includes.items():
            (folder/name).write_bytes(value)
        pending=binary.with_suffix(".pending")
        args=("c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",folder,"-I",HERE,source,"-o",pending)
        subprocess.run([str(x) for x in args],check=True)
        pending.replace(binary)
    return binary,digest


def seed(group,role):
    return int.from_bytes(sha256(f"{FORMAT}:L128:R64:{group}:{role}".encode()).digest()[:8],"big")


def physical_memory_estimate():
    answer=subprocess.run(["memory_pressure","-Q"],text=True,capture_output=True,check=True).stdout
    size=re.search(r"system has (\d+)\s*(?:bytes|\()",answer)
    free=re.search(r"memory free percentage: (\d+)%",answer)
    if not size or not free:
        raise RuntimeError("cannot verify the required available physical memory")
    return int(size[1])*int(free[1])/100


def launch(command,allow_seconds):
    begin=monotonic()
    minimum=physical_memory_estimate()
    if minimum<MEMORY_BYTES:
        raise RuntimeError("available physical memory already below 4 GiB")
    with subprocess.Popen([str(x) for x in command]) as process:
        try:
            while True:
                remaining=allow_seconds-(monotonic()-begin)
                if remaining<=0:
                    raise TimeoutError("the bounded single-group wall-clock allowance expired")
                try:
                    status=process.wait(timeout=min(8,remaining))
                    break
                except subprocess.TimeoutExpired:
                    minimum=min(minimum,physical_memory_estimate())
                    if minimum<MEMORY_BYTES:
                        raise RuntimeError("available physical memory dropped below 4 GiB")
        except BaseException:
            process.terminate()
            try:
                process.wait(timeout=4)
            except subprocess.TimeoutExpired:
                process.kill()
            raise
    if status!=0:
        raise RuntimeError(f"the original streaming overlap process exited with code {status}")
    return {"elapsed_seconds":monotonic()-begin,"minimum_estimated_available_physical_GiB":minimum/1024**3,
            "maximum_child_RSS_GiB_so_far":resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1024**3}


def read_group(binary,group,seconds):
    names=(*(f"SW{i}" for i in range(3)),*(f"wide{i}" for i in range(3)),"recolor")
    seeds={name:seed(group,name) for name in names}
    stem=binary.parent/f"R64-L128-g{group:02d}-b{BURN}-n{KEPT}-c{RECOLORS}"
    raw,diag,meta=(stem.with_suffix(ext) for ext in (".bin",".audit",".json"))
    if not (raw.is_file() and diag.is_file() and meta.is_file()):
        tmp=raw.with_suffix(".bin.pending")
        dtmp=diag.with_suffix(".audit.pending")
        timing=launch((binary,BURN,KEPT,RECOLORS,*seeds.values(),tmp,dtmp),seconds)
        tmp.replace(raw)
        dtmp.replace(diag)
        meta.write_text(json.dumps(timing)+"\n")
    timing=json.loads(meta.read_text())
    row=np.fromfile(raw,dtype="=f8").reshape(KEPT,len(SHIFTS),-1)
    if not np.all(row[...,0]==np.arange(KEPT)[:,None]) or not np.all(row[...,1]==np.array(SHIFTS)):
        raise ValueError("L128 streaming clock or lag order changed")
    trial=row[...,len(HEAD):].reshape(KEPT,len(SHIFTS),len(ROLES),2+2*len(MARKS))
    first=trial[...,0]
    signed=trial[...,1]
    score=trial[...,2:2+len(MARKS)]
    vari=trial[...,2+len(MARKS):]
    sampled,direct,multi,full,ext,ends,ext_dir,ext_multi,one=score.transpose(3,0,1,2)
    if (not np.isfinite(row).all() or np.any(row[...,2:5]<=0) or np.any(trial[first==0]!=0) or np.any(score<0)
            or np.any(vari<0) or np.any(one>ext_dir+2e-12) or not np.allclose(full,ext+ends,atol=2e-12)
            or not np.allclose(sampled,direct+multi,atol=2e-12) or not np.allclose(ext,ext_dir+ext_multi,atol=2e-12)):
        raise ValueError("streamed overlap violates the original kernel partitions or first-hit gate")
    m=row[...,2:5]
    pair=m[...,ROLES].prod(axis=-1)
    third=m[...,THIRD]
    triple=pair*third
    norm=triple*first
    audit=np.fromfile(diag,dtype="=f8").reshape(-1,4)
    kept=audit[audit[:,0]==1,3].reshape(KEPT,3)
    if not np.array_equal(kept,m[:,0,:]):
        raise ValueError("the diagnostic SW magnet clock differs from the aligned FK source frames")
    burning=audit[audit[:,0]==0].reshape(-1,3,4)

    def totals(range_):
        x=np.asarray(pair[range_])
        return {"source_mass":float(triple[range_].sum()),"first_mass":float(norm[range_].sum()),
                "pair_first_mass":float((x*first[range_]).sum()),"ordinary_V":float(kept[range_].mean()),
                "signed_full":float((x*signed[range_]).sum()),"hard_exact_overlap":float((x*full[range_]).sum()),
                "exterior":float((x*ext[range_]).sum()),"one_red_site":float((x*one[range_]).sum())}

    support={}
    weights={"first":norm,"exterior":pair*ext,"one_red_site":pair*one,"integrated_full":pair*full}
    for k,x in weights.items():
        y=x.sum(axis=(1,2))
        mass=y.sum()
        support[k]={"positive_roles":int(np.count_nonzero(x)),"positive_chronological_slots":int(np.count_nonzero(y)),
                    "magnetic_weight":float(mass),"squared_time_slot_weights":float(y@y),"largest_slot_weight":float(y.max()),
                    "nominal_chronological_ESS":float(mass*mass/(y@y)) if mass else None,
                    "largest_slot_share":float(y.max()/mass) if mass else None}
    return {"group":group,**timing,"seeds":seeds,"raw_scores":str(raw.relative_to(OUTPUT)),"raw_thermal_audit":str(diag.relative_to(OUTPUT)),
            "totals":totals(slice(None)),"first_half":totals(slice(None,KEPT//2)),"second_half":totals(slice(KEPT//2,None)),
            "burn_V_per_chain":[{"sweep":int(x[0,2]),"V":x[:,3].tolist()} for x in burning],
            "retained_V_first_half_per_chain":kept[:KEPT//2].mean(axis=0).tolist(),
            "retained_V_second_half_per_chain":kept[KEPT//2:].mean(axis=0).tolist(),
            "support":support}


def summarize(groups):
    def estimate(rows,section):
        a=[x[section] for x in rows]
        f=sum(x["first_mass"] for x in a)
        q=sum(x["source_mass"] for x in a)
        p=sum(x["pair_first_mass"] for x in a)
        return {"first_cut_rate":f/q,"source_triple_mass_per_role":q/(len(a)*len(SHIFTS)*len(ROLES)*(KEPT if section=="totals" else KEPT//2)),
                "same_first_third_V":f/p,"ordinary_V":float(np.mean([x["ordinary_V"] for x in a])),
                **{k:sum(x[k] for x in a)/f for k in ("signed_full","hard_exact_overlap","exterior","one_red_site")}}

    def point(rows):
        center=estimate(rows,"totals")
        a=estimate(rows,"first_half")
        b=estimate(rows,"second_half")
        return {**center,**{f"{k}_second_half_minus_first":b[k]-a[k] for k in center}}

    center=point(groups)
    replicas=[point([x for j,x in enumerate(groups) if i!=j]) for i in range(len(groups))] if len(groups)>1 else []
    ses=np.sqrt((len(groups)-1)*np.array([list(x.values()) for x in replicas]).var(axis=0)) if replicas else [None]*len(center)
    estimates={k:{"value":float(v),"group_se":float(e) if e is not None else None}
               for (k,v),e in zip(center.items(),ses,strict=True)}
    support={}
    for k in groups[0]["support"]:
        vals=[x["support"][k] for x in groups]
        w=sum(x["magnetic_weight"] for x in vals)
        w2=sum(x["squared_time_slot_weights"] for x in vals)
        support[k]={"positive_roles":sum(x["positive_roles"] for x in vals),
                    "positive_chronological_slots":sum(x["positive_chronological_slots"] for x in vals),
                    "nominal_chronological_weight_ESS":w*w/w2 if w2 else None,
                    "largest_slot_weight_share":max(x["largest_slot_weight"] for x in vals)/w if w else None}
    return {"estimates":estimates,"support":support,"raw":groups}


def main():
    soft=json.loads(SOFT.read_text())
    prev=json.loads(PREVIOUS.read_text())
    old=next(c for c in prev["cases"] if c["L"]==64)["estimates"]["one_red_site"]
    binary,digest=build(soft)
    start=monotonic()
    result={"format":FORMAT,"source_digest":digest,"R":64,"L":128,"bulk_beta":soft["bulk_beta"],"seam_J":128**(-.75),
            "workers":1,"archived_L64_comparison":old,"old_overlap_reference":str(PREVIOUS.relative_to(OUTPUT)),
            "archive_audit":"Existing L128 interior-window two-point files have ordinary periodic or free boundaries and smaller effective windows. No archived original SW seed for R64/L128 with these four windows and all three J_L weak seams was found. Generate independent new original triplets only for this size.",
            "burn_per_chain":BURN,"kept_per_chain":KEPT,"warm_retained_history_for_lag":2*max(SHIFTS),
            "recolors_per_first_hit":RECOLORS,"physical_snapshot_ring_sizes":[1,8,15],"stream_offsets":[[0,0,0],[0,7,14]],
            "criterion":{"wall_budget_seconds":BUDGET_SECONDS,"pilot_wall_seconds":PILOT_SECONDS,"minimum_physical_GiB":4,
                         "minimum_pilot_one_red_site_ESS":3,"minimum_pilot_exterior_ESS":5,"maximum_pilot_one_site_slot_share":0.60},
            "method":"Use the original full weak-seam SW kernel and uniform source parity, with independent seeds. Feed the identical native-root-overlap exterior and same-red-site path definitions. Recolor the complete hard-red-FK restriction and independent original third blue FK; retain physical non-tree bonds. Score twice the chosen time alignment using the same red and first-blue law, exiting with their original triple magnetic weight as normalizer. Each chronological time slot combines both alignments for nominal support. Groups remain independent under duplication of roles and lags.",
            "thermal_limit":"All three chains start from independent random spins, with shorter burn than the archived L64 chain plan. Retained-half contrasts and the four burn-time FK variances diagnose possible finite-chain drift. The resulting comparisons are finite-size point and group-jackknife estimates.",
            "raw_layout":{"heads":HEAD,"roles":ROLES.tolist(),"per_role":["first","signed_full",*MARKS,*[f"{x}_recolor_mean_variance" for x in MARKS]],
                          "diagnostic":["phase_burn0_retained1","chain","sweep_or_slot","FK_V"]}}
    plans=[]

    def write(status,reason=None):
        report={**result,"status":status,"campaign_seconds":monotonic()-start}
        if reason: report["reason"]=reason
        if plans:
            report.update(summarize(plans))
        if len(plans)==GROUPS:
            current=report["estimates"]["one_red_site"]
            report["one_red_site_minus_independent_archived_L64"]={
                "value":current["value"]-old["value"],"independent_group_se":float(np.hypot(current["group_se"],old["group_se"]))}
        tmp=DESTINATION.with_suffix(".pending")
        tmp.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
        tmp.replace(DESTINATION)

    for i in range(GROUPS):
        allowance=PILOT_SECONDS if i==0 else min(200,BUDGET_SECONDS-(monotonic()-start))
        try:
            plans.append(read_group(binary,i,allowance))
        except (RuntimeError,TimeoutError) as error:
            write("stopped",str(error))
            print(str(error),flush=True)
            return
        group=plans[-1]
        one=group["support"]["one_red_site"]
        ext=group["support"]["exterior"]
        print(f"L128 group {i:02d} {group['elapsed_seconds']:.1f}s, one-site ESS={one['nominal_chronological_ESS']}, "
              f"exterior ESS={ext['nominal_chronological_ESS']}, free minimum={group['minimum_estimated_available_physical_GiB']:.1f} GiB",flush=True)
        if i==0:
            enough=(one["nominal_chronological_ESS"] or 0)>=3 and (ext["nominal_chronological_ESS"] or 0)>=5
            enough &= (one["largest_slot_share"] or 1)<=0.60
            if not enough or GROUPS*group["elapsed_seconds"]>BUDGET_SECONDS:
                write("pilot_only","The frozen pilot exceeded the time projection or did not provide adequate nominal magnetic support.")
                return
        write("complete" if i+1==GROUPS else "running")


if __name__=="__main__":
    main()
