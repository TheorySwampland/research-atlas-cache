# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Measure certified parallel transmission on a globally reserved exterior matching."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import fcntl
from hashlib import sha256
from importlib import import_module
import json
import subprocess
from time import monotonic

import numpy as np


sweep = import_module("native-four-wired-sweep-run")
replay, base, OUTPUT = sweep.replay, sweep.base, sweep.OUTPUT
SOURCE = base.SCRIPT/"native-four-parallel-port.cpp"
DESTINATION = OUTPUT/"native-four-parallel-port-result.json"
MASKS = sweep.MASKS
TYPES = ("mass","exterior","spin")
REGIONS = ("all","one","multiple","multiple_layers","disjoint_red_pair")
POLICIES = ("one_edge","up_to_two")
DIRECT = tuple(f"direct_{kind}_{mask}" for kind in TYPES for mask in MASKS)
PREFIX = ("Q0_exterior","Q0_distance_ge_2",*DIRECT,"reserved","retained_T_edges","direct_pairs","reveal_rounds")
STAGES = (4,8,16,32,64)
COUNTERS = ("pairs","one_pairs","multiple_pairs","multiple_layer_pairs","max_channels","max_layers","disjoint_red_pairs",
            *(f"ch_at_{l}" for l in STAGES),*(f"pairs_with_{i}_layers" for i in range(1,6)))
BLOCK = tuple(f"{region}_{kind}_{mask}" for region in REGIONS for kind in TYPES for mask in MASKS)+COUNTERS
COLUMNS = PREFIX+tuple(f"{policy}_{k}" for policy in POLICIES for k in BLOCK)


def build(frozen):
    baseline, digest = sweep.build(frozen)
    digest = sha256(SOURCE.read_bytes()+digest.encode()).hexdigest()[:16]
    folder = OUTPUT/"raw/native-four-parallel-port"/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/SOURCE.stem
    if not binary.is_file():
        pending=binary.with_suffix(".pending")
        cmd=("c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-Wno-unused-function",
             "-I",baseline.parent,"-I",frozen,"-I",base.SCRIPT,SOURCE,"-o",pending)
        subprocess.run(list(map(str,cmd)),check=True)
        pending.replace(binary)
    return binary,digest


def measure(binary,L,archive,source,prior,max_length,timeout):
    start=monotonic()
    group,reports=prior["group"],prior["reports_per_pair"]
    raw=binary.parent/f"R{L//2}-group{group:02d}-red{reports}-length{max_length}.bin"
    if not raw.is_file():
        pending=raw.with_suffix(".pending")
        cmd=(binary,L,archive["burn_per_chain"],archive["retained_per_chain"],*(c["SW"] for c in source["chains"]),
             OUTPUT/prior["plan"],pending,max_length)
        subprocess.run(list(map(str,cmd)),check=True,timeout=timeout)
        pending.replace(raw)
    old=np.fromfile(OUTPUT/prior["raw"],dtype="=f8").reshape(3,reports,42)
    rows=np.fromfile(raw,dtype="=f8").reshape(3,reports,8+len(COLUMNS))
    if not np.array_equal(rows[...,:8],old[...,:8]):
        raise ValueError("the original red or independent ordinary blue draw changed")
    data=rows[...,8:]
    if not np.isfinite(data).all() or np.any(data<0):
        raise ValueError("invalid parallel port score")
    diagnostics={}
    values={"Q0":data[...,:2], **{f"direct_{kind}":data[...,2+2*i:4+2*i] for i,kind in enumerate(TYPES)}}
    diagnostics["mean_geometry"]={name:float(data[...,8+i].mean()) for i,name in enumerate(PREFIX[8:])}
    positive={}
    for i,policy in enumerate(POLICIES):
        start_col=len(PREFIX)+i*len(BLOCK)
        block=data[...,start_col:start_col+len(BLOCK)]
        score=block[...,:30].reshape(3,reports,5,3,2)
        count=block[...,30:]
        if (not np.allclose(score[...,0,:,:],score[...,1,:,:]+score[...,2,:,:],rtol=2e-13,atol=2e-13)
                or np.any(score[...,3,:,:]>score[...,2,:,:]+2e-13) or np.any(score[...,4,:,:]>score[...,2,:,:]+2e-13)
                or np.any(score[...,1]>score[...,0]+2e-13) or np.any(score[...,1,:]>score[...,2,:]+2e-13)
                or np.any(count[...,0]!=count[...,1]+count[...,2]) or np.any(count[...,3]>count[...,2])
                or np.any(count[...,6]>count[...,2]) or np.any(count[...,12:].sum(axis=-1)!=count[...,0])):
            raise ValueError("port categories violated pair, layer, or magnetic nesting")
        diagnostics[policy]={name:int(count[...,j].max()) if name.startswith("max_") else int(count[...,j].sum())
                             for j,name in enumerate(COUNTERS)}
        for j,region in enumerate(REGIONS):
            for k,kind in enumerate(TYPES):
                key=f"{policy}_{region}_{kind}"
                values[key]=score[...,j,k,:]
                positive[key]=np.count_nonzero(score[...,j,k,:]>2e-14,axis=(0,1)).tolist()
    means={f"{name}_{mask}":value[...,j].mean(axis=1).tolist()
           for name,value in values.items() for j,mask in enumerate(MASKS)}
    return {"group":group,"reports_per_pair":reports,"elapsed_seconds":monotonic()-start,"raw":str(raw.relative_to(OUTPUT)),
            "prior_raw":prior["raw"],"plan":prior["plan"],"geometry":diagnostics,"positive_reports":positive,
            "scores_by_pair":means,"recolor_variance_by_pair":{name:[0.,0.,0.] for name in means}}


