# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Audit the main-path and real-red-gate support of the original parallel-port probe."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import fcntl
from hashlib import sha256
from importlib import import_module
import json
import subprocess
from time import monotonic

import numpy as np


ports=import_module("native-four-parallel-port-run")
sweep,replay,base,OUTPUT=ports.sweep,ports.replay,ports.base,ports.OUTPUT
DESTINATION=OUTPUT/"native-four-parallel-port-audit-result.json"
VIEWS=("geometry","exterior","distance_ge_2")
COUNTS=("pairs","disconnected","p_lt_0.01")
PATH_COUNTS=tuple(f"{p}_{m}_{r}_{c}" for p in ports.POLICIES for m in ports.MASKS for r in ports.REGIONS[:4] for c in COUNTS)
STRONG=tuple(f"{k}_{m}" for k in ports.TYPES for m in ports.MASKS)+tuple(f"{m}_{c}" for m in VIEWS for c in COUNTS)
EXTRA=PATH_COUNTS+tuple(f"{p}_strong_{s}" for p in ports.POLICIES for s in STRONG)


def build(frozen):
    baseline,digest=sweep.build(frozen)
    flag="-DNATIVE_FOUR_PORT_AUDIT"
    digest=sha256(ports.SOURCE.read_bytes()+digest.encode()+flag.encode()).hexdigest()[:16]
    folder=OUTPUT/"raw/native-four-parallel-port-audit"/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary=folder/"native-four-parallel-port-audit"
    if not binary.is_file():
        pending=binary.with_suffix(".pending")
        cmd=("c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-Wno-unused-function",flag,
             "-I",baseline.parent,"-I",frozen,"-I",base.SCRIPT,ports.SOURCE,"-o",pending)
        subprocess.run(list(map(str,cmd)),check=True)
        pending.replace(binary)
    return binary,digest


def measure(binary,L,archive,source,prior,baseline,timeout):
    start=monotonic()
    g,reports=prior["group"],prior["reports_per_pair"]
    raw=binary.parent/f"R{L//2}-group{g:02d}.bin"
    if not raw.is_file():
        pending=raw.with_suffix(".pending")
        command=(binary,L,archive["burn_per_chain"],archive["retained_per_chain"],*(c["SW"] for c in source["chains"]),
                 OUTPUT/prior["plan"],pending,2)
        subprocess.run(list(map(str,command)),check=True,timeout=timeout)
        pending.replace(raw)
    base_width=8+len(ports.COLUMNS)
    old=np.fromfile(OUTPUT/baseline["raw"],dtype="=f8").reshape(3,reports,base_width)
    data=np.fromfile(raw,dtype="=f8").reshape(3,reports,base_width+len(EXTRA))
    if not np.array_equal(data[...,:base_width],old):
        raise ValueError("the original forest or masked port readouts changed")
    extra=data[...,base_width:]
    if not np.isfinite(extra).all() or np.any(extra<0):
        raise ValueError("invalid extended diagnostics")
    raw_counts=extra[...,:len(PATH_COUNTS)].reshape(3,reports,2,2,4,3)
    if np.any(raw_counts[...,1]>raw_counts[...,2]) or np.any(raw_counts[...,2]>raw_counts[...,0]):
        raise ValueError("main-path diagnostics are not nested")
    path={}
    strong={}
    scores={}
    for i,policy in enumerate(ports.POLICIES):
        path[policy]={m:{region:{label:int(raw_counts[...,i,j,k,q].sum()) for q,label in enumerate(COUNTS)}
                         for k,region in enumerate(ports.REGIONS[:4])} for j,m in enumerate(ports.MASKS)}
        first=len(PATH_COUNTS)+i*len(STRONG)
        chunk=extra[...,first:first+len(STRONG)]
        strengths=chunk[...,:6].reshape(3,reports,3,2)
        counts=chunk[...,6:].reshape(3,reports,3,3)
        if (np.any(counts[...,1]>counts[...,2]) or np.any(counts[...,2]>counts[...,0]) or
                np.any(counts[...,2,:]>counts[...,1,:]) or np.any(counts[...,1,:]>counts[...,0,:])):
            raise ValueError("strong witness geometry or window masks are not nested")
        strong[policy]={m:{**{k:int(counts[...,j,q].sum()) for q,k in enumerate(COUNTS)},
                           "reports":int(np.count_nonzero(counts[...,j,0]))} for j,m in enumerate(VIEWS)}
        strong[policy]["positive_exterior_reports"]=np.count_nonzero(strengths[...,1,:]>2e-14,axis=(0,1)).tolist()
        strong[policy]["positive_spin_reports"]=np.count_nonzero(strengths[...,2,:]>2e-14,axis=(0,1)).tolist()
        for j,kind in enumerate(ports.TYPES):
            for k,mask in enumerate(ports.MASKS):
                scores[f"{policy}_{kind}_{mask}"]=strengths[...,j,k].mean(axis=1).tolist()
    return {"group":g,"reports_per_pair":reports,"elapsed_seconds":monotonic()-start,"raw":str(raw.relative_to(OUTPUT)),
            "prior_raw":baseline["raw"],"path_support":path,"strong":strong,"scores_by_pair":scores,
            "recolor_variance_by_pair":{name:[0.,0.,0.] for name in scores}}


