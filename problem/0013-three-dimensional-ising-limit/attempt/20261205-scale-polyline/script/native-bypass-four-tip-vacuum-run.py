# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Measure the full reached-graph four-source switching witness with a fresh vacuum parity."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import monotonic

import numpy as np


HERE=Path(__file__).resolve().parent
OUTPUT=HERE.parent/"output"
RAW=OUTPUT/"raw/native-bypass-four-tip-vacuum"
FORMAT="native-bypass-four-tip-vacuum/1"
ARCHIVE=OUTPUT/"native-bypass-four-tip-result.json"
SIZES=(16,32)
REPORTS,WARM,KEPT=12,128,64
STATES=("initial","fixed_R_over_4","fixed_collision","closest_R_over_4","closest_collision")
HEAD=("chain","draw","F","endpoint0","endpoint1","endpoint2","endpoint3","fixed_R_over_4_queries",
      "fixed_queries","fixed_terminal_odd","closest_R_over_4_queries","closest_queries","closest_terminal_odd")
COLUMNS=(*HEAD,*(f"{start}_{half}_{stage}" for start in ("hot","cold") for half in ("first","second") for stage in STATES))
WICK=((0,5),(1,4),(2,3))


def build(archive):
    source=HERE/"native-bypass-four-tip-vacuum.cpp"
    cached=(OUTPUT/archive["cases"][0]["raw"][0]["chains"][0]["data"]).parent
    includes={x.name:x.read_bytes() for x in sorted(cached.glob("*.inc"))}
    if len(includes)!=5:
        raise ValueError("the five archived FK and parity libraries are required")
    dependencies=("native-bypass-four-tip.cpp","native-bypass-repeat-soft-seam.cpp","native-bypass-repeat-calibration-clean.hpp",
                  "native-bypass-repeat-calibration.hpp","native-bypass-repeat.cpp")
    digest=sha256(source.read_bytes()+b"".join(includes.values())+
                  b"".join((HERE/name).read_bytes() for name in dependencies)).hexdigest()[:16]
    folder=RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary=folder/"native-bypass-four-tip-vacuum"
    if not binary.exists():
        for name,value in includes.items():
            (folder/name).write_bytes(value)
        pending=binary.with_suffix(".pending")
        args=("c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",folder,"-I",HERE,source,"-o",pending)
        subprocess.run([str(x) for x in args],check=True)
        pending.replace(binary)
    return binary,digest


def seed(L,i,role):
    return int.from_bytes(sha256(f"{FORMAT}:R{L//2}:L{L}:g{i}:{role}".encode()).digest()[:8],"big")


