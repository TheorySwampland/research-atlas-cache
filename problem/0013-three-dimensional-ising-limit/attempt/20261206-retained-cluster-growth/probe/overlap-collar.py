"""Compare equally padded parent and child overlap targets on the original FK masks."""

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

HERE = Path(__file__).resolve().parent
INHERIT = runpy.run_path(str(HERE/"overlap-inheritance.py"))
BULK = INHERIT["BULK"]
SIDES, CHAINS, FRAMES, PAIRS, IDENTITY = (INHERIT[k] for k in ("SIDES","CHAINS","FRAMES","PAIRS","IDENTITY"))
jackknife = INHERIT["jackknife"]
MODES, PARENTS = ("free","halo"), ("union","parent")
CHILD = ("child_square_sum", *(f"{key}{i}" for i in range(8) for key in ("child","rep")))
ANCHOR = (*(f"anchor{i}" for i in range(8)), "oracle1_square", "y1_square")
PARENT = ("max_square", "square", "within")
FIELDS = (*IDENTITY, *(f"{p}_{k}" for p in PARENTS for k in
          (*PARENT, *(f"{c}_{x}" for c in MODES for x in ANCHOR))),
          *(f"{c}_{k}" for c in MODES for k in CHILD))
ARCHIVE = HERE/"overlap-collar-rows.csv.gz"


def widths(L):
    return tuple(w for w in (8,16,32,64) if 2*w <= L//2)


def decode(stream, L=None):
    return [{k: L if k == "L" and L is not None else int(row[k]) for k in FIELDS}
            for row in csv.DictReader(stream)]


def build(directory):
    binary=directory/"overlap-collar"
    subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic",
                    HERE/"overlap-collar.cpp","-o",binary],check=True)
    return binary