def summarize(rows,prior):
    summary=replay.summarize_with_archive(rows,prior)
    points,deleted=summary["estimates"],summary["leave_one_group_out"]
    W=points["W"]
    estimates={}
    for name in rows[0]["scores_by_pair"]:
        key=f"{name}_over_W"
        estimates[name]={"scaled":points[f"{name}_linear_K_lower_over_W"],
                         "paired_weighted_sum":replay.jackknife(points[key]["value"]*W["value"],(p[key]*p["W"] for p in deleted))}
    path={p:{m:{r:{k:sum(g["path_support"][p][m][r][k] for g in rows) for k in COUNTS}
                for r in ports.REGIONS[:4]} for m in ports.MASKS} for p in ports.POLICIES}
    strong={p:{m:{k:sum(g["strong"][p][m][k] for g in rows) for k in (*COUNTS,"reports")} for m in VIEWS} for p in ports.POLICIES}
    for p in ports.POLICIES:
        for label in ("positive_exterior_reports","positive_spin_reports"):
            strong[p][label]=np.sum([g["strong"][p][label] for g in rows],axis=0).tolist()
    return {"R":prior["R"],"L":prior["L"],"W":W,"reports_used":sum(3*g["reports_per_pair"] for g in rows),
            "same_report_path_support":path,"different_layers_four_real_gates":strong,"estimates":estimates,"groups":rows}


def main(workers,timeout):
    archive,old,baseline=(json.loads(p.read_text()) for p in (base.ARCHIVE,base.DESTINATION,ports.DESTINATION))
    originals={(c["L"],g["group"]):g for c in archive["cases"] for g in c["raw"]}
    prior={c["L"]:c for c in old["cases"]}
    existing={(c["L"],g["group"]):g for c in baseline["cases"] for g in c["groups"]}
    frozen=(OUTPUT/old["cases"][0]["raw"][0]["raw"]).parent
    binary,digest=build(frozen)
    cases,groups={},{}
    start=monotonic()
    def save():
        with DESTINATION.with_suffix(".lock").open("a+b") as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            pending=DESTINATION.with_suffix(".pending")
            report={"format":"native-four-parallel-port-audit/1","source_digest":digest,"elapsed_seconds":monotonic()-start,
                    "baseline":ports.DESTINATION.name,
                    "path_support":"Examine the same accepted and deduplicated reservoir paths from the baseline. Tabulate endpoint pairs with nonzero mass for each mask, and separately count the ones disconnected in T and ones with p<0.01 including the disconnected ones.",
                    "strong_geometry":"For geometry-only search, a receiving port is any exterior frozen coarse vertex incident to at least two edges in the fixed real-red witness forest. It need not carry any window weight. For each distinct pair of ports in different final permission classes enumerate all qualifying reservoir pairs in the same one-edge or up-to-two-edge family. Require that the two reservoirs are edge-disjoint and off the main path, released first at different dyadic levels, and start through different original red edges on both sides in the fixed witness trees. Keeping the strongest pair certifies distinct real liaison paths in both wire trees as well as independent T reservoirs. Then read root-exterior and distance-at-least-two weight on the same geometric pairs.",
                    "normalization":"Geometry counts are unweighted report and endpoint-pair counts. The marked window mass, exterior expression, and full spin expression each use 2/(3W) times the original red-weighted three-pairing sum, with four-group paired errors.",
                    "extra_columns":EXTRA,"cases":[cases[L] for L in sorted(cases)]}
            pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
            pending.replace(DESTINATION)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs={}
        for L,c in sorted(prior.items()):
            for row in c["raw"]:
                k=L,row["group"]
                jobs[pool.submit(measure,binary,L,archive,originals[k],row,existing[k],timeout)]=L
        for job in as_completed(jobs):
            row,L=job.result(),jobs[job]
            groups.setdefault(L,{})[row["group"]]=row
            print(f"R{L//2} group {row['group']} audited in {row['elapsed_seconds']:.1f}s",flush=True)
            if len(groups[L])==4:
                rows=[groups[L][g["group"]] for g in prior[L]["raw"]]
                cases[L]=summarize(rows,prior[L])
                save()
                c=cases[L]
                print(f"R{L//2} path far "+str(c["same_report_path_support"]["up_to_two"]["distance_ge_2"]),flush=True)
                print(f"R{L//2} strong geom/ext/far "+str(c["different_layers_four_real_gates"]["up_to_two"]),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,default=4)
    parser.add_argument("--timeout",type=int,default=95)
    args=parser.parse_args()
    main(args.workers,args.timeout)
