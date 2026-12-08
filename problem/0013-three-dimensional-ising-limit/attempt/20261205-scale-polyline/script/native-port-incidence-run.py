# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Screen full exterior clusters for the necessary two-frontier port incidences."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
from importlib import import_module
import json
import subprocess
from time import monotonic

import numpy as np


sweep=import_module("native-four-wired-sweep-run")
replay,base,OUTPUT=sweep.replay,sweep.base,sweep.OUTPUT
SOURCE=base.SCRIPT/"native-port-incidence.cpp"
DESTINATION=OUTPUT/"native-port-incidence-result.json"
SCORES=("Q0","wide_ge1","wide_ge2","two_classes_ge1","two_classes_ge2","four_distinct_ge2")
COLUMNS=SCORES+tuple(f"{k}_eligible_clusters" for k in SCORES)


def build(frozen):
    baseline,digest=sweep.build(frozen)
    digest=sha256(SOURCE.read_bytes()+digest.encode()).hexdigest()[:16]
    folder=OUTPUT/"raw/native-port-incidence"/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary=folder/SOURCE.stem
    if not binary.is_file():
        pending=binary.with_suffix(".pending")
        cmd=("c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-Wno-unused-function",
             "-I",baseline.parent,"-I",frozen,"-I",base.SCRIPT,SOURCE,"-o",pending)
        subprocess.run(list(map(str,cmd)),check=True)
        pending.replace(binary)
    return binary,digest


def measure(binary,L,archive,source,prior,reference,fields,timeout):
    start=monotonic()
    group,reports=prior["group"],prior["reports_per_pair"]
    raw=binary.parent/f"R{L//2}-group{group:02d}-red{reports}.bin"
    if not raw.is_file():
        pending=raw.with_suffix(".pending")
        cmd=(binary,L,archive["burn_per_chain"],archive["retained_per_chain"],*(c["SW"] for c in source["chains"]),
             OUTPUT/prior["plan"],pending)
        subprocess.run(list(map(str,cmd)),check=True,timeout=timeout)
        pending.replace(raw)

    archived=np.fromfile(OUTPUT/reference["raw"],dtype="=f8").reshape(3,reports,len(fields))
    data=np.fromfile(raw,dtype="=f8").reshape(3,reports,8+len(COLUMNS))
    if not np.array_equal(data[...,:8],archived[...,:8]):
        raise ValueError("an original red or independent blue frame changed")
    scores=data[...,8:8+len(SCORES)]
    counts=data[...,8+len(SCORES):]
    expected=archived[...,fields.index("I_D_distance_ge_2")]
    if not np.allclose(scores[...,0],expected,rtol=2e-13,atol=2e-14):
        raise ValueError("the original far exterior Q0 did not close")
    broad, narrow=([0,1,2],[0,1,3,4,5])
    if (not np.isfinite(data).all() or np.any(scores<0) or np.any(counts<0) or
            np.any(np.diff(scores[...,broad],axis=-1)>2e-13) or np.any(np.diff(scores[...,narrow],axis=-1)>2e-13) or
            np.any(scores[...,4]>scores[...,2]+2e-13) or np.any(np.diff(counts[...,broad],axis=-1)>0) or
            np.any(np.diff(counts[...,narrow],axis=-1)>0) or np.any(counts[...,4]>counts[...,2])):
        raise ValueError("the incidence filters were not nested")
    return {"group":group,"reports_per_pair":reports,"elapsed_seconds":monotonic()-start,
            "raw":str(raw.relative_to(OUTPUT)),"plan":prior["plan"],"Q0_reference":reference["raw"],
            "max_Q0_difference":float(np.max(np.abs(expected-scores[...,0]))),
            "scores_by_pair":dict(zip(SCORES,scores.mean(axis=1).T.tolist(),strict=True)),
            "recolor_variance_by_pair":{k:[0.,0.,0.] for k in SCORES},
            "positive_reports":dict(zip(SCORES,np.count_nonzero(scores>0,axis=(0,1)).tolist(),strict=True)),
            "eligible_cluster_occurrences":dict(zip(SCORES,counts.sum(axis=(0,1)).astype(int).tolist(),strict=True))}