def summarize(rows,prior):
    summary=replay.summarize_with_archive(rows,prior)
    points,deleted=summary["estimates"],summary["leave_one_group_out"]
    W=points["W"]
    estimates={}
    for name in rows[0]["scores_by_pair"]:
        key=f"{name}_over_W"
        estimates[name]={"scaled":points[f"{name}_linear_K_lower_over_W"],
                         "paired_weighted_sum":replay.jackknife(points[key]["value"]*W["value"],(p[key]*p["W"] for p in deleted))}
    geometry={policy:{k:(max if k.startswith("max_") else sum)(g["geometry"][policy][k] for g in rows)
                     for k in COUNTERS} for policy in POLICIES}
    geometry["mean_geometry"]={name:float(np.mean([g["geometry"]["mean_geometry"][name] for g in rows])) for name in PREFIX[8:]}
    positive={name:np.sum([g["positive_reports"][name] for g in rows],axis=0).tolist() for name in rows[0]["positive_reports"]}
    return {"R":prior["R"],"L":prior["L"],"W":W,"reports_used":sum(3*g["reports_per_pair"] for g in rows),
            "groups":rows,"estimates":estimates,"geometry":geometry,"positive_reports":positive}


def main(workers,sizes,max_length,timeout):
    archive,saved=(json.loads(p.read_text()) for p in (base.ARCHIVE,base.DESTINATION))
    originals={(c["L"],g["group"]):g for c in archive["cases"] for g in c["raw"]}
    prior={c["L"]:c for c in saved["cases"] if c["R"] in sizes}
    frozen=(OUTPUT/saved["cases"][0]["raw"][0]["raw"]).parent
    binary,digest=build(frozen)
    destination=DESTINATION if max_length==2 else DESTINATION.with_name("native-four-parallel-port-one-edge-result.json")
    cases,groups={},{}
    start=monotonic()

    def save():
        with destination.with_suffix(".lock").open("a+b") as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            previous=json.loads(destination.read_text()) if destination.is_file() else {}
            merged={c["L"]:c for c in previous["cases"]} if previous.get("source_digest")==digest else {}
            merged.update(cases)
            report={"format":"native-four-parallel-port/1","source_digest":digest,"elapsed_seconds":monotonic()-start,
                    "archives":[base.ARCHIVE.name,base.DESTINATION.name],"maximum_reservoir_edges":max_length,
                    "forest":"Reserve all exterior x-edges from an even x site to the next x site across the torus. Reveal and contract all other exterior red FK opens. Inductively choose the lexicographic edge-index spanning forest before revealing its complement. Closed edges are deleted, open edges contracted, until the remaining unread quotient edges form T.",
                    "wire":"The independent ordinary blue FK supplies only genuinely open bonds touching the red root, including internal ones. Release dyadic within-block bonds, starting at side four. At every layer take their closure with the revealed D components. A distinct red witness forest is made by retaining only original incident bonds that join two current classes in release order.",
                    "candidate":"Use two distinct endpoint components with complementary passive window mass. Each storage path has two distinct red-wire relations: neither storage endpoint equals its respective marked component, and the two sides remain in different final wire classes. The release layer is the first layer with both relations. Count each qualifying physical path once at that layer. Remove every candidate using a main-path edge. With two-edge paths enabled, select edge-disjoint reservoirs in decreasing transmission in each length, using all qualifying one-edge paths first and breaking ties by edge ID.",
                    "score":"Each selected storage path transmits the product of its independent T rates. For each endpoint pair sum atanh(transmission) and take tanh. The output score is the original window mass times p(1-p)t/(1+pt) for the exterior contribution or (1-p^2)t/(1+pt) for the full spin expression. p is the main T path product or zero for distinct T components. Direct same-wire endpoint pairs are a separate evaluation at t=1. The disjoint-red subset uses a pair of chosen channels starting through distinct physical gates on both sides of the fixed red witness forest, taking the largest eligible two-channel strength.",
                    "normalization":"All displayed scales use the original red-weighted three-pairing sum times 2/(3W). Unscaled paired sums and four-group delete-one standard errors are also included. Counts are unweighted original-report geometry. Positive-report support uses an unscaled threshold of 2e-14.",
                    "raw_columns":[*saved["raw_head"],*COLUMNS],"cases":[merged[L] for L in sorted(merged)]}
            pending=destination.with_suffix(".pending")
            pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
            pending.replace(destination)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs={}
        for L,case in sorted(prior.items()):
            for row in case["raw"]:
                k=L,row["group"]
                jobs[pool.submit(measure,binary,L,archive,originals[k],row,max_length,timeout)]=L
        for job in as_completed(jobs):
            row,L=job.result(),jobs[job]
            groups.setdefault(L,{})[row["group"]]=row
            print(f"R{L//2} group {row['group']} verified in {row['elapsed_seconds']:.1f}s",flush=True)
            if len(groups[L])==4:
                used=[groups[L][g["group"]] for g in prior[L]["raw"]]
                cases[L]=summarize(used,prior[L])
                save()
                for policy in POLICIES:
                    for region in ("all","multiple","multiple_layers"):
                        e=cases[L]["estimates"]
                        names=[f"{policy}_{region}_{kind}_distance_ge_2" for kind in ("exterior","spin")]
                        print(f"R{L//2} {policy} {region} far "+" ".join(
                            f"{k.split('_distance')[0]}={e[k]['scaled']['value']:.7f}±{e[k]['scaled']['group_se']:.7f}"
                            for k in names),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,default=4)
    parser.add_argument("--size",type=int,nargs="+",choices=(8,16,32),default=(8,16,32))
    parser.add_argument("--max-length",type=int,choices=(1,2),default=2)
    parser.add_argument("--timeout",type=int,default=130)
    args=parser.parse_args()
    main(args.workers,args.size,args.max_length,args.timeout)
