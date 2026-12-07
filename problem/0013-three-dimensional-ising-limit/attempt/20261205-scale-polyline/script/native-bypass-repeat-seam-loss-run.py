# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Measure the clean-conditioned effect of residual root deletion on the three-seam cut graph."""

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
EQUISCALE=runpy.run_path(str(HERE/"native-bypass-repeat-equiscale-run.py"))
CLEAN=EQUISCALE["CLEAN"]
HOST=CLEAN["CAL"]["HOST"]
FORMAT="native-bypass-repeat-seam-loss/1"
RAW=OUTPUT/"raw/native-bypass-repeat-seam-loss"
SHIFTS,KEPT,REPORTS,WARM,SWEEPS=HOST["SHIFTS"],HOST["KEPT"],12,192,192
HEAD=("shift","draw","role","key","isolated_sites","incident_deleted_edges")
FIELDS=(*HEAD,*(f"{start}_{half}_{arm}" for start in ("hot","cold") for half in ("first","second") for arm in ("D","D_deleted")))


def build(old64):
    source=HERE/"native-bypass-repeat-seam-loss.cpp"
    archived=(OUTPUT/old64["raw"][0]["first_hits"]).parent
    includes={p.name:p.read_bytes() for p in sorted(archived.glob("*.inc"))}
    if len(includes)!=5:
        raise ValueError("expected the five frozen archived replay libraries")
    headers=("native-bypass-repeat-calibration-clean.hpp","native-bypass-repeat-calibration.hpp","native-bypass-repeat.cpp")
    digest=sha256(source.read_bytes()+b"".join(includes.values())+
                  b"".join((HERE/name).read_bytes() for name in headers)).hexdigest()[:16]
    folder=RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary=folder/"native-bypass-repeat-seam-loss"
    if not binary.exists():
        for name,data in includes.items():
            (folder/name).write_bytes(data)
        pending=binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",str(folder),"-I",str(HERE),
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def seed(group,purpose):
    return int.from_bytes(sha256(f"{FORMAT}:R16:L32:{group}:{purpose}".encode()).digest()[:8],"big")


