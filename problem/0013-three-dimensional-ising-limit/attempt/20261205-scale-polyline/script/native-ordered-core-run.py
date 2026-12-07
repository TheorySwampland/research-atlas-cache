# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Calibrate original-window blue magnetic loss when protecting nested block interfaces."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import monotonic

import numpy as np


HERE=Path(__file__).resolve().parent
OUTPUT=HERE.parent/"output"
RAW=OUTPUT/"raw/native-ordered-core"
ARCHIVE=OUTPUT/"native-bypass-four-tip-result.json"
FORMAT="native-ordered-core/1"
SIZES=(16,32)
WIDTHS,OFFSET=(4,8),(1,3,1)
PER_PAIR,WARM,KEPT=5,128,96
THERMAL_WARM,THERMAL_KEPT=256,192
NAMES=("native","core4","core8","full_Q")
HEAD=("chain","draw","partner","red_FK_pair_mass","red_start","red_end","queries","odd_queries","core4_queries",
      "core4_odd_queries","core8_queries","core8_odd_queries","first_arrival_queries","protected4_queries","protected8_queries")
COLUMNS=(*HEAD,*(f"{start}_{half}_{model}" for start in ("hot","cold") for half in ("first","second") for model in NAMES))
PROTOCOLS={
    "initial":{"burn_per_start":WARM,"kept_per_start":KEPT,"command":"python3.11 script/native-ordered-core-run.py"},
    "extended":{"burn_per_start":THERMAL_WARM,"kept_per_start":THERMAL_KEPT,
                "command":"python3.11 script/native-ordered-core-run.py --thermal-check"},
}


def build(archive):
    source=HERE/"native-ordered-core.cpp"
    original=(OUTPUT/archive["cases"][0]["raw"][0]["chains"][0]["data"]).parent
    includes={f.name:f.read_bytes() for f in sorted(original.glob("*.inc"))}
    if len(includes)!=5:
        raise ValueError("expected the frozen FK and parity libraries")
    dependencies=("native-bypass-repeat-soft-seam.cpp","native-bypass-repeat-calibration-clean.hpp",
                  "native-bypass-repeat-calibration.hpp","native-bypass-repeat.cpp")
    digest=sha256(source.read_bytes()+b"".join(includes.values())+
                  b"".join((HERE/name).read_bytes() for name in dependencies)).hexdigest()[:16]
    folder=RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary=folder/"native-ordered-core"
    if not binary.exists():
        for name,content in includes.items():
            (folder/name).write_bytes(content)
        pending=binary.with_suffix(".pending")
        cmd=("c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",folder,"-I",HERE,source,"-o",pending)
        subprocess.run([str(x) for x in cmd],check=True)
        pending.replace(binary)
    return binary,digest


def seed(L,g,name):
    return int.from_bytes(sha256(f"{FORMAT}:R{L//2}:L{L}:g{g}:{name}".encode()).digest()[:8],"big")


