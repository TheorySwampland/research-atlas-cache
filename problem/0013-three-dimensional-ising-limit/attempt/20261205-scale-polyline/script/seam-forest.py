# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Conditional forest comparison on full-box FK child reports."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np

HERE=Path(__file__).resolve().parent
OUTPUT=HERE.parent/"output"
RAW=OUTPUT/"raw"/"seam-forest"
HUBS=(0,2,4)


def collect(job):
    side,replica,unit,binary,kept,name=job
    tag="seam-forest/v1" if name=="free" else f"seam-forest/{name}/v1"
    seed=int.from_bytes(hashlib.sha256(f"{tag}/{side}/{replica}".encode()).digest()[:8],"big")
    path=RAW/f"{name}-{side}-{replica}-{kept}.csv"
    if not path.exists():
        tmp=path.with_suffix(".partial")
        subprocess.run([binary,str(side),str(seed),"1024",str(kept),"3",str(unit),tmp,*([name] if name!="free" else [])],check=True)
        tmp.replace(path)
    print("ready",side,replica,flush=True)
    return path


def panel(groups):
    x=np.concatenate(groups)
    t=x["t16"]
    # This fixed predictor is measurable before seam edges are drawn.
    predictor=x["v4"]
    v=t.mean()
    var_upper=t.var()
    var_lower=max(0.,2*np.mean((t-v)*(predictor-predictor.mean()))-predictor.var())
    out={"unit_variance":v,"cost_upper":3*var_upper/v**2,"cost_lower":3*var_lower/v**2}
    for h in HUBS:
        k=x[f"k{h}"].mean()
        out.update({f"conditional_k{h}":k/v**2,f"lower_{h}":(k-3*var_upper)/v**2,
                    f"upper_{h}":(k-3*var_lower)/v**2})
    out["conditional_gain_0_to_4"]=(x["k4"]-x["k0"]).mean()/v**2
    out["cost_single"]=3*x["t1"].var()/v**2
    return out


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--sides",type=int,nargs="+",default=[32,64,128])
    p.add_argument("--workers",type=int,default=3)
    p.add_argument("--kept",type=int,default=256)
    modes=p.add_mutually_exclusive_group()
    modes.add_argument("--reveal",action="store_true")
    modes.add_argument("--versus",action="store_true")
    p.add_argument("--output",type=Path,default=OUTPUT/"seam-forest.json")
    args=p.parse_args()
    RAW.mkdir(parents=True,exist_ok=True)
    name="versus" if args.versus else ("reveal" if args.reveal else "free")
    binary=RAW/("sample-"+name)
    subprocess.run(["c++","-std=c++20","-O3",HERE/"seam-forest.cpp","-o",binary],check=True)
    subprocess.run([binary,"--verify"],check=True)
    units={x["L"]:np.sqrt(x["native"]["variance_total_spins"]) for x in
           json.loads((OUTPUT/"seam-tree-confirm-result.json").read_text())["records"]}
    out=[]
    with ThreadPoolExecutor(args.workers) as pool:
        for side in args.sides:
            jobs=[(side,i,units[side],binary,args.kept,name) for i in range(4)]
            paths=list(pool.map(collect,jobs))
            groups=[np.genfromtxt(path,names=True,delimiter=",") for path in paths]
            for x in groups:
                if len(x)!=args.kept*(3 if name!="free" else 1) or np.any(x["k4"]+1e-9<x["k2"]) or np.any(x["k2"]+1e-9<x["k0"]):
                    raise ValueError("forest ordering or sample count")
            for stage in ((0,1,2) if args.versus else ((8,32,128) if args.reveal else (0,))):
                rows=[x[x["stage"]==stage] for x in groups] if name!="free" else groups
                central=panel(rows)
                loo=[panel(rows[:i]+rows[i+1:]) for i in range(4)]
                if args.versus and stage:
                    base=[x[x["stage"]==stage-1] for x in groups]
                    central["paired_lower4_difference"]=central["lower_4"]-panel(base)["lower_4"]
                    for i in range(4):
                        loo[i]["paired_lower4_difference"]=loo[i]["lower_4"]-panel(base[:i]+base[i+1:])["lower_4"]
                se={k:np.sqrt(3)*np.std([v[k] for v in loo]) for k in central}
                out.append(dict(L=side,stage=stage,unit=units[side],records=[str(p.relative_to(OUTPUT)) for p in paths],
                                central=central,chain_se=se))
            args.output.write_text(json.dumps({"beta":.221654626,"kept_per_chain":args.kept,
                "stride":3,"burn":1024,"conditional_sweeps":16,"panels":out},indent=2)+"\n")
            print(side,{key:round(central[key],4) for key in ("lower_0","lower_2","lower_4","upper_4")},flush=True)


if __name__=="__main__":
    main()
