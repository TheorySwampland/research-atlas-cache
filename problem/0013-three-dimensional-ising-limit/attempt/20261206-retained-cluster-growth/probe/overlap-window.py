"""Measure two-window overlap after independent single-cluster selection."""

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
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
BRIDGE=runpy.run_path(str(HERE/"overlap-bridge.py"))
BULK=BRIDGE["BULK"]
SIDES,CHAINS,FRAMES,PAIRS,SCOPES=(BULK[k] for k in ("SIDES","CHAINS","FRAMES","PAIRS","SCOPES"))
widths=BULK["widths"]
jackknife=BULK["RANK"]["jackknife"]
SINGLE_ID=("L","sample","chain","w","scope","axis")
PAIR_ID=(*BRIDGE["IDENTITY"],"axis")
SINGLE=("R","T","H_U","H_V","X","winning_a","winning_b","label","first")
PAIR=("square","selected","best","total","selected_a","selected_b","selected_left","selected_right")
CARTESIAN_ID=("L","w","scope","axis","left","right")
CARTESIAN=("selected_sum","aligned_sum")
SINGLE_ARCHIVE=HERE/"overlap-window-single-rows.csv.gz"
PAIR_ARCHIVE=HERE/"overlap-window-pair-rows.csv.gz"
CARTESIAN_ARCHIVE=HERE/"overlap-window-cartesian-rows.csv.gz"


def decode(stream,fields,L=None):
    return [{k:L if k=="L" and L is not None else row[k] if k=="scope" else int(row[k]) for k in fields}
            for row in csv.DictReader(stream)]


def build(directory):
    binary=directory/"overlap-window"
    subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic",
                    HERE/"overlap-window.cpp","-o",binary],check=True)
    return binary


def replay(binary,directory,labels,L):
    files=[labels/f"labels-{L}-{c}.bin" for c in CHAINS]
    if any(path.stat().st_size!=FRAMES*2*max(widths(L))**3*4 for path in files):
        raise ValueError(f"retained FK label length at L={L}")
    single=directory/f"single-{L}.csv"
    pair=directory/f"pair-{L}.csv"
    subprocess.run([binary,str(L),str(FRAMES),single,pair,*files],check=True)
    with single.open() as stream:
        singles=decode(stream,(*SINGLE_ID,*SINGLE),L)
    with pair.open() as stream:
        pairs=decode(stream,(*PAIR_ID,*PAIR),L)
    return singles,pairs


def replay_cartesian(binary,directory,labels,singles,L):
    chosen={tuple(r[k] for k in SINGLE_ID):r["label"] for r in singles}
    seeds="".join(f"{chosen[L,i,c,w,g,a]}\n" for i in range(FRAMES) for c in CHAINS
                  for g in SCOPES for w in widths(L) for a in range(3))
    files=[labels/f"labels-{L}-{c}.bin" for c in CHAINS]
    out=directory/f"cartesian-{L}.csv"
    subprocess.run([binary,str(L),str(FRAMES),out,*files],text=True,input=seeds,check=True)
    with out.open() as stream:
        return decode(stream,(*CARTESIAN_ID,*CARTESIAN),L)