def audit_traces(path,physical,L):
    raw=np.fromfile(path,dtype="=u4")
    vertices=np.arange(L**3)
    steps=np.array([L*L,L,1])
    x=(vertices[:,None]//steps)%L
    plus=vertices[:,None]+((x+1)%L-x)*steps
    minus=vertices[:,None]+((x-1)%L-x)*steps
    incident=np.empty((len(vertices),6),dtype=int)
    incident[:,::2]=3*vertices[:,None]+np.arange(3)
    incident[:,1::2]=3*minus+np.arange(3)
    cell_origin=(x+L-np.asarray(OFFSET))%L
    permitted=[((cell_origin//w)==(((cell_origin+1)%L)//w)).ravel() for w in WIDTHS]
    pos=0
    for row in physical:
        n=int(raw[pos])
        bits=raw[pos+1:pos+n+1]
        pos+=n+1
        e=(bits>>3).astype(int)
        odd=(bits&1).astype(bool)
        masks=[(bits&(2<<k))>0 for k in range(2)]
        if (len(set(e.tolist()))!=n or len(bits)!=n or any(not np.array_equal(m,mask[e]) for m,mask in zip(masks,permitted,strict=True))):
            raise ValueError("red queries or their crossed physical interfaces do not match the saved bit masks")
        expected=(n,odd.sum(),masks[0].sum(),(odd&masks[0]).sum(),masks[1].sum(),(odd&masks[1]).sum())
        if not np.array_equal(row[6:12],expected) or not np.array_equal(row[13:15],[n-m.sum() for m in masks]):
            raise ValueError("nested removal counts differ from the saved original edge keys")
        seen=set()
        v,target=map(int,row[4:6])
        first_arrival=-1
        for j,(key,is_odd) in enumerate(zip(e,odd,strict=True),1):
            next_query=next(q for q in incident[v] if q not in seen)
            if key!=next_query:
                raise ValueError("red ordered query consulted a different physical edge")
            seen.add(key)
            if is_odd:
                a,d=divmod(key,3)
                v=int(a^plus[a,d]^v)
                if v==target and first_arrival<0:
                    first_arrival=j
        if v!=target or first_arrival!=row[12] or any(q not in seen for q in incident[v]):
            raise ValueError("ordered red walker stopped before exhausting the final marked site's incidence")
    if pos!=len(raw):
        raise ValueError("trailing data in the original query-mask archive")


def replay(binary,archive,L,g,warm=WARM,kept=KEPT,reference=None):
    i=g["group"]
    n,burn=archive["retained_per_chain"],archive["burn_per_chain"]
    cols=archive["raw_columns"]
    native=np.concatenate([np.fromfile(OUTPUT/c["data"],dtype="=f8").reshape(n,len(cols)) for c in g["chains"]])
    original=native[:,:7].mean(axis=0)
    selected,probs,plan_lines,pair_ess=[],[],[],[]
    for a in range(1,4):
        weights=native[:,a]
        prob=weights/weights.sum()
        rng=np.random.default_rng(seed(L,i,f"pair{a}-selection"))
        draw=rng.choice(len(native),size=PER_PAIR,replace=True,p=prob)
        pair_ess.append(float(weights.sum()**2/(weights@weights)))
        for j,pos in enumerate(draw):
            c,t=divmod(int(pos),n)
            selected.append((c,t,a,weights[pos]))
            probs.append(float(prob[pos]))
            seeds=[seed(L,i,f"pair{a}-draw{j}-{name}") for name in ("endpoint","parity","hot","cold")]
            plan_lines.append(" ".join(map(str,(c,t,a,*seeds))))
    stem=binary.parent/f"R{L//2}-L{L}-group{i:02d}-pair{PER_PAIR}-b{warm}-n{kept}"
    plan,physical,trace=stem.with_suffix(".plan"),stem.with_suffix(".bin"),stem.with_suffix(".query")
    start=monotonic()
    if not (physical.exists() and trace.exists()):
        plan.write_text(f"{len(selected)}\n"+"\n".join(plan_lines)+"\n")
        p,q=physical.with_suffix(".bin.pending"),trace.with_suffix(".query.pending")
        args=(binary,L,L//2,burn,warm,kept,*(c["SW"] for c in g["chains"]),plan,p,q)
        subprocess.run([str(x) for x in args],check=True)
        p.replace(physical)
        q.replace(trace)
    moments=np.fromfile(physical,dtype="=f8").reshape(len(selected),len(COLUMNS))
    if reference is not None and trace.read_bytes()!=(OUTPUT/reference["query_bitfields"]).read_bytes():
        raise ValueError("extended thermal replay changed a frozen physical query")
    if not np.array_equal(moments[:,:4],np.asarray(selected)):
        raise ValueError("original soft-seam FK pair source weights did not reproduce")
    audit_traces(trace,moments,L)
    observations=moments[:,len(HEAD):].reshape(3,PER_PAIR,2,2,len(NAMES))
    if not np.isfinite(observations).all() or np.any((observations<0)|(observations>1+1e-13)):
        raise ValueError("nonphysical FK blue two-point measurement")
    flat=observations.reshape(len(selected),2,2,len(NAMES))
    for k,a,b in ((1,0,8),(2,1,10),(3,2,6)):
        lower=0 if k==1 else (8 if k==2 else 10)
        equal=moments[:,b]==(0 if lower==0 else moments[:,lower])
        if not np.array_equal(flat[equal,...,k],flat[equal,...,a]):
            raise ValueError("equal reached models do not have identical shared-randomness blue measurements")
    my_masks=moments[:,6:15].reshape(3,PER_PAIR,-1).mean(axis=1)
    manifest={"group":i,"source_rows":[c["data"] for c in g["chains"]],"plan":str(plan.relative_to(OUTPUT)),
              "moments":str(physical.relative_to(OUTPUT)),"query_bitfields":str(trace.relative_to(OUTPUT)),
              "wall_seconds":monotonic()-start,"selected_probabilities":probs,"red_pair_FK_frame_ESS":pair_ess,
              "unique_original_slots_per_pairing":[len(set((a,b) for a,b,pair,_ in selected if pair==j)) for j in range(1,4)]}
    return original,observations,my_masks,manifest


def summarize(groups):
    ids=np.arange(len(groups))
    source=np.array([g[0] for g in groups])
    v=np.array([g[1].mean(axis=1) for g in groups])
    counts=np.array([g[2] for g in groups])

    def point(keep):
        source_rows=source[keep]
        p=source_rows[:,1:4]
        other=source_rows[:,[6,5,4]]
        g=len(p)
        channel_W=(p.sum(axis=0)*other.sum(axis=0)-(p*other).sum(axis=0))/(g*(g-1))
        W=channel_W.sum()
        F=source_rows[:,0].mean()
        factor=p/(g*W)
        blue=np.einsum("gi,gihba->hba",factor,v[keep])
        paired=blue[...,0,None]-blue
        pair_physical=np.einsum("gi,gihba->ia",factor,v[keep])/4
        result={"W":W,"original_F":F,"K_over_W_independent_Wick":(W-F)/W,"coupled_unmodified_blue_over_W":blue[...,0].mean(),
                "A_no_deletion":0.0}
        for a,model in enumerate(NAMES):
            if a==0: continue
            x=paired[...,a]
            result.update({f"A_{model}":x.mean(),f"A_{model}_cold_minus_hot":x[1].mean()-x[0].mean(),
                           f"A_{model}_second_half_minus_first":x[:,1].mean()-x[:,0].mean(),
                           f"archive_native_reference_A_{model}":1-blue[...,a].mean()})
            for i in range(3): result[f"A_{model}_red_0{i+1}"]=pair_physical[i,0]-pair_physical[i,a]
        total=result["A_full_Q"]
        for a,model in ((1,"core4"),(2,"core8")):
            result[f"A_{model}_over_full_Q"]=result[f"A_{model}"]/total if total>0 else np.nan
            result[f"A_full_Q_minus_{model}"]=(paired[...,3]-paired[...,a]).mean()
        result["A_core8_minus_core4"]=(paired[...,2]-paired[...,1]).mean()
        result["A_full_Q_minus_K_over_W"]=total-result["K_over_W_independent_Wick"]
        averaged=np.einsum("gi,gij->j",p/p.sum(),counts[keep])
        result.update({f"red_weighted_{k}":x for k,x in zip(HEAD[6:],averaged,strict=True)})
        return result

    center=point(ids>=0)
    deleted=np.array([list(point(ids!=i).values()) for i in ids])
    errs=np.sqrt((len(groups)-1)*deleted.var(axis=0))
    estimates={k:{"value":float(x) if np.isfinite(x) else None,"group_se":float(e) if np.isfinite(e) else None}
               for (k,x),e in zip(center.items(),errs,strict=True)}
    return {"estimates":estimates,"raw":[x[-1] for x in groups]}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--thermal-check",action="store_true",help="repeat only the existing reports with a longer warmup and retention")
    thermal=parser.parse_args().thermal_check
    warm,kept=(THERMAL_WARM,THERMAL_KEPT) if thermal else (WARM,KEPT)
    previous=OUTPUT/"native-ordered-core-result.json"
    refs={(case["L"],row["group"]):row for case in json.loads(previous.read_text())["cases"] for row in case["raw"]} if thermal else {}
    archive=json.loads(ARCHIVE.read_text())
    binary,digest=build(archive)
    groups={L:[None]*archive["original_groups"] for L in SIZES}
    start=monotonic()
    with ThreadPoolExecutor(max_workers=2) as workers:
        jobs={workers.submit(replay,binary,archive,c["L"],g,warm,kept,refs.get((c["L"],g["group"]))):(c["L"],g["group"]) for c in archive["cases"]
              if c["L"] in SIZES for g in c["raw"]}
        for task in as_completed(jobs):
            L,i=jobs[task]
            groups[L][i]=task.result()
            print(f"R{L//2} L{L} group {i:02d}, full red query sequence and original weights verified",flush=True)
            if all(x is not None for x in groups[L]):
                e=summarize(groups[L])["estimates"]
                print(f"R{L//2} L{L} "+" ".join(f"{s}={e[s]['value']:.6f}" for s in ("A_core4","A_core8","A_full_Q","K_over_W_independent_Wick")),flush=True)
    timing=binary.parent/("thermal-execution-meta.json" if thermal else "execution-meta.json")
    if not timing.exists():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":2})+"\n")
    report={"format":FORMAT,"source_digest":digest,**json.loads(timing.read_text()),"source_archive":str(ARCHIVE.relative_to(OUTPUT)),
            "boundary":archive["boundary"],"bulk_beta":archive["bulk_beta"],"groups":archive["original_groups"],
            "reports_per_original_group_per_pairing":PER_PAIR,"physical_burn_per_start":warm,"physical_kept_per_start":kept,
            "thermal_protocols":PROTOCOLS,
            "frozen_report_reference":str(previous.relative_to(OUTPUT)) if thermal else None,
            "physical_cell_widths":WIDTHS,"shifted_grid_origin":OFFSET,"physical_columns":COLUMNS,
            "sources":"Fix red start window 0. For each red partner 1, 2, or 3 sample archived soft-seam FK frames with replacement proportional to their original separated-pair cluster mass; then sample genuine two-window source endpoints and uniform two-source parity using fresh seeds. Both remaining original windows define the integrated blue correlation, without reading any blue endpoint in the red rule.",
            "query":"At the evolving red site, retire the first untouched physical edge in +x,-x,+y,-y,+z,-z order. Move on true odd edges and continue even after the earliest visit to the other endpoint. Stop only when the current vertex has no untouched edge; this vertex is the other red endpoint. Save every true query including the even queries. All pairings and protections use the same rule and original trace.",
            "masks":"The saved query stream for each report contains one uint32 edge count followed by that many uint32 records in physical query order, encoding (edge_id << 3) | (core8 << 2) | (core4 << 1) | odd. An edge is in core width w iff its two physical endpoints lie in the same translated width-w torus cell. Core4 is a subset of core8, and both are subsets of Q. All other physical edges retain their original bulk or seam couplings.",
            "paired_Hamiltonians":"Estimate the original and three edge-deleted blue two-point functions by integrating FK cluster masses over the two fixed blue windows. All four Hamiltonians share the same physical bond and cluster recoloring coins within each frozen report and hot/cold start. Average two retained halves. Finite-chain differences are paired estimates and can fluctuate in sign.",
            "normalization":"Use W=sum_i G(0,i)G(j,k) from archived FK pair covariance products across independent original chain groups. Each report contributes G(0,i) times the paired difference of the blue moments, with the group and pairing weights retained. Recalculate W, F, all losses and paired contrasts on every delete-one independent group. The original full-Q prediction is (W-F)/W. The no-deletion arm has zero loss and the direct coupled original blue moment also gives an independent-MC diagnostic against W.",
            "cases":[{"R":L//2,"L":L,**summarize(rows)} for L,rows in groups.items()]}
    destination=OUTPUT/"native-ordered-core-thermal-result.json" if thermal else previous
    pending=destination.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(destination)


if __name__=="__main__":
    main()
