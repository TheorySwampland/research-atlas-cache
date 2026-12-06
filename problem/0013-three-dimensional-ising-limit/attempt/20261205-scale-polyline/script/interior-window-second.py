# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Second window scale at the same 8R aspect ratio, with a predeclared sample plan."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from math import floor, sqrt
from pathlib import Path
import runpy
import subprocess
import time

import numpy as np


HERE=Path(__file__).resolve().parent
BASE=runpy.run_path(str(HERE/"interior-window-run.py"))
RAW=HERE.parent/"output"/"raw"/"interior-window-second"
BINARY=RAW/"interior-window-second-sampler"
REPORT=HERE.parent/"output"/"interior-window-second-result.json"
FORMAT="interior-window-second/1"
WORKERS=3
BOUNDARIES=("free","periodic")
REPLICAS={"free":5,"periodic":4}
BURN=1024
BUDGET_SECONDS=15*60
SAFETY_MARGIN=1.08
MINIMUM_KEPT=1536
MAXIMUM_KEPT=4096


def binary():
    RAW.mkdir(parents=True,exist_ok=True)
    source=HERE/"interior-window-second-sampler.cpp"
    base_source=HERE/"interior-window-sampler.cpp"
    if not BINARY.exists() or BINARY.stat().st_mtime<max(source.stat().st_mtime,base_source.stat().st_mtime):
        subprocess.run(["c++","-O3","-DNDEBUG","-std=c++20","-Wall","-Wextra","-Wpedantic",
                        str(source),"-o",str(BINARY)],check=True)
    subprocess.run([str(BINARY),"--self-test"],check=True)


