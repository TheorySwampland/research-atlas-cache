"""Evaluate adjacent binary merges of fixed FK union labels."""

import argparse
import csv
import gzip
import json
import runpy
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from pathlib import Path
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
BALANCE=runpy.run_path(str(HERE/"overlap-balance.py"))
SIDES,CHAINS,FRAMES,IDENTITY,widths,jackknife,BULK=(
    BALANCE[k] for k in ("SIDES","CHAINS","FRAMES","IDENTITY","widths","jackknife","BULK")
)
NODE=("base","true","heavy","best","Sgain","tau_num","eta_num")
COUNTS=("K2","leaf_K2","H","leaf_H",*(f"stage{i}_{k}" for i in range(3) for k in NODE))
PRIOR=("baseline","child_H","oracle_y2")
FIELDS=(*IDENTITY,*COUNTS,*PRIOR)
ARCHIVE=HERE/"overlap-binary-rows.csv.gz"


def decode(stream,L=None):
    fields=FIELDS if L is None else (*IDENTITY,*COUNTS)
    return [{k:L if k=="L" and L is not None else int(r[k]) for k in fields} for r in csv.DictReader(stream)]


def build(directory):
    binary=directory/"overlap-binary"
    subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic",
                    HERE/"overlap-binary.cpp","-o",binary],check=True)
    return binary