def replay(binary,reference,clean,burn):
    group=reference["group"]
    if clean["group"]!=group:
        raise ValueError("frozen clean source and native replay groups differ")
    look=np.fromfile(OUTPUT/reference["first_hit"],dtype="=f8").reshape(-1,2+8*3)
    seam=np.fromfile(OUTPUT/clean["data"],dtype="=f8").reshape(-1,len(CLEAN["COLUMNS"]))
    if len(look)!=KEPT*len(SHIFTS) or not np.array_equal(seam[:,:2],look[:,:2]):
        raise ValueError("clean detector does not match archived first-cut weights")
    key=look[:,2:].reshape(-1,8,3)[...,0].astype(int)
    event=seam[:,2:].reshape(-1,8,len(CLEAN["FIELDS"]))
    first=event[...,CLEAN["FIELDS"].index("first_original")]
    eligible=event[...,CLEAN["FIELDS"].index("two_root_fixed")]>0
    if not np.array_equal(first,key<(32//2+1)*32**3) or np.any(eligible>first):
        raise ValueError("clean detector changed the original first-cut law")
    wide=look[:,0]*look[:,1]
    weight=wide[:,None]*eligible
    q_clean_numerator=weight.sum()/8
    q_numerator=(wide@first.mean(axis=1))
    admitted=weight[eligible]
    if len(admitted)<REPORTS:
        raise ValueError("insufficient clean support for the fixed physical plan")
    prob=weight.ravel()/weight.sum()
    chosen=np.random.default_rng(seed(group,"selection")).choice(len(prob),size=REPORTS,replace=True,p=prob)
    marks=[]
    for j,slot in enumerate(chosen):
        time,role=divmod(int(slot),8)
        s,i=divmod(time,KEPT)
        marks.append([SHIFTS[s],i,role,int(key[time,role]),seed(group,f"hot_{j}"),seed(group,f"cold_{j}")])
    stem=binary.parent/f"R16-L32-group{group[0]}-{group[1]}-r{REPORTS}"
    plan=stem.with_suffix(".plan")
    plan.write_text(f"{REPORTS} {WARM} {SWEEPS}\n"+"\n".join(" ".join(map(str,row)) for row in marks)+"\n")
    native,physical=stem.with_suffix(".own"),stem.with_suffix(".bin")
    if not (native.exists() and physical.exists()):
        n,p=(x.with_suffix(x.suffix+".pending") for x in (native,physical))
        args=(binary,*reference["native_SW_seeds"],*reference["new_shape_wide_endpoint_parity_seeds"],burn,plan,n,p)
        subprocess.run([str(x) for x in args],check=True)
        n.replace(native)
        p.replace(physical)
    if native.read_bytes()!=(OUTPUT/reference["native_mass"]).read_bytes():
        raise ValueError("cut-Hamiltonian replay changed the native source masses")
    moments=np.fromfile(physical,dtype="=f8").reshape(REPORTS,len(FIELDS))
    if not np.array_equal(moments[:,:4],np.asarray([x[:4] for x in marks])):
        raise ValueError("physical measurement slots differ from the frozen weighted plan")
    moments=moments[:,len(HEAD):].reshape(REPORTS,2,2,2)
    if not np.isfinite(moments).all() or (moments<=0).any():
        raise ValueError("non-finite or nonpositive physical variance estimates")
    V_H=np.fromfile(native,dtype="=f8").mean()
    manifest={"group":group,"source_slots":clean["data"],"original_first_hit":reference["first_hit"],
              "native_FK_masses":str(native.relative_to(OUTPUT)),"plan":str(plan.relative_to(OUTPUT)),
              "coupled_physical":str(physical.relative_to(OUTPUT)),"eligible_role_slots":int(eligible.sum()),
              "unique_drawn_role_slots":len(set(chosen)),"nominal_eligible_slot_ESS":float(admitted.sum()**2/(admitted@admitted)),
              "selected_probabilities":prob[chosen].tolist()}
    return np.array([wide.sum(),q_numerator,q_clean_numerator,V_H]),moments,manifest


def summarize(raw):
    source=np.asarray([a for a,_,_ in raw])
    moments=np.asarray([b.mean(axis=0) for _,b,_ in raw])
    ids=np.arange(len(raw))

    def point(keep):
        w,q,clean=source[keep,:3].sum(axis=0)
        V_H=source[keep,3].mean()
        arms=np.einsum("g,ghba->hba",source[keep,2]/clean,moments[keep])
        V_D,V_T=arms.mean(axis=(0,1))
        loss=arms[...,0]-arms[...,1]
        z=(clean/w)*(V_D-V_T)/V_H
        return {"q_H":q/w,"Q_clean":clean/w,"clean_fraction_of_first":clean/q,"V_H":V_H,
                "V_D":V_D,"V_D_T":V_T,"physical_variance_loss":V_D-V_T,"loss_over_V_H":(V_D-V_T)/V_H,
                "Z":z,"Z_over_q_H":z/(q/w),"raw_fourth_quantity":max(0,6*np.sqrt(3)*z/5)**(2/3)*V_H**2,
                "loss_cold_minus_hot":loss.mean(axis=1)[1]-loss.mean(axis=1)[0],
                "loss_second_half_minus_first_half":loss.mean(axis=0)[1]-loss.mean(axis=0)[0]}

    center=point(ids>=0)
    errors=np.sqrt((len(raw)-1)*np.array([list(point(ids!=i).values()) for i in ids]).var(axis=0))
    return {k:{"value":float(v),"group_se":float(e)} for (k,v),e in zip(center.items(),errors,strict=True)}


def main():
    read=EQUISCALE["read_report"]
    old64,host,clean,wide=(read(tag) for tag in ("calibration-L64","host","calibration-clean","wide"))
    binary,digest=build(old64)
    refs=host["L32"]["raw"]
    matched=next(c["raw"] for c in clean["cases"] if c["L"]==32)
    raw=[None]*len(refs)
    start=monotonic()
    with ThreadPoolExecutor(max_workers=2) as workers:
        jobs={workers.submit(replay,binary,ref,hit,wide["burn_per_native_chain"]):i
              for i,(ref,hit) in enumerate(zip(refs,matched,strict=True))}
        for job in as_completed(jobs):
            i=jobs[job]
            raw[i]=job.result()
            print(f"R16 L32 cut-Hamiltonian physical group {i:02d} verified",flush=True)
    timing=binary.parent/"execution-meta.json"
    if not timing.exists():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":2})+"\n")
    report={"format":FORMAT,"source_digest":digest,"R":16,"L":32,"m":1,"beta":wide["beta"],
            **json.loads(timing.read_text()),"reports_per_group":REPORTS,"thermalization_per_start":WARM,
            "measurements_per_start":SWEEPS,"independent_original_groups":len(refs),"column_order":FIELDS,
            "selection":"Select with replacement, within each group, from unbiased periodic source weight conditioned on a successful first-blue cut by the full red marked odd root and both marked odd roots avoiding all three fixed seams. Exclude pairs with coincident endpoints. No third current enters this selection. Cyclic shifts and role slots share original group dependencies.",
            "physical":"Remove only the three predetermined wrap seams to form D. On each original report, preserve all spins and disconnect bonds incident to T, the full red root outside the unit periodic neighborhood of its first-blue contacts up to the first successful radius. Run paired zero-field SW sharing the edge and recoloring randomness under D and D with deleted bonds. Measure variance by FK cluster masses. Average over hot/cold starts and two retained halves.",
            "normalization":"Recompute q_H, Q_clean, V_H and the clean-conditioned physical variance difference on each delete-one independent group replicate. Z=Q_clean*(V_D-V_D_T)/V_H. The raw fourth quantity is a finite MC plug-in for (6 sqrt(3) Z/5)^(2/3) V_H^2. The direct SW calibration has finite-chain error and does not give a strict statistical confidence bound.",
            "source_group_columns":["W","W_first","W_clean_first","V_H"],
            "source_group_totals":[x[0].tolist() for x in raw],"raw":[x[-1] for x in raw],"estimates":summarize(raw)}
    destination=OUTPUT/"native-bypass-repeat-seam-loss-result.json"
    pending=destination.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(destination)


if __name__=="__main__":
    main()