def redeal(binary,archive,L,group):
    i=group["group"]
    n,burn=archive["retained_per_chain"],archive["burn_per_chain"]
    columns=archive["raw_columns"]
    rows=np.concatenate([np.fromfile(OUTPUT/row["data"],dtype="=f8").reshape(n,len(columns)) for row in group["chains"]])
    weighs=rows[:,0]
    w=weighs.sum()
    if w<=0:
        raise ValueError("a prespecified source group has no magnetic mass")
    p=weighs/w
    selection=np.random.default_rng(seed(L,i,"selection")).choice(len(rows),size=REPORTS,replace=True,p=p)
    indices=[divmod(int(s),n) for s in selection]
    stem=binary.parent/f"R{L//2}-L{L}-group{i:02d}-r{REPORTS}-b{WARM}-n{KEPT}"
    plan,measured=stem.with_suffix(".txt"),stem.with_suffix(".bin")
    initials=(seed(L,i,"unconditioned_hot"),seed(L,i,"unconditioned_cold"))
    seeds=[[row["SW"],*(row["fresh_seeds"][k] for k in ("four_endpoints","four_parity","independent_shared_sprinkle"))]
           for row in group["chains"]]
    start=monotonic()
    if not measured.exists():
        plan.write_text(f"{REPORTS}\n"+"\n".join(f"{a} {b} {seed(L,i,f'hot{j}')} {seed(L,i,f'cold{j}')}"
                        for j,(a,b) in enumerate(indices))+"\n")
        pending=measured.with_suffix(".bin.pending")
        args=(binary,L,L//2,burn,WARM,KEPT,*initials,*[x for row in seeds for x in row],plan,pending)
        subprocess.run([str(x) for x in args],check=True)
        pending.replace(measured)
    outcome=np.fromfile(measured,dtype="=f8").reshape(REPORTS,len(COLUMNS))
    expected=np.column_stack((indices,rows[selection][:,[columns.index(k) for k in HEAD[2:]]]))
    if not np.array_equal(outcome[:,:len(HEAD)],expected):
        raise ValueError("selected true four-source endpoints or stage readouts changed on replay")
    observations=outcome[:,len(HEAD):].reshape(REPORTS,2,2,len(STATES))
    if not np.isfinite(observations).all() or np.any((observations<0)|(observations>1)):
        raise ValueError("nonphysical conditional vacuum probability")
    for policy in ("fixed","closest"):
        for step,col in (("R_over_4","R_over_4_all_four_odd"),("collision","terminal_odd")):
            hit=rows[selection,columns.index(f"{policy}_{col}")]>0
            if not np.all(observations[hit,...,STATES.index(f"{policy}_{step}")]==1):
                raise ValueError("vacuum completion failed to retain an exact odd-graph witness")
    original_positive=np.count_nonzero(weighs)
    ess=float(w*w/(weighs@weighs))
    metadata={"group":i,"replayed_source_rows":[row["data"] for row in group["chains"]],
              "unconditioned_vacuum_seeds":initials,"plan":str(plan.relative_to(OUTPUT)),
              "conditional_vacuum_counts":str(measured.relative_to(OUTPUT)),"seconds":monotonic()-start,
              "selected_probabilities":p[selection].tolist(),"selection_seed":seed(L,i,"selection"),
              "unique_report_slots":len(set(selection)),"positive_F_frames":int(original_positive),"F_weight_ESS":ess}
    return w,weighs@weighs,rows[:,1:7].mean(axis=0),len(rows),observations,metadata


def summarize(grouped):
    ids=np.arange(len(grouped))
    total=np.array([g[0] for g in grouped])
    square=np.array([g[1] for g in grouped])
    G=np.array([g[2] for g in grouped])
    n=np.array([g[3] for g in grouped])
    observations=np.array([g[4] for g in grouped])
    by_group=observations.mean(axis=1)

    def point(keep):
        g=G[keep]
        h=total[keep]
        mass=h.sum()
        S=2*np.einsum("g,ghbs->hbs",h/mass,by_group[keep])
        full=S.mean(axis=(0,1))
        F=mass/n[keep].sum()
        wick=sum((g[:,i].sum()*g[:,j].sum()-g[:,i]@g[:,j])/(len(g)*(len(g)-1)) for i,j in WICK)
        t={"F":F,"initial_K_over_F_independent_Wick":(wick-F)/F,
           **{f"E_K_over_F_{name}":p for name,p in zip(STATES,full,strict=True)}}
        t["initial_vacuum_minus_Wick"]=full[0]-t["initial_K_over_F_independent_Wick"]
        for j,name in enumerate(STATES):
            t[f"{name}_cold_minus_hot"]=S[1,:,j].mean()-S[0,:,j].mean()
            t[f"{name}_second_half_minus_first"]=S[:,1,j].mean()-S[:,0,j].mean()
        for p,j in (("fixed",1),("closest",3)):
            stages={"paid_through_R_over_4":S[...,0]-S[...,j],"paid_R_over_4_through_collision":S[...,j]-S[...,j+1],
                    "paid_through_collision":S[...,0]-S[...,j+1]}
            for name,delta in stages.items():
                t[f"{p}_{name}"]=delta.mean()
                t[f"{p}_{name}_cold_minus_hot"]=delta[1].mean()-delta[0].mean()
                t[f"{p}_{name}_second_half_minus_first"]=delta[:,1].mean()-delta[:,0].mean()
        t["closest_minus_fixed_R_over_4"]=full[3]-full[1]
        t["closest_minus_fixed_collision"]=full[4]-full[2]
        return t

    current=point(ids>=0)
    replicas=np.array([list(point(ids!=i).values()) for i in ids])
    errors=np.sqrt((len(ids)-1)*replicas.var(axis=0))
    result={k:{"value":float(v),"group_se":float(e)} for (k,v),e in zip(current.items(),errors,strict=True)}
    observed_hit_counts=dict(zip(STATES,np.rint(observations.sum(axis=(0,1,2,3))*(KEPT/2)).astype(int).tolist(),strict=True))
    return {"estimates":result,"non_independent_vacuum_hit_counts":observed_hit_counts,
            "total_eligible_source_frame_ESS":float(total.sum()**2/square.sum()),"raw":[row[-1] for row in grouped]}


def main():
    archive=json.loads(ARCHIVE.read_text())
    binary,digest=build(archive)
    outputs={L:[None]*archive["original_groups"] for L in SIZES}
    start=monotonic()
    with ThreadPoolExecutor(max_workers=2) as workers:
        jobs={workers.submit(redeal,binary,archive,c["L"],r):(c["L"],r["group"]) for c in archive["cases"]
              if c["L"] in SIZES for r in c["raw"]}
        for task in as_completed(jobs):
            L,i=jobs[task]
            outputs[L][i]=task.result()
            print(f"R{L//2} L{L} group {i:02d} vacuum read and native reports verified",flush=True)
            if all(x is not None for x in outputs[L]):
                v=summarize(outputs[L])["estimates"]
                print(f"R{L//2} L{L} 2P: "+" ".join(f"{s}={v[f'E_K_over_F_{s}']['value']:.5f}" for s in STATES),flush=True)
    timing=binary.parent/"execution-meta.json"
    if not timing.exists():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":2})+"\n")
    report={"format":FORMAT,"source_digest":digest,**json.loads(timing.read_text()),"original_F_reference":str(ARCHIVE.relative_to(OUTPUT)),
            "boundary":archive["boundary"],"bulk_beta":archive["bulk_beta"],"groups":archive["original_groups"],
            "reports_per_group":REPORTS,"burn_per_vacuum_start":WARM,"retained_per_vacuum_start":KEPT,
            "selection":"Draw from the archived original four-source FK magnet weights within each group, with replacement and without reading any parity event. Keep the same actual source current and the same original two route policies at every stage, including the surviving merged labels.",
            "vacuum":"On each reached physical graph retire exactly the edges read by the policy, including both odd and even queries. There are no new sources in the vacuum. Each thermalized SW frame yields a stationary approximation to its zero-field FK law, and independently sampling uniform parity with no sources gives the vacuum odd graph. Initial vacuum chains are independently seeded and run unfiltered on the full host. Use common physical SW and even-sprinkle randomness across reached graphs, preserving each marginal. Share the sampling plan across hot/cold starts and within-stage halves.",
            "readout":"For each reached graph use all residual original odd edges, all vacuum odd edges, and independent tanh(J_e)^2 physical edge sprinkling only on unretired edges. Keep the original four marked labels, so the collision location is counted even when it carries two labels. Twice the joining frequency is an estimate of E_4[K_D/F_D]. Differences are paired across all stages with native group weights, and should be nonnegative in expectation for adjacent stopping stages. The finite averages have conditional SW error as well as only four original chain groups.",
            "columns":COLUMNS,"cases":[{"R":L//2,"L":L,"approach_radius":L//8,**summarize(rows)} for L,rows in outputs.items()]}
    destination=OUTPUT/"native-bypass-four-tip-vacuum-result.json"
    pending=destination.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(destination)


if __name__=="__main__":
    main()