def validate(singles,pairs):
    expected={(L,i,c,w,g,a) for L in SIDES for i in range(FRAMES) for c in CHAINS
              for w in widths(L) for g in SCOPES for a in range(3)}
    exact={}
    single_series=defaultdict(list)
    for r in singles:
        ident=tuple(r[k] for k in SINGLE_ID)
        L,_,c,w,g,axis=ident
        slab=w**3//4
        R,T,H_U,H_V,X,wa,wb,label,first=(r[k] for k in SINGLE)
        if not (0<=R<=slab**2 and X==wa*wb and X<=R and X*X<=T<=X*R
                and slab<=H_U<=slab**2 and slab<=H_V<=slab**2 and R*R<=H_U*H_V
                and 0<=label<L**3 and 0<=first<w**3 and 0<=wa<=slab and 0<=wb<=slab):
            raise ValueError(f"single-replica cluster moment mismatch at {ident}")
        if ident not in expected or ident in exact:
            raise ValueError(f"unexpected or duplicate single-replica record at {ident}")
        exact[ident]=r
        single_series[L,w,g,c,axis].append(r)
    if exact.keys()!=expected:
        raise ValueError("single-replica cohort is incomplete")

    prior={tuple(r[k] for k in BRIDGE["IDENTITY"]):(r["square"],r["far3"])
           for r in BRIDGE["read_archive"](BRIDGE["ARCHIVE"])}
    paired=defaultdict(dict)
    pair_series=defaultdict(list)
    for r in pairs:
        L,frame,a,b,w,g,axis=(r[k] for k in PAIR_ID)
        ident=L,frame,a,b,w,g
        slab=w**3//4
        if ident not in prior or axis not in range(3) or axis in paired[ident]:
            raise ValueError(f"unexpected or duplicate pair measurement at {(ident,axis)}")
        pair_square,selected,best,total,ma,mb,selected_left,selected_right=(r[k] for k in PAIR)
        left,right=(exact[L,frame,c,w,g,axis] for c in (a,b))
        if not (0<=selected==ma*mb<=best<=total<=slab**2 and pair_square==prior[ident][0]
                and total<=pair_square/4 and total<=min(left["R"],right["R"]) and
                ma<=min(left["winning_a"],right["winning_a"]) and mb<=min(left["winning_b"],right["winning_b"])
                and selected<=min(selected_left,selected_right)<=max(selected_left,selected_right)<=total
                and selected_left<=left["X"] and selected_right<=right["X"]):
            raise ValueError(f"paired cluster product mismatch at {(ident,axis)}")
        paired[ident][axis]=total
        pair_series[L,w,g,a,b].append(r)
    if prior.keys()!=paired.keys():
        raise ValueError("paired cohort differs from legacy archive")
    for ident,axes in paired.items():
        if len(axes)!=3 or 2*sum(axes.values())!=prior[ident][1]:
            raise ValueError(f"three-axis oriented far3 differs at {ident}")
    return single_series,pair_series


def validate_cartesian(rows,single_series,pair_series):
    index={}
    for r in rows:
        ident=tuple(r[k] for k in CARTESIAN_ID)
        L,w,g,axis,a,b=ident
        if ident in index or a>b:
            raise ValueError(f"unexpected Cartesian pair at {ident}")
        aligned=(sum(q["X"] for q in single_series[L,w,g,a,axis]) if a==b else
                 sum(q["selected"] for q in pair_series[L,w,g,a,b] if q["axis"]==axis))
        if r["aligned_sum"]!=aligned or r["selected_sum"]<aligned:
            raise ValueError(f"Cartesian and aligned selected products differ at {ident}")
        index[ident]=r["selected_sum"]
    size=sum(len(widths(L)) for L in SIDES)*len(SCOPES)*3*(len(PAIRS)+len(CHAINS))
    if len(index)!=size:
        raise ValueError("Cartesian frame products incomplete")
    return index


