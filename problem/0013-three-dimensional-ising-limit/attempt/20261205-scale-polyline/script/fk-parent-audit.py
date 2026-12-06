"""Identify lost connectivity between sites outside the discarded child pieces."""
import csv
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import mean, pstdev
import subprocess

HERE=Path(__file__).resolve().parent
OUTPUT=HERE.parent/"output"
RAW=OUTPUT/"raw"/"fk-parent-port-audit"


def collect(job):
    side,i,binary=job
    seed=int.from_bytes(hashlib.sha256(f"fk-parent-audit/v1/{side}/{i}".encode()).digest()[:8],"big")
    path=RAW/f"free-{side}-{i}.csv"
    if not path.exists():
        tmp=path.with_suffix(".partial")
        subprocess.run([binary,str(side),str(seed),"640","256",tmp,"--audit-fraction"],check=True)
        tmp.replace(path)
    with path.open() as f:
        return [{k:int(v) for k,v in row.items()} for row in csv.DictReader(f)]


def estimate(group,arm,side):
    rows=[x for chain in group for x in chain]
    def col(k):
        return [x[arm+"_"+k] for x in rows]
    v=mean(col("full2"))
    loss=v-mean(col("mod2"))
    outside=mean(col("outer_full2"))-mean(col("outer_mod2"))
    if not 0<=outside<=loss:
        raise ArithmeticError("outside pair loss")
    return dict(variance_loss=loss/v,outside_pair_loss=outside/v,
                outside_fraction_of_loss=outside/loss if loss else 0.,
                dirty_fraction=mean(col("dirty"))/side**3,
                max_discarded_product=max(col("max_product")),
                both_degree_above_one=sum(col("nonterminal"))/sum(col("discarded")),
                both_degree_above_two=sum(col("no_degree_two"))/sum(col("discarded")),
                lower_max_mean=mean(col("lower_max")),root_max_mean=mean(col("root_max")),
                extremes=[max(col("lower_max")),max(col("root_max"))])


def main():
    RAW.mkdir(parents=True,exist_ok=True)
    binary=RAW/"sample"
    subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra",HERE/"fk-parent-prune.cpp","-o",binary],check=True)
    result=[]
    with ThreadPoolExecutor(4) as pool:
        for side in (128,64,32):
            group=list(pool.map(collect,[(side,i,binary) for i in range(4)]))
            for arm in ("P50","P75"):
                central=estimate(group,arm,side)
                jack=[estimate(group[:i]+group[i+1:],arm,side) for i in range(4)]
                se={k:3**.5*pstdev(x[k] for x in jack) for k in central if k!="extremes"}
                result.append(dict(L=side,arm=arm,central=central,se=se))
                print(side,arm,central,flush=True)
    (OUTPUT/"fk-parent-audit.json").write_text(json.dumps({"beta":.221654626,"burn":640,
        "samples_per_chain":256,"chains":4,"panels":result},indent=2)+"\n")


if __name__=="__main__":
    main()
