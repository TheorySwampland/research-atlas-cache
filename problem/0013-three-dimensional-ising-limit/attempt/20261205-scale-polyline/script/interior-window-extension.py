# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Independent 8R finite-host return check using exact spatial symmetry averaging."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from math import hypot
from pathlib import Path
import runpy
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE/"interior-window-run.py"))
RAW = HERE.parent/"output"/"raw"/"interior-window-extension"
BINARY = RAW/"interior-window-extension-sampler"
REPORT = HERE.parent/"output"/"interior-window-extension-result.json"
HOST, BURN, KEPT, REPLICAS = 64, 1024, 3072, 6
FORMAT = "interior-window-extension/1"
BOUNDARIES = ("free","periodic")
SCALES = (4,8,16,32)
PRIMARY = 4


def trial(boundary,index,meta):
    path=RAW/f"interior-window-extension-{boundary}-replica-{index:02d}.json"
    if path.exists():
        stored=json.loads(path.read_text())
        if stored["metadata"]!=meta:
            raise RuntimeError(f"saved extension differs from frozen design at {path}")
        return boundary,index,np.array(stored["bins"])
    cmd=[str(BINARY),boundary,str(BASE["BETA"]),str(meta["seed"]),str(BURN),str(KEPT)]
    run=subprocess.run(cmd,capture_output=True,text=True)
    if run.returncode:
        raise RuntimeError(run.stderr)
    data=np.array([[float(x) for x in line.split()] for line in run.stdout.splitlines()])
    data=data.reshape(16,len(SCALES)+1,len(BASE["COLUMNS"]))
    if not np.isfinite(data).all() or np.any(data[:,:,:11]<-1e-12) or np.any(np.abs(data)>1+1e-12):
        raise RuntimeError(f"nonphysical replica payload {path}")
    BASE["write"](path,{"metadata":meta,"bins":data.tolist()})
    return boundary,index,data


def plan(supplement=False):
    boundaries=("free",) if supplement else BOUNDARIES
    indices=range(REPLICAS,2*REPLICAS) if supplement else range(REPLICAS)
    result={}
    for boundary in boundaries:
        result[boundary]=[]
        for i in indices:
            seed=int.from_bytes(sha256(f"{FORMAT}:{HOST}:{boundary}:{i}".encode()).digest()[:8],"big")
            result[boundary].append({"format":FORMAT,"L":HOST,"boundary":boundary,"replica":i,
                                     "seed":seed,"burn":BURN,"kept":KEPT,"centered_R":list(SCALES),
                                     "last_moment_group_R":8,
                                     "last_group_images":8 if boundary=="free" else 64})
    suffix="-free-supplement" if supplement else ""
    path=RAW/f"interior-window-extension{suffix}-plan.json"
    if path.exists():
        if json.loads(path.read_text())!=result:
            raise RuntimeError("extension sampling plan changed")
    else:
        BASE["write"](path,result)
    return result


def run_chains(sampling):
    chains={b:{} for b in sampling}
    tasks=[(b,meta) for b in sampling for meta in sampling[b]]
    tasks.sort(key=lambda row:(row[1]["replica"],row[0]))
    with ThreadPoolExecutor(2) as executor:
        jobs=[executor.submit(trial,b,meta["replica"],meta) for b,meta in tasks]
        for job in as_completed(jobs):
            b,i,array=job.result()
            chains[b][i]=array.mean(axis=0)
            print(f"{b} replica {i}: {KEPT} retained native sweeps",flush=True)
    return {b:np.stack([series[i] for i in sorted(series)]) for b,series in chains.items()}


def row(b,r,data):
    return {"R":r,"L":HOST,"boundary":b,"replicas":len(data),"kept_each":KEPT,
            **BASE["summarize"](data,b)}


def compare_pooling(group,boundary):
    center=group[:,1]
    pooled=group[:,PRIMARY]
    pooled_summary=BASE["summarize"](pooled,boundary)
    centered_summary=BASE["summarize"](center,boundary)
    contrast={}
    for key in ("Wick","F","K","K_over_V_squared"):
        def one(panel):
            return BASE["summarize"](panel,boundary)[key]["value"]
        delta=pooled_summary[key]["value"]-centered_summary[key]["value"]
        differences=[one(np.delete(pooled,i,axis=0))-one(np.delete(center,i,axis=0)) for i in range(len(group))]
        contrast[key]=BASE["estimate"](delta,BASE["jackknife"](differences))
    return {"pooled_minus_centered":contrast,"pooled":pooled_summary,"centered":centered_summary}