def summarize(singles,pairs,cartesian=()):
    single_series,pair_series=validate(singles,pairs)
    cart=validate_cartesian(cartesian,single_series,pair_series) if cartesian else {}

    @cache
    def measure(L,w,kept):
        members=list(combinations(kept,2))
        frames=len(members)*FRAMES*3
        group={g:[r for a,b in members for r in pair_series[L,w,g,a,b]] for g in SCOPES}
        S=sum(r["square"] for r in group["full"])/frames
        area_product=(w**3//4)**2
        output={"full_S":S}
        for g in SCOPES:
            results=defaultdict(list)
            for axis in range(3):
                chain_rows={c:single_series[L,w,g,c,axis] for c in kept}
                all_rows=[r for batch in chain_rows.values() for r in batch]
                chain={c:{k:sum(r[k] for r in batch)/len(batch) for k in ("R","X","H_U","H_V")}
                       for c,batch in chain_rows.items()}
                average=lambda k:sum(r[k] for r in all_rows)/len(all_rows)
                cross=lambda p,q:math.fsum((chain[a][p]*chain[b][q]+chain[b][p]*chain[a][q])/2
                                           for a,b in members)/len(members)
                R,T,X,H_U,H_V=(average(k) for k in ("R","T","X","H_U","H_V"))
                ER2=sum(r["R"]**2 for r in all_rows)/len(all_rows)
                HUV=sum(r["H_U"]*r["H_V"] for r in all_rows)/len(all_rows)
                var_R=ER2-cross("R","R")
                cov=HUV-cross("H_U","H_V")
                mix=2*T-2*var_R-cov
                result={"R":R,"T":T,"X":X,"H_U":H_U,"H_V":H_V,"ER2":ER2,"EHUHV":HUV,
                        "ER_squared":cross("R","R"),"EHU_times_EHV":cross("H_U","H_V"),
                        "var_R":var_R,"cov_HU_HV":cov,"U_mix":mix,
                        "EX_squared":cross("X","X"),"lower":cross("X","X")/area_product,
                        "scalar_bridge":cross("X","R")/area_product,
                        "no_crossing":sum(r["R"]==0 for r in all_rows)/len(all_rows),
                        "unique_crossing":sum(r["R"]==r["X"]>0 for r in all_rows)/len(all_rows),
                        "unique_weight":sum(r["R"] for r in all_rows if r["R"]==r["X"])/len(all_rows)}
                if cart:
                    cross_sum=sum(cart[L,w,g,axis,a,b] for a,b in members)
                    within_sum=sum(cart[L,w,g,axis,c,c] for c in kept)
                    off=cross_sum/(len(members)*FRAMES**2)
                    pooled=(2*cross_sum+within_sum)/(len(kept)*FRAMES)**2
                    pooled_lower=X*X/area_product
                    if pooled < pooled_lower*(1-1e-12):
                        raise ValueError("the fixed-axis empirical product violates Cauchy–Schwarz")
                    result |= {"cartesian_selected":off,"cartesian_minus_lower":off-result["lower"],
                               "pooled_selected":pooled,"pooled_lower":pooled_lower}
                for k,v in result.items():
                    results[k].append(v)
            result={k:math.fsum(v)/3 for k,v in results.items()}
            sorted_pairs=group[g]
            for k in ("selected","best","total"):
                result[k]=sum(r[k] for r in sorted_pairs)/frames
                result[k+"_over_full_S"]=result[k]/S
                result[k+"_nonzero"]=sum(r[k]>0 for r in sorted_pairs)/frames
            lower,selected,best,total=(result[k] for k in ("lower","selected","best","total"))
            one_sided=sum(r["selected_left"]+r["selected_right"] for r in sorted_pairs)/(2*frames)
            for k,num,den in (("selected_over_best",selected,best),("selected_over_total",selected,total),
                              ("best_over_total",best,total),("lower_over_selected",lower,selected),
                              ("lower_over_best",lower,best),("lower_over_total",lower,total),
                              ("lower_over_full_S",lower,S),("U_mix_over_2T",result["U_mix"],2*result["T"]),
                              ("scalar_bridge_over_full_S",result["scalar_bridge"],S),
                              ("unique_weight_over_R",result["unique_weight"],result["R"]),
                              ("X_over_R",result["X"],result["R"])):
                result[k]=num/den
            result |= {"selected_minus_lower":selected-lower,"two_T":2*result["T"],
                       "twice_var_R":2*result["var_R"],
                       "U_mix_over_area_product_squared":result["U_mix"]/area_product**2,
                       "one_sided":one_sided,"one_sided_over_total":one_sided/total,
                       "one_sided_over_full_S":one_sided/S,"one_sided_minus_selected":one_sided-selected,
                       "one_sided_minus_selected_over_total":(one_sided-selected)/total,
                       "one_sided_minus_selected_over_full_S":(one_sided-selected)/S}
            if cart:
                result |= {"cartesian_selected_over_S":result["cartesian_selected"]/S,
                           "cartesian_lower_over_selected":lower/result["cartesian_selected"],
                           "pooled_lower_over_selected":result["pooled_lower"]/result["pooled_selected"]}
            output |= {g+"_"+k:v for k,v in result.items()}
        for k in ("selected","best","total","selected_over_best","selected_over_total","U_mix_over_2T","one_sided"):
            output["full_minus_cropped_"+k]=output["full_"+k]-output["cropped_"+k]
        return output

    def estimate(L,w):
        read=lambda g:measure(L,w,tuple(g[L]))
        return {k:jackknife((L,),lambda g:read(g)[k]) for k in measure(L,w,CHAINS)}

    def contrast(L,w,L0,w0):
        dims=(L,) if L==L0 else (L,L0)
        return {k:jackknife(dims,lambda g:measure(L,w,tuple(g[L]))[k]-measure(L0,w0,tuple(g[L0]))[k])
                for k in measure(L,w,CHAINS)}

    return {
        "original_frames":len(SIDES)*len(CHAINS)*FRAMES,"single_axis_rows":len(singles),"paired_axis_rows":len(pairs),
        "cartesian_chain_axis_rows":len(cartesian),
        "moment_products":"average fixed-axis products of distinct original chain means, then average three axes",
        "scales":{L:{w:estimate(L,w) for w in widths(L)} for L in SIDES},
        "fixed_steps":{L:{f"{v}_to_{w}":contrast(L,w,L,v) for v,w in zip(widths(L),widths(L)[1:])} for L in SIDES},
        "matched_steps":{f"{a//4}_to_{b//4}":contrast(b,b//4,a,a//4)
                         for a,b in (*zip(SIDES,SIDES[1:]),(SIDES[0],SIDES[-1]))},
    }


def write(singles,pairs,cartesian):
    result=summarize(singles,pairs,cartesian)
    for path,rows,fields in ((SINGLE_ARCHIVE,singles,(*SINGLE_ID,*SINGLE)),
                            (PAIR_ARCHIVE,pairs,(*PAIR_ID,*PAIR)),
                            (CARTESIAN_ARCHIVE,cartesian,(*CARTESIAN_ID,*CARTESIAN))):
        with gzip.open(path,"wt",newline="") as stream:
            writer=csv.DictWriter(stream,fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
    (HERE/"overlap-window-result.json").write_text(json.dumps(result,indent=2)+"\n")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    source=parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--labels",type=Path,help="native retained ES label directory")
    source.add_argument("--aggregate",nargs=3,type=Path,metavar=("SINGLES","PAIRS","CARTESIAN"))
    args=parser.parse_args()
    if args.aggregate is not None:
        with gzip.open(args.aggregate[0],"rt") as stream:
            singles=decode(stream,(*SINGLE_ID,*SINGLE))
        with gzip.open(args.aggregate[1],"rt") as stream:
            pairs=decode(stream,(*PAIR_ID,*PAIR))
        with gzip.open(args.aggregate[2],"rt") as stream:
            cartesian=decode(stream,(*CARTESIAN_ID,*CARTESIAN))
        print(json.dumps(summarize(singles,pairs,cartesian),indent=2))
        return
    with TemporaryDirectory(prefix="overlap-window-") as tmp,ThreadPoolExecutor(len(SIDES)) as pool:
        directory=Path(tmp)
        binary=build(directory)
        results=list(pool.map(lambda L:replay(binary,directory,args.labels,L),SIDES))
        cart_binary=directory/"overlap-window-cartesian"
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic",
                        HERE/"overlap-window-cartesian.cpp","-o",cart_binary],check=True)
        cartesian=list(pool.map(lambda p:replay_cartesian(cart_binary,directory,args.labels,p[1][0],p[0]),
                                zip(SIDES,results)))
    write([r for single,_ in results for r in single],[r for _,pair in results for r in pair],
          [r for group in cartesian for r in group])


if __name__=="__main__":
    main()
