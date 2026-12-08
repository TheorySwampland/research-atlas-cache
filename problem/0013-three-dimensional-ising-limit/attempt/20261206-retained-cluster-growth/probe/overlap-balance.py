"""Decompose matched-halo gains into joint fragments and cross-child contributions."""

import argparse
import csv
import gzip
import json
import math
import runpy
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from pathlib import Path
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
COLLAR=runpy.run_path(str(HERE/"overlap-collar.py"))
SIDES,CHAINS,FRAMES,PAIRS,IDENTITY,PARENTS=(COLLAR[k] for k in ("SIDES","CHAINS","FRAMES","PAIRS","IDENTITY","PARENTS"))
widths=COLLAR["widths"]
jackknife=COLLAR["jackknife"]
BULK=COLLAR["BULK"]
BANDS=("face","edge","corner")
MODES=("oracle","fixed")
CAPS=(1,2,4)
COMPONENTS=("y2",*(f"cross_{i}" for i in BANDS),*(f"one_{i}" for i in BANDS),"reassembly",
            "selection_loss","one_square","one_active","one_nonwinner","one_nonwinner_mass")
BASE=("baseline","child_H")
PARENT=("H","within","K2","truncated",*(f"{mode}_{k}" for mode in MODES for k in COMPONENTS),
        *(f"z{t}_square" for t in CAPS))
FIELDS=(*IDENTITY,*BASE,*(f"{p}_{k}" for p in PARENTS for k in PARENT))
ARCHIVE=HERE/"overlap-balance-rows.csv.gz"


def decode(stream,L=None):
    return [{k:L if k=="L" and L is not None else int(r[k]) for k in FIELDS} for r in csv.DictReader(stream)]


def build(directory):
    binary=directory/"overlap-balance"
    subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic",
                    HERE/"overlap-balance.cpp","-o",binary],check=True)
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


def validate(rows):
    with gzip.open(COLLAR["ARCHIVE"],"rt") as stream:
        prior={tuple(r[k] for k in IDENTITY):r for r in COLLAR["decode"](stream)}
    groups=defaultdict(list)
    for r in rows:
        ident=tuple(r[k] for k in IDENTITY)
        L,_,_,_,w=ident
        old=prior.pop(ident)
        k=[old[f"halo_child{i}"] for i in range(8)]
        fixed=min(range(8),key=lambda i:(-k[i],old[f"halo_rep{i}"]))
        B=r["baseline"]
        if (B,r["child_H"])!=(sum(x*x for x in k),old["halo_child_square_sum"]):
            raise ValueError(f"original child moment differs at {ident}")
        for p in PARENTS:
            prefix=p+"_"
            new=tuple(r[prefix+key] for key in ("H","within","K2","truncated","oracle_y2","fixed_y2"))
            old_values=tuple(old[prefix+key] for key in ("square","within","max_square","halo_y1_square",
                                                         "halo_oracle1_square"))+(old[prefix+f"halo_anchor{fixed}"]**2,)
            if new!=old_values:
                raise ValueError(f"collar parent histogram or anchor differs at {(ident,p)}")
            for mode in MODES:
                take=lambda key:r[f"{p}_{mode}_{key}"]
                X=sum(take("cross_"+i) for i in BANDS)
                Xa=sum(take("one_"+i) for i in BANDS)
                G,A=take("reassembly"),take("selection_loss")
                if not (take("y2")-B==X+G-A and take("one_square")-B==Xa-A and
                        0<=Xa<=X and G>=0 and A>=0 and 0<=take("one_nonwinner")<=take("one_active")<=8):
                    raise ValueError(f"cross-child identity or compatibility failed at {(ident,p,mode)}")
            if not (r[prefix+"truncated"]<=r[prefix+"z1_square"]<=r[prefix+"z2_square"]<=
                    r[prefix+"z4_square"]<=r[prefix+"oracle_y2"]<=r[prefix+"K2"]<=r[prefix+"H"]):
                raise ValueError(f"fragment capacity does not refine scoring at {(ident,p)}")
        groups[L,w].append(r)
    if prior:
        raise ValueError("previous collar windows are missing")
    return groups


