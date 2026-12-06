"""Four-window negative connected fourth in P90 and native, with exact FK sign averaging."""
import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from math import sqrt
from pathlib import Path
from statistics import mean, pstdev
import subprocess

HERE=Path(__file__).resolve().parent
OUTPUT=HERE.parent/"output"
RAW=OUTPUT/"raw"/"fk-prune-window"
SIZES={32:(640,2048),64:(640,1024),128:(768,512)}
DIAG=(0,4,7,9)
MATCH=((1,8),(2,6),(3,5))


def collect(args):
    L,i,exe=args
    seed=int.from_bytes(sha256(f"fk-prune-window/1/{L}/{i}".encode()).digest()[:8],"big")
    burn,keep=SIZES[L]
    path=RAW/f"free-{L}-{i}.csv"
    if not path.exists():
        if exe is None:
            raise FileNotFoundError(path)
        tmp=path.with_suffix(".partial")
        subprocess.run([exe,str(L),str(seed),str(burn),str(keep),tmp],check=True)
        tmp.replace(path)
    with path.open() as f:
        rows=[[float(v) for v in row] for row in csv.reader(f)]
    if len(rows)!=keep or any(len(row)!=22 or any(row[j+11]>row[j]+1e-12 for j in range(11)) for row in rows):
        raise ValueError("sample schema or component-refinement violation")
    return rows


def estimate(chains):
    # Independent entire chains supply the two factors of E[Aij] E[Akl].
    # Expectations of products within each sample retain all FK geometry.
    blocks=[[mean(row[j] for row in chain) for j in range(22)] for chain in chains]
    unit=mean(b[j] for b in blocks for j in DIAG)
    results={}
    for k,arm in ((0,"native"),(11,"p90")):
        q=2*mean(b[k+10] for b in blocks)/unit**2
        cost=0.
        for i,j in MATCH:
            within=mean(mean(row[k+i]*row[k+j] for row in c) for c in chains)
            between=mean(a[k+i]*b[k+j] for h,a in enumerate(blocks) for l,b in enumerate(blocks) if h!=l)
            cost+=(within-between)/unit**2
        results[arm+"_w"]=q-cost
        results[arm+"_local"]=q
        results[arm+"_cost"]=cost
    results["difference"]=results["p90_w"]-results["native_w"]
    # Refining clusters decreases every product of four nonnegative window
    # masses. The native conditional-pair covariance cost is still required.
    results["native_lower_from_p90_local"]=results["p90_local"]-results["native_cost"]
    return results


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--sides",type=int,nargs="+",default=[32,64,128],choices=list(SIZES))
    p.add_argument("--workers",type=int,default=2)
    p.add_argument("--summarize-only",action="store_true")
    args=p.parse_args()
    RAW.mkdir(parents=True,exist_ok=True)
    exe=None if args.summarize_only else RAW/"sample"
    if exe is not None:
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra",HERE/"fk-prune-window.cpp","-o",exe],check=True)
    out=[]
    reference=json.loads((OUTPUT/"fk-contact-window-result.json").read_text())
    old={r["L"]:r for r in reference["records"] if r["geometry"]=="free"}
    with ThreadPoolExecutor(args.workers) as pool:
        for L in args.sides:
            chains=list(pool.map(collect,[(L,i,exe) for i in range(4)]))
            point=estimate(chains)
            loo=[estimate(chains[:i]+chains[i+1:]) for i in range(4)]
            se={j:sqrt(3)*pstdev(x[j] for x in loo) for j in point}
            # Independent high-statistics native measurement uses the same
            # window and unit. Apply only the paired shift from this run.
            prior=old[L]
            anchored=prior["central"]["model"]["native"]["w"]+point["difference"]
            anchored_se=(prior["se"]["model"]["native"]["w"]**2+se["difference"]**2)**.5
            out.append(dict(L=L,burn=SIZES[L][0],kept=SIZES[L][1],chains=4,central=point,chain_se=se))
            out[-1]["sources"]=[str((RAW/f"free-{L}-{i}.csv").relative_to(OUTPUT)) for i in range(4)]
            out[-1]["independent_native_plus_paired_shift"]={"value":anchored,"se":anchored_se,
                                                          "source":"fk-contact-window-result.json"}
            print(L,[(j,point[j],se[j]) for j in ("native_w","p90_w","difference")],flush=True)
            (OUTPUT/"fk-prune-window-result.json").write_text(json.dumps(dict(beta=.221654626,leaf=8,
                unit="square of original mean of four individual variances; four disjoint physical windows",
                method="exact conditional sign average; independent chain pairs for products of expectations",
                records=out),indent=2)+"\n")


if __name__=="__main__":
    main()