def scientific_plan(host, kept, benchmark):
    if kept<MINIMUM_KEPT or kept%16:
        raise ValueError("retained science sweeps must be sufficient and divisible by 16")
    rate=max(a["retained_seconds_per_sweep"] for a in benchmark["benchmark"])
    expected_seconds=3*(BURN+kept)*rate
    jobs=[]
    for index in range(max(REPLICAS.values())):
        for boundary in BOUNDARIES:
            if index>=REPLICAS[boundary]:
                continue
            seed=int.from_bytes(sha256(f"{FORMAT}:science:L{host}:{boundary}:{index}".encode()).digest()[:8],"big")
            jobs.append({"format":FORMAT,"host":host,"R":host//8,"boundary":boundary,"replica":index,
                         "seed":seed,"burn":BURN,"kept":kept,"beta":BASE["BETA"],"centered_R":[8,host//8,32],
                         "pooled_target_images":8 if boundary=="free" else 64})
    design={"host":host,"R":host//8,"workers":WORKERS,"replicas":REPLICAS,"kept_each":kept,"burn":BURN,
            "benchmark_seconds_per_sweep":rate,"expected_wall_seconds":expected_seconds,
            "conservative_wall_seconds":expected_seconds*SAFETY_MARGIN,"jobs":jobs}
    path=RAW/"interior-window-second-plan.json"
    if path.exists():
        if json.loads(path.read_text())!=design:
            raise RuntimeError("scientific sampling design already frozen with different settings")
    else:
        BASE["write"](path,design)
    return design


def recommend(benchmark):
    rate=max(a["retained_seconds_per_sweep"] for a in benchmark["benchmark"])
    return min(MAXIMUM_KEPT,256*floor((BUDGET_SECONDS/(3*rate*SAFETY_MARGIN)-BURN)/256))


def benchmark(host,repeat=False):
    binary()
    path=RAW/("interior-window-second-benchmark.json" if host==128 else "interior-window-second-benchmark-L96.json")
    if path.exists() and not repeat:
        return json.loads(path.read_text())
    items=(("free",1435193171),("periodic",53991312717),("free",8171081373))
    warm,retained=192,256
    def run(item):
        boundary,seed=item
        out=subprocess.run([str(BINARY),str(host),str(host//8),boundary,str(BASE["BETA"]),str(seed),
                            str(warm),str(retained),"--benchmark"],check=True,capture_output=True,text=True)
        stats=json.loads(out.stdout)
        return {"boundary":boundary,"seed":seed,"warmup_sweeps":warm,"retained_sweeps":retained,
                "retained_seconds_per_sweep":stats["retained_seconds"]/retained,**stats}
    with ThreadPoolExecutor(WORKERS) as workers:
        trials=list(workers.map(run,items))
    summary={"L":host,"R":host//8,"beta":BASE["BETA"],"concurrent_workers":WORKERS,
             "peak_memory":"getrusage maximum RSS","calibration_only":"No moment estimates saved or inspected",
             "benchmark":trials}
    BASE["write"](path,summary)
    return summary


def trial(meta):
    boundary,index=meta["boundary"],meta["replica"]
    destination=RAW/f"interior-window-second-L{meta['host']}-{boundary}-replica-{index:02d}.json"
    if destination.exists():
        stored=json.loads(destination.read_text())
        if stored["metadata"]!=meta:
            raise RuntimeError(f"existing science samples differ from frozen plan: {destination}")
        return boundary,index,np.array(stored["bins"])
    command=[str(BINARY),str(meta["host"]),str(meta["R"]),boundary,str(meta["beta"]),str(meta["seed"]),
             str(meta["burn"]),str(meta["kept"])]
    begin=time.monotonic()
    run=subprocess.run(command,capture_output=True,text=True)
    wall_seconds=time.monotonic()-begin
    if run.returncode:
        raise RuntimeError(run.stderr)
    values=np.array([[float(z) for z in line.split()] for line in run.stdout.splitlines()]).reshape(16,4,13)
    if not np.isfinite(values).all() or np.any(values[:,:,:11]<-1e-12) or np.any(np.abs(values)>1+1e-12):
        raise RuntimeError("nonphysical centered/orbit conditional measurements")
    BASE["write"](destination,{"metadata":meta,"wall_seconds":wall_seconds,"bins":values.tolist()})
    return boundary,index,values


def measure_diff(wf,wt,ft,v):
    return np.array(((wf-ft)/v**2,wf-ft,wf/wt,ft/wt,(wt-ft)/v**2,(wt-wf)/v**2))


def transfer(free,torus,reference):
    wf,wt,ft,v=free["Wick"]["value"],torus["Wick"]["value"],torus["F"]["value"],reference["V"]["value"]
    point=measure_diff(wf,wt,ft,v)
    reference_on_torus=reference is torus
    v_leaves=torus["replica_leave_one_V"] if reference_on_torus else np.repeat(v,torus["replicas"])
    leaves={"free":np.array([measure_diff(w,wt,ft,v) for w in free["replica_leave_one_Wick"]]),
            "periodic":np.array([measure_diff(wf,w,f,u) for w,f,u in zip(
                torus["replica_leave_one_Wick"],torus["replica_leave_one_F"],v_leaves)])}
    if not reference_on_torus:
        leaves["reference"]=np.array([measure_diff(wf,wt,ft,u) for u in reference["replica_leave_one_V"]])
    errors={key:BASE["jackknife"](panel) for key,panel in leaves.items()}
    se=np.sqrt(sum(row**2 for row in errors.values()))
    metric_names=("W_free_minus_F_torus_over_common_V_squared","W_free_minus_F_torus_raw",
                  "W_free_over_W_torus","F_torus_over_W_torus","K_torus_over_common_V_squared",
                  "W_torus_minus_W_free_over_common_V_squared")
    info={key:BASE["estimate"](x,e) for key,x,e in zip(metric_names,point,se)}
    info.update(W_free_raw=free["Wick"],W_torus_raw=torus["Wick"],F_free_raw=free["F"],F_torus_raw=torus["F"],
                common_reference_V=reference["V"],
                uncertainty_components={
                    label:{"replica_se":float(errors[label][0]),
                           "leave_one_transfer_range":[float(panel[:,0].min()),float(panel[:,0].max())]}
                    for label,panel in leaves.items()})
    return info


def panel(data,boundary,scale,host):
    return {"boundary":boundary,"R":scale,"L":host,"replicas":len(data),
            **BASE["summarize"](data,boundary)}


def pooling_audit(raw,boundary):
    center,pooled=raw[:,1],raw[:,3]
    point,leave={},{}
    metric=("Wick","F","K")
    for idx in range(-1,len(raw)):
        c,p=(center,pooled) if idx<0 else (np.delete(center,idx,axis=0),np.delete(pooled,idx,axis=0))
        stat_c,stat_p=BASE["summarize"](c,boundary),BASE["summarize"](p,boundary)
        diff={key:stat_p[key]["value"]-stat_c[key]["value"] for key in metric}
        if idx<0:
            point=diff
        else:
            leave[idx]=diff
    return {k:BASE["estimate"](v,BASE["jackknife"]([x[k] for x in leave.values()])) for k,v in point.items()}


def run(host,kept):
    binary()
    timings=benchmark(host)
    design=scientific_plan(host,kept,timings)
    begin=time.monotonic()
    results={name:{} for name in BOUNDARIES}
    with ThreadPoolExecutor(WORKERS) as workers:
        jobs=[workers.submit(trial,job) for job in design["jobs"]]
        for task in as_completed(jobs):
            boundary,index,data=task.result()
            results[boundary][index]=data.mean(axis=0)
            print(f"{boundary} chain {index}: {kept} retained native sweeps",flush=True)
    scale=host//8
    measurements={b:np.stack([results[b][i] for i in range(REPLICAS[b])]) for b in BOUNDARIES}
    centered=[panel(measurements[b][:,j],b,R,host) for b in BOUNDARIES for j,R in enumerate((8,scale,32))]
    pooled=[panel(measurements[b][:,3],b,scale,host) for b in BOUNDARIES]
    target_center=[r for r in centered if r["R"]==scale]
    if scale==16:
        archive=json.loads((HERE.parent/"output"/"interior-window-result.json").read_text())
        reference=next(r for r in archive["size"] if r["boundary"]=="periodic" and r["L"]==r["R"]==scale)
        center_ref=reference
        source="independent earlier periodic L=R=16 raw chains"
    else:
        reference=pooled[1]
        center_ref=target_center[1]
        source="same periodic target ensemble, deleted jointly with the F and W numerator moments"
    elapsed=time.monotonic()-begin
    if REPORT.exists():
        previous=json.loads(REPORT.read_text())
        if previous["design"]==design:
            elapsed=previous["measured_wall_seconds"]
    result={"format":FORMAT,"design":design,"measured_wall_seconds":elapsed,
            "benchmark":timings,"geometry":"fixed original centered four windows, same normalized product bump",
            "normalization_source":source,
            "primary_estimator":"exact conditional FK moments averaged over finite-graph symmetries for target R",
            "primary_transfer":transfer(*pooled,reference),
            "centered_transfer_audit":transfer(*target_center,center_ref),
            "centered_diagnostics":centered,"target_pooled":pooled,
            "paired_symmetry_audit":{b:pooling_audit(measurements[b],b) for b in BOUNDARIES}}
    BASE["write"](REPORT,result)
    print(json.dumps(result["primary_transfer"],indent=2),flush=True)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--host",type=int,choices=(96,128),required=True)
    command=parser.add_mutually_exclusive_group(required=True)
    command.add_argument("--benchmark",action="store_true")
    command.add_argument("--freeze",type=int,metavar="KEPT",help="save design, without starting science chains")
    command.add_argument("--run",type=int,metavar="KEPT",help="execute the previously declared design")
    args=parser.parse_args()
    if args.benchmark:
        result=benchmark(args.host)
        print(json.dumps({"benchmark":result,"recommended_kept":recommend(result)},indent=2))
    elif args.freeze is not None:
        design=scientific_plan(args.host,args.freeze,benchmark(args.host))
        print(json.dumps({k:v for k,v in design.items() if k!="jobs"},indent=2))
    else:
        if not (RAW/"interior-window-second-plan.json").exists():
            parser.error("freeze the disclosed sample design before the science run")
        run(args.host,args.run)


if __name__=="__main__":
    main()