def summarize(rows):
    groups=validate(rows)

    @cache
    def means(L,w,kept):
        selected=[r for r in groups[L,w] if r["left"] in kept and r["right"] in kept]
        n=len(selected)
        keys=(*BASE,*(f"{p}_{k}" for p in PARENTS for k in PARENT))
        result={k:sum(r[k] for r in selected)/n for k in keys}
        for p in PARENTS:
            for mode in MODES:
                k=f"{p}_{mode}_"
                result[k+"one_mass"]=sum(math.isqrt(r[k+"one_square"]) for r in selected)/n
        return result

    def metric(m):
        output={"B":m["baseline"],"child_H":m["child_H"]}
        B=m["baseline"]
        for p in PARENTS:
            pref=p+"_"
            C=m[pref+"H"]-m["child_H"]
            part={"C":C,"K2":m[pref+"K2"],"H":m[pref+"H"],
                  "old_gain_over_C":(m[pref+"truncated"]-B)/C}
            Y=m[pref+"oracle_y2"]
            for t in CAPS:
                Z=m[pref+f"z{t}_square"]
                part |= {f"z{t}_gain_over_C":(Z-B)/C,f"z{t}_square_over_Y2":Z/Y,
                         f"z{t}_missing_over_C":(Y-Z)/C}
            for mode in MODES:
                s=pref+mode+"_"
                X=sum(m[s+"cross_"+k] for k in BANDS)
                Xa=sum(m[s+"one_"+k] for k in BANDS)
                G,L=m[s+"reassembly"],m[s+"selection_loss"]
                scores={
                    "gain_over_C":(m[s+"y2"]-B)/C,"cross_over_C":X/C,"one_cross_over_C":Xa/C,
                    "reassembly_over_C":G/C,"loss_over_C":L/C,"within_net_over_C":(G-L)/C,
                    "one_gain_over_C":(m[s+"one_square"]-B)/C,"cross_removed_by_cap_over_C":(X-Xa)/C,
                    "cross_share_before_loss":X/(X+G),"one_cross_over_cross":Xa/X,
                    "nonwinner_child_share":m[s+"one_nonwinner"]/m[s+"one_active"],
                    "nonwinner_mass_share":m[s+"one_nonwinner_mass"]/m[s+"one_mass"],
                    "face_over_B":m[s+"cross_face"]/B,
                    "one_face_over_B":m[s+"one_face"]/B,
                }
                for k in BANDS:
                    scores |= {f"{k}_over_C":m[s+"cross_"+k]/C,
                               f"one_{k}_over_C":m[s+"one_"+k]/C,
                               f"{k}_cross_share":m[s+"cross_"+k]/X}
                for channel in ("cross", "one"):
                    face=m[s+channel+"_face"]
                    edge=m[s+channel+"_edge"]
                    corner=m[s+channel+"_corner"]
                    for name,part_sum in (("face",face),("face_edge",face+edge),("all",face+edge+corner)):
                        scores[f"{channel}_{name}_minus_loss_over_C"]=(part_sum-L)/C
                part |= {mode+"_"+k:v for k,v in scores.items()}
            output |= {pref+k:v for k,v in part.items()}
        return output

    def estimate(dimensions,read):
        @cache
        def result(groups):
            return metric(read(dict(groups)))
        def value(g,name):
            return result(tuple((L,tuple(g[L])) for L in dimensions))[name]
        whole={L:CHAINS for L in dimensions}
        return {k:jackknife(dimensions,lambda g:value(g,k)) for k in metric(read(whole))}

    def matched(groups):
        series=[(means(L,L//4,tuple(groups[L])),(L//4)**3) for L in SIDES]
        # Equal weight to the per-volume mean at each host, including after chain deletion.
        return {k:sum(s[k]/volume for s,volume in series)/len(series) for k in series[0][0]}

    return {"original_frames":len(SIDES)*len(CHAINS)*FRAMES,"pair_windows":len(rows),
            "scales":{L:{w:estimate((L,),lambda g:means(L,w,tuple(g[L]))) for w in widths(L)} for L in SIDES},
            "pooled_matched_per_volume":estimate(SIDES,matched)}


def write(rows):
    result=summarize(rows)
    with gzip.open(ARCHIVE,"wt",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE/"overlap-balance-result.json").write_text(json.dumps(result,indent=2)+"\n")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spins",type=Path)
    parser.add_argument("--labels",type=Path)
    parser.add_argument("--aggregate",type=Path)
    args=parser.parse_args()
    if args.aggregate is not None and args.spins is None and args.labels is None:
        with gzip.open(args.aggregate,"rt") as stream:
            print(json.dumps(summarize(decode(stream)),indent=2))
        return
    if args.spins is None or args.labels is None or args.aggregate is not None:
        parser.error("supply --spins and --labels together, or --aggregate")
    with TemporaryDirectory(prefix="overlap-balance-") as tmp, ThreadPoolExecutor(len(SIDES)) as pool:
        directory=Path(tmp)
        binary=build(directory)
        rows=[r for part in pool.map(lambda L:replay(binary,directory,args.spins,args.labels,L),SIDES) for r in part]
    write(rows)


if __name__=="__main__":
    main()