def return_summary(rows,anchors):
    all_units=[*anchors,*rows]
    BASE["comparisons"](all_units)
    return [r for r in BASE["torus_return"](all_units) if r["L"]==HOST]


def uncertainty_components(pooled,anchors):
    free,torus=pooled
    reference=next(a for a in anchors if a["R"]==8)
    wf,ft,v=free["Wick"]["value"],torus["F"]["value"],reference["V"]["value"]
    leave={
        "free":(np.array(free["replica_leave_one_Wick"])-ft)/v**2,
        "periodic":(wf-np.array(torus["replica_leave_one_F"]))/v**2,
        "normalization":(wf-ft)/np.array(reference["replica_leave_one_V"])**2,
    }
    return {key:{"replica_se":float(BASE["jackknife"](values)),
                 "leave_one_range":[float(values.min()),float(values.max())]}
            for key,values in leave.items()}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--extend-free",action="store_true",
                        help="run a separately frozen second free panel, keeping the primary torus fixed")
    args=parser.parse_args()
    RAW.mkdir(parents=True,exist_ok=True)
    sampling=plan()
    source=HERE/"interior-window-extension-sampler.cpp"
    base_source=HERE/"interior-window-sampler.cpp"
    if not BINARY.exists() or BINARY.stat().st_mtime<max(source.stat().st_mtime,base_source.stat().st_mtime):
        subprocess.run(["c++","-O3","-DNDEBUG","-std=c++20","-Wall","-Wextra","-Wpedantic",
                        str(source),"-o",str(BINARY)],check=True)
    subprocess.run([str(BINARY),"--self-test"],check=True)
    chains=run_chains(sampling)
    rows, pooled, symmetry_check=[],[],{}
    for b in BOUNDARIES:
        data=chains[b]
        for j,R in enumerate(SCALES):
            rows.append({"R":R,"L":HOST,"boundary":b,"replicas":REPLICAS,"kept_each":KEPT,
                         **BASE["summarize"](data[:,j],b)})
        audit=compare_pooling(data,b)
        pooled.append({"R":8,"L":HOST,"boundary":b,"replicas":REPLICAS,"kept_each":KEPT,**audit["pooled"]})
        symmetry_check[b]=audit["pooled_minus_centered"]
    previous=json.loads((HERE.parent/"output"/"interior-window-result.json").read_text())
    anchors=[r for r in previous["size"] if r["boundary"]=="periodic" and r["R"]==r["L"]]
    centered_return=return_summary(rows,anchors)
    primary_return=return_summary(pooled,anchors)
    report={"format":FORMAT,"target":{"R":8,"L":HOST},"beta":BASE["BETA"],
            "sampling":{"replicas_per_boundary":REPLICAS,"burn":BURN,"kept_each":KEPT,
                        "seed_namespace":FORMAT,"workers":2},
            "independence":"new independent free and torus chains; only normalization reuses the earlier periodic L=R panel",
            "primary":"R8 exact symmetry-orbit FK moments (eight free reflections, sixty-four torus translations of step 16)",
            "centered_all_scales":rows,"pooled_R8":pooled,"paired_symmetry_pooling_audit":symmetry_check,
            "W_free_minus_F_torus_primary":primary_return,"W_free_minus_F_torus_centered":centered_return,
            "primary_error_by_independent_group":uncertainty_components(pooled,anchors)}
    BASE["write"](REPORT,report)
    print(json.dumps(primary_return,indent=2),flush=True)
    if args.extend_free:
        extra=run_chains(plan(supplement=True))["free"]
        pooled_extra=[row("free",8,extra[:,PRIMARY]),pooled[1]]
        combined_free=np.concatenate((chains["free"],extra),axis=0)
        pooled_combined=[row("free",8,combined_free[:,PRIMARY]),pooled[1]]
        centered_combined=[row("free",8,combined_free[:,1]),row("periodic",8,chains["periodic"][:,1])]
        report["free_precision_supplement"]={
            "reason":"free Wick variance dominates the primary uncertainty",
            "extra_free_replicas":len(extra),"extra_free_kept_each":KEPT,"fixed_periodic_replicas":REPLICAS,
            "extra_free_only":return_summary(pooled_extra,anchors),
            "combined_pooled_R8":pooled_combined,
            "combined_W_free_minus_F_torus":return_summary(pooled_combined,anchors),
            "combined_centered_W_free_minus_F_torus":return_summary(centered_combined,anchors),
            "combined_error_by_independent_group":uncertainty_components(pooled_combined,anchors)}
        BASE["write"](REPORT,report)
        print(json.dumps(report["free_precision_supplement"]["combined_W_free_minus_F_torus"],indent=2),
              flush=True)


if __name__=="__main__":
    main()