def replay(binary, directory, spins, labels, L):
    files=[]
    for c in CHAINS:
        source=BULK["ENERGY"]["spin_path"](spins,L,c)
        label=labels/f"labels-{L}-{c}.bin"
        if source.stat().st_size != FRAMES*L**3 or label.stat().st_size != FRAMES*2*min(64,L//2)**3*4:
            raise ValueError(f"invalid retained file length at {(L,c)}")
        if BULK["ENERGY"]["audit_path"](spins,L,c).exists():
            BULK["ENERGY"]["verify_capture"](spins,L,c,FRAMES)
        files.extend((source,label))
    out=directory/f"rows-{L}.csv"
    seeds="".join(f"{BULK['seed'](L,c,frame)}\n" for frame in range(FRAMES) for c in CHAINS)
    subprocess.run([binary,str(L),str(FRAMES),str(BULK["BETA"]),out,*files],text=True,input=seeds,check=True)
    with out.open() as stream:
        return decode(stream,L)


def assess(rows):
    with gzip.open(INHERIT["ARCHIVE"],"rt") as stream:
        old={tuple(r[k] for k in IDENTITY):r for r in INHERIT["decode"](stream)}
    expected={(L,frame,a,b,w) for L in SIDES for frame in range(FRAMES) for a,b in PAIRS for w in widths(L)}
    if len(rows) != len(expected) or {tuple(r[k] for k in IDENTITY) for r in rows} != expected:
        raise ValueError("incomplete or duplicate retained frame measurements")
    groups=defaultdict(list)
    for r in rows:
        ident=tuple(r[k] for k in IDENTITY)
        L,_,_,_,w=ident
        h=r["halo_child_square_sum"]
        if not w**3 <= r["free_child_square_sum"] <= h <= r["union_within"] <= r["union_square"] <= r["parent_square"]:
            raise ValueError(f"child and parent histograms do not refine one another at {ident}")
        for mode in MODES:
            k=[r[f"{mode}_child{i}"] for i in range(8)]
            reps=[r[f"{mode}_rep{i}"] for i in range(8)]
            if mode == "free" and any(x != old[ident][f"child{i}_max"] for i,x in enumerate(k)):
                raise ValueError(f"the free reference differs from the prior ranking at {ident}")
            if not (sum(x*x for x in k) <= r[f"{mode}_child_square_sum"] and
                    all(0 <= x < w**3 for x in reps) and all(0 < x <= (w//2)**3 for x in k)):
                raise ValueError(f"invalid child mass or representative at {(ident,mode)}")
            for p in PARENTS:
                m=[r[f"{p}_{mode}_anchor{i}"] for i in range(8)]
                oracle=r[f"{p}_{mode}_oracle1_square"]
                if not (all(x <= y for x,y in zip(k,m)) and max(m)**2 == oracle
                        and r[f"{p}_{mode}_y1_square"] <= oracle <= r[f"{p}_max_square"]):
                    raise ValueError(f"anchor population or oracle mismatch at {(ident,mode,p)}")
        if 2*w == L//2:
            matched={f"parent_{k}":f"cropped_{k}" for k in PARENT}
            matched |= {f"parent_free_anchor{i}":f"cropped_anchor{i}_mass" for i in range(8)}
            matched |= {"parent_free_oracle1_square":"cropped_oracle1_square", "parent_free_y1_square":"cropped_y_square1"}
            if any(r[k] != old[ident][v] for k,v in matched.items()):
                raise ValueError(f"the matched parent halo differs from its prior crop at {ident}")
        groups[L,w].append(r)
    return groups


def summarize(rows):
    groups=assess(rows)

    @cache
    def read(L,w,kept):
        chosen=[r for r in groups[L,w] if r["left"] in kept and r["right"] in kept]
        n=len(chosen)
        def avg(k): return sum(r[k] for r in chosen)/n
        means={f"{p}_{k}":avg(f"{p}_{k}") for p in PARENTS for k in PARENT}
        means["union_K2_over_parent_K2"]=means["union_max_square"]/means["parent_max_square"]
        means["union_H_over_parent_H"]=means["union_square"]/means["parent_square"]
        for c in MODES:
            selections=[]
            for r in chosen:
                k=[r[f"{c}_child{i}"] for i in range(8)]
                i=min(range(8),key=lambda i:(-k[i],r[f"{c}_rep{i}"]))
                squared=[x*x for x in k]
                selections.append((r,i,squared,math.sqrt(sum(squared))))
            sum_B=sum(sum(sq) for _,_,sq,_ in selections)
            B=sum_B/n
            child_H=avg(f"{c}_child_square_sum")
            means |= {f"{c}_B":B, f"{c}_child_H":child_H}
            for p in PARENTS:
                prefix=f"{p}_{c}_"
                M2=sum(r[f"{prefix}anchor{i}"]**2 for r,i,_,_ in selections)/n
                lin=math.fsum(r[f"{prefix}anchor{i}"]*root for r,i,_,root in selections)/sum_B
                weighted=math.fsum(sum(q*r[f"{prefix}anchor{i}"] for i,q in enumerate(squares))/root
                                   for r,_,squares,root in selections)/sum_B
                oracle=avg(prefix+"oracle1_square")
                y1=avg(prefix+"y1_square")
                gain_H=means[f"{p}_square"]-child_H
                part={
                    "M2":M2, "oracle":oracle, "Y1_2":y1,
                    "K2_over_B":means[f"{p}_max_square"]/B, "M2_over_B":M2/B,
                    "Y1_2_over_B":y1/B, "oracle_over_B":oracle/B,
                    "linear":lin,"linear_square":lin**2,
                    "weighted":weighted,"weighted_square":weighted**2,
                    "H_gain":gain_H,"M2_gain":M2-B,"oracle_gain":oracle-B,
                    "linear_certificate_mass":lin**2*B,
                    "weighted_certificate_mass":weighted**2*B,
                }
                means |= {prefix+k:v for k,v in part.items()}
        means["B_halo_over_free"]=means["halo_B"]/means["free_B"]
        for p in PARENTS:
            for k in ("K2_over_B","M2_over_B","Y1_2_over_B","oracle_over_B","linear_square","weighted_square"):
                means[f"{p}_halo_minus_free_{k}"]=means[f"{p}_halo_{k}"]-means[f"{p}_free_{k}"]
        for c in MODES:
            for k in ("M2_over_B","linear_square","weighted_square","oracle_over_B"):
                means[f"{c}_parent_minus_union_{k}"]=means[f"parent_{c}_{k}"]-means[f"union_{c}_{k}"]
        return means

    def field(g,L,w,k):
        return read(L,w,tuple(g[L]))[k]

    def ratio(dims, numerator, denominator):
        full={L:list(CHAINS) for L in dims}
        n,d=numerator(full),denominator(full)
        drops=[denominator(full | {L:[c for c in CHAINS if c!=drop]}) for L in dims for drop in CHAINS]
        d_min,d_max=min([d,*drops]),max([d,*drops])
        point={"mean": n/d if d else None,"chain_se":None,
               "denominator_min":d_min,"denominator_max":d_max}
        # Keep raw gain estimates if the denominator can cross or touch zero.
        if d_min > 0:
            point |= jackknife(dims,lambda g:numerator(g)/denominator(g))
        return point

    def scale(L,w):
        dims=(L,)
        keys=read(L,w,tuple(CHAINS))
        output={k:jackknife(dims,lambda g:field(g,L,w,k)) for k in keys}
        for p in PARENTS:
            for c in MODES:
                for label in ("M2","oracle"):
                    prefix=f"{p}_{c}_"
                    output[f"{prefix}{label}_net_capture"]=ratio(dims,lambda g:field(g,L,w,prefix+label+"_gain"),
                                                               lambda g:field(g,L,w,prefix+"H_gain"))
        return output

    def step(L,w,L0,w0):
        dims=(L,) if L==L0 else (L,L0)
        def parent(g,key): return field(g,L,w,key)
        def reference(g,key): return 8*field(g,L0,w0,key)
        units=lambda g:reference(g,"parent_max_square")
        h_gain=lambda g:parent(g,"parent_square")-reference(g,"parent_square")
        output={"L":L,"w":w,"previous_L":L0,"previous_w":w0}
        output["H_gain"]=jackknife(dims,h_gain)
        output["reference_8K2"]=jackknife(dims,units)
        output["reference_8H"]=jackknife(dims,lambda g:reference(g,"parent_square"))
        output["parent_K2_over_reference"]=jackknife(dims,lambda g:parent(g,"parent_max_square")/units(g))
        for c in MODES:
            output[f"{c}_B_over_reference"]=jackknife(dims,lambda g:parent(g,f"{c}_B")/units(g))
            for p in PARENTS:
                prefix=f"{p}_{c}_"
                for k in ("M2","oracle","Y1_2","linear_certificate_mass","weighted_certificate_mass"):
                    output[f"{prefix}{k}_over_reference"]=jackknife(dims,lambda g:parent(g,prefix+k)/units(g))
                if p == "parent":
                    for k in ("M2","oracle"):
                        gain=lambda g:parent(g,prefix+k)-units(g)
                        output[f"{prefix}{k}_gain"]=jackknife(dims,gain)
                        output[f"{prefix}{k}_net_capture"]=ratio(dims,gain,h_gain)
        return output

    return {
        "original_frames":len(SIDES)*len(CHAINS)*FRAMES,"pair_windows":len(rows),
        "scales":{L:{w:scale(L,w) for w in widths(L)} for L in SIDES},
        "matched_scale_step":{f"{L//8}_to_{L//4}":step(L,L//4,L//2,L//8) for L in SIDES if L//2 in SIDES},
        "fixed_host_scale_step":{L:{f"{w0}_to_{w}":step(L,w,L,w0)
                                   for w0,w in zip(widths(L),widths(L)[1:])} for L in SIDES},
    }


def write(rows):
    summary=summarize(rows)
    with gzip.open(ARCHIVE,"wt",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE/"overlap-collar-result.json").write_text(json.dumps(summary,indent=2)+"\n")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spins",type=Path,help="verified retained native spin capture")
    parser.add_argument("--labels",type=Path,help="retained native FK labels")
    parser.add_argument("--aggregate",type=Path,help="summarize a retained integer archive")
    args=parser.parse_args()
    if args.aggregate is not None and args.spins is None and args.labels is None:
        with gzip.open(args.aggregate,"rt") as stream:
            print(json.dumps(summarize(decode(stream)),indent=2))
        return
    if args.spins is None or args.labels is None or args.aggregate is not None:
        parser.error("supply --spins and --labels together, or --aggregate")
    with TemporaryDirectory(prefix="overlap-collar-") as tmp, ThreadPoolExecutor(len(SIDES)) as pool:
        directory=Path(tmp)
        binary=build(directory)
        rows=[row for part in pool.map(lambda L:replay(binary,directory,args.spins,args.labels,L),SIDES) for row in part]
    write(rows)


if __name__ == "__main__":
    main()