def summarize(rows,prior):
    result=replay.summarize_with_archive(rows,prior)
    points,omissions=result["estimates"],result["leave_one_group_out"]
    Q=points["Q0_over_W"]["value"]
    W=points["W"]
    estimates={}
    for k in SCORES:
        key=f"{k}_over_W"
        a=points[key]["value"]
        estimates[k]={"scaled":points[f"{k}_linear_K_lower_over_W"],
                      "unscaled_sum":replay.jackknife(a*W["value"],(p[key]*p["W"] for p in omissions)),
                      "share_of_Q0":replay.jackknife(a/Q,(p[key]/p["Q0_over_W"] for p in omissions)),
                      "positive_reports":sum(g["positive_reports"][k] for g in rows),
                      "eligible_cluster_occurrences":sum(g["eligible_cluster_occurrences"][k] for g in rows)}
    return {"R":prior["R"],"L":prior["L"],"W":W,"reports_used":sum(3*g["reports_per_pair"] for g in rows),
            "estimates":estimates,"groups":rows,"max_Q0_difference":max(g["max_Q0_difference"] for g in rows)}


def main(workers,timeout):
    archive,old,reference=(json.loads(p.read_text()) for p in (base.ARCHIVE,base.DESTINATION,sweep.REWEIGHT))
    sources={(c["L"],g["group"]):g for c in archive["cases"] for g in c["raw"]}
    prior={c["L"]:c for c in old["cases"]}
    refs={(c["L"],g["group"]):g for c in reference["cases"] for g in c["groups"]}
    frozen=(OUTPUT/old["cases"][0]["raw"][0]["raw"]).parent
    binary,digest=build(frozen)
    start=monotonic()
    cases,groups={},{}

    def save():
        report={"format":"native-port-incidence/1","source_digest":digest,"elapsed_seconds":monotonic()-start,
                "archives":[base.ARCHIVE.name,base.DESTINATION.name,sweep.REWEIGHT.name],
                "law":"Use the full red D exterior FK and only the open incident bonds of the independent ordinary blue H-FK. The final true red partition is the connectivity of these incident bonds by themselves. A port is a distinct exterior lattice site in that partition. Never sample or split the passive endpoints.",
                "screen":"In each full exterior C with positive product of the two passive window masses restricted to distance at least two, count distinct other full exterior clusters B sharing two distinct port assignments. Broad incidence can use one common true red class if both C and B have at least two distinct ports in that class, and can reuse a red class across different B. Two-class incidence needs two common true red classes for each B. The four-class screen requires two distinct B whose respective two labels can all be chosen different. This is equivalent to the two shared-label sets each having size at least two and union size at least four. Sum g(C)h(C) once per eligible C.",
                "normalization":"Weighted sums use the original red pair weights. Scaled values multiply this three-pairing sum by 2/(3W); the shares divide each weighted sum by the weighted far Q0. Four-group paired delete-one errors recompute the normalization. There is no additional endpoint-sampling error.",
                "raw_columns":[*old["raw_head"],*COLUMNS],"cases":[cases[k] for k in sorted(cases)]}
        pending=DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
        pending.replace(DESTINATION)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs={}
        for L,c in sorted(prior.items()):
            for row in c["raw"]:
                key=L,row["group"]
                jobs[pool.submit(measure,binary,L,archive,sources[key],row,refs[key],reference["raw_columns"],timeout)]=L
        for job in as_completed(jobs):
            row,L=job.result(),jobs[job]
            groups.setdefault(L,{})[row["group"]]=row
            print(f"R{L//2} group {row['group']} verified in {row['elapsed_seconds']:.1f}s",flush=True)
            if len(groups[L])==4:
                rows=[groups[L][g["group"]] for g in prior[L]["raw"]]
                cases[L]=summarize(rows,prior[L])
                save()
                for key,e in cases[L]["estimates"].items():
                    x,s=e["scaled"],e["share_of_Q0"]
                    print(f"R{L//2} {key} {x['value']:.8g}±{x['group_se']:.5g}, "
                          f"Q0 share {s['value']:.8g}±{s['group_se']:.5g}, {e['positive_reports']} positive reports",flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,default=4)
    parser.add_argument("--timeout",type=int,default=80)
    args=parser.parse_args()
    main(args.workers,args.timeout)