def replay(binary,directory,spins,labels,L):
    files=[]
    for c in CHAINS:
        source=BULK["ENERGY"]["spin_path"](spins,L,c)
        label=labels/f"labels-{L}-{c}.bin"
        if source.stat().st_size!=FRAMES*L**3 or label.stat().st_size!=FRAMES*2*min(64,L//2)**3*4:
            raise ValueError(f"invalid retained file length at {(L,c)}")
        if BULK["ENERGY"]["audit_path"](spins,L,c).exists():
            BULK["ENERGY"]["verify_capture"](spins,L,c,FRAMES)
        files.extend((source,label))
    out=directory/f"rows-{L}.csv"
    seeds="".join(f"{BULK['seed'](L,c,frame)}\n" for frame in range(FRAMES) for c in CHAINS)
    subprocess.run([binary,str(L),str(FRAMES),str(BULK["BETA"]),out,*files],text=True,input=seeds,check=True)
    with out.open() as stream:
        return decode(stream,L)


def attach_and_verify(rows):
    with gzip.open(BALANCE["ARCHIVE"],"rt") as stream:
        prior={tuple(r[k] for k in IDENTITY):r for r in BALANCE["decode"](stream)}
    groups=defaultdict(list)
    for r in rows:
        ident=tuple(r[k] for k in IDENTITY)
        L,_,_,_,w=ident
        old=prior.pop(ident)
        if (r["K2"],r["H"],r["leaf_H"])!=(old["union_K2"],old["union_H"],old["union_within"]):
            raise ValueError(f"original union histogram differs at {ident}")
        original={"baseline":old["baseline"],"child_H":old["child_H"],"oracle_y2":old["union_oracle_y2"]}
        if any(r[k]!=v for k,v in original.items() if k in r):
            raise ValueError(f"stored replay baseline differs at {ident}")
        r.update(original)
        if not (r["leaf_K2"]>=r["baseline"] and r["leaf_H"]>=r["child_H"]):
            raise ValueError(f"a child lost mass in the union at {ident}")
        if sum(r[f"stage{i}_true"] for i in range(3))!=6*(r["K2"]-r["leaf_K2"]):
            raise ValueError(f"the true square changes do not telescope at {ident}")
        if sum(r[f"stage{i}_Sgain"] for i in range(3))!=6*(r["H"]-r["leaf_H"]):
            raise ValueError(f"the bubble increments do not telescope at {ident}")
        groups[L,w].append(r)
    if prior:
        raise ValueError("previous union windows are missing")
    return groups


def summarize(rows):
    grouped=attach_and_verify(rows)

    @cache
    def means(L,w,kept):
        chosen=[r for r in grouped[L,w] if r["left"] in kept and r["right"] in kept]
        return {k:sum(q[k] for q in chosen)/len(chosen)/(6 if k.startswith("stage") else 1)
                for k in (*COUNTS,*PRIOR)}

    def score(m):
        leaf_gain=m["leaf_K2"]-m["baseline"]
        leaf_H=m["leaf_H"]-m["child_H"]
        C=m["H"]-m["child_H"]
        total={k:sum(m[f"stage{i}_{k}"] for i in range(3)) for k in NODE}
        S=total["Sgain"]
        result={
            "C":C,"S":S,"leaf_gain":leaf_gain,"leaf_bubble":leaf_H,
            "S_over_C":S/C,"leaf_gain_over_C":leaf_gain/C,"leaf_bubble_over_C":leaf_H/C,
            "leaf_gain_over_leaf_bubble":leaf_gain/leaf_H,
            "true_with_leaf_over_C":(m["K2"]-m["baseline"])/C,
            "older_eight_winner_over_C":(m["oracle_y2"]-m["baseline"])/C,
        }
        stages={f"stage{i}":{k:m[f"stage{i}_{k}"] for k in NODE} for i in range(3)}
        for name,part in (stages | {"total":total}).items():
            base,bubble=(part[k] for k in ("base","Sgain"))
            tau,eta=(part[k]/base for k in ("tau_num","eta_num"))
            threshold=2*tau+eta
            random=(2*part["tau_num"]+part["eta_num"]-base)/2
            out=part | {"tau":tau,"eta":eta,"threshold":threshold,"random":random,
                        "Sgain_share":bubble/S,"Sgain_over_C":bubble/C}
            for metric,gain in (("true",part["true"]),("heavy",part["heavy"]),("best",part["best"]),
                                ("random",random),("best_minus_heavy",part["best"]-part["heavy"]),
                                ("true_minus_best",part["true"]-part["best"])):
                out |= {f"{metric}_over_own_S":gain/bubble,f"{metric}_over_S":gain/S,f"{metric}_over_C":gain/C}
            result |= {f"{name}_{k}":v for k,v in out.items()}
        for metric in ("heavy","best"):
            result[f"{metric}_with_leaf_over_C"]=(total[metric]+leaf_gain)/C
        return result

    def estimate(dimensions,read):
        @cache
        def data(groups):
            return score(read(dict(groups)))
        def value(g,key):
            return data(tuple((L,tuple(g[L])) for L in dimensions))[key]
        main={L:CHAINS for L in dimensions}
        return {k:jackknife(dimensions,lambda g:value(g,k)) for k in score(read(main))}

    def matched(g):
        values=[(means(L,L//4,tuple(g[L])),(L//4)**3) for L in SIDES]
        return {k:sum(s[k]/volume for s,volume in values)/len(values) for k in (*COUNTS,*PRIOR)}

    return {"original_frames":len(SIDES)*len(CHAINS)*FRAMES,"pair_windows":len(rows),
            "scales":{L:{w:estimate((L,),lambda g:means(L,w,tuple(g[L]))) for w in widths(L)} for L in SIDES},
            "pooled_matched_per_volume":estimate(SIDES,matched)}


def write(rows):
    result=summarize(rows)
    with gzip.open(ARCHIVE,"wt",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE/"overlap-binary-result.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spins",type=Path)
    parser.add_argument("--labels",type=Path)
    parser.add_argument("--aggregate",type=Path)
    args=parser.parse_args()
    if args.aggregate is not None and args.spins is None and args.labels is None:
        with gzip.open(args.aggregate,"rt") as stream:
            print(json.dumps(summarize(decode(stream)),indent=2,sort_keys=True))
        return
    if args.spins is None or args.labels is None or args.aggregate is not None:
        parser.error("supply --spins and --labels together, or --aggregate")
    with TemporaryDirectory(prefix="overlap-binary-") as tmp,ThreadPoolExecutor(len(SIDES)) as pool:
        directory=Path(tmp)
        binary=build(directory)
        rows=[r for part in pool.map(lambda L:replay(binary,directory,args.spins,args.labels,L),SIDES) for r in part]
    write(rows)


if __name__=="__main__":
    main()
