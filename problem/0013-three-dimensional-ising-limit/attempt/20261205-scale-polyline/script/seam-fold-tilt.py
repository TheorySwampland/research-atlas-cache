"""Finite-sweep bounds for the whole-domain reweighting on a fixed folded cavity."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
import math
from pathlib import Path
from statistics import fmean, pstdev
import subprocess
from tempfile import TemporaryDirectory
import os

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "output"
RAW = OUTPUT / "raw" / "seam-fold-tilt"
STAGES = (1, 4, 16, 32)
BETA = 0.221654626


def run_chain(side, index, kept):
    tag = f"fold-tilt/v1/{side}/{index}"
    seed = int.from_bytes(hashlib.sha256(tag.encode()).digest()[:8], "big")
    path = RAW / f"coupled-{side}-{index}-{kept}.csv"
    if not path.exists():
        with TemporaryDirectory(dir=RAW) as d:
            tmp = Path(d) / "chain.csv"
            subprocess.run([RAW / "sample", str(side), str(seed), str(kept), tmp], check=True)
            try:
                os.link(tmp, path)
            except FileExistsError:
                if tmp.read_bytes() != path.read_bytes():
                    raise ValueError(f"concurrent run mismatch for {path}")
    with path.open() as stream:
        rows = [{k:float(v) for k,v in r.items()} for r in csv.DictReader(stream)]
    if len(rows) != kept*len(STAGES):
        raise ValueError(path)
    for i, r in enumerate(rows):
        if (r["report"],r["sweep"]) != (i//4,STAGES[i%4]) or not all(map(math.isfinite,r.values())):
            raise ValueError(path)
        if any(not 0 <= r[f"tilt{k}"] <= r[f"upper{k}"] for k in (0,1)):
            raise ValueError(f"nonmonotone trace in {path}")
    return rows, dict(file=str(path.relative_to(OUTPUT)), seed=seed,
                      sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def estimate(groups, side):
    rows = [r for group in groups for r in group]
    n = (side//2-2)*(side-2)**2
    v = fmean(r["native2"] for r in rows)
    p = 1/(1+math.exp(12*BETA))
    weight = fmean(r["weight"] for r in rows)
    def avg(fn):
        return fmean(r["weight"]*fn(r) for r in rows)/weight
    def geometric(r, key):
        return math.sqrt(r[key+"0"]*r[key+"1"])
    def full_star(r):
        return math.sqrt((r["tilt0"]+r["modified_direct0"])*(r["tilt1"]+r["modified_direct1"]))
    out = dict(native_variance=v, weight=weight, coalesced=avg(lambda r:r["coalesced"]))
    for key in ("direct","tilt","upper"):
        out[key+"_minus"] = avg(lambda r:r[key+"0"])
        out[key+"_plus"] = avg(lambda r:r[key+"1"])
    for name, fn in (("direct",lambda r:geometric(r,"direct")),
                     ("tilt",lambda r:geometric(r,"tilt")),("total",full_star)):
        g = avg(fn)
        chain_means = [fmean(row["weight"]*fn(row) for row in group) for group in groups]
        paired_square = fmean(a*b for i,a in enumerate(chain_means)
                              for j,b in enumerate(chain_means) if i!=j)
        out[name+"_weighted_geometric"] = g
        out[name+"_score"] = n*(g/v)**2
        out[name+"_fourth_lower"] = 16*p*(1-p)*n*paired_square/v**2
    out["coalesced_all"] = all(r["coalesced"] for r in rows)
    for sign in ("minus","plus"):
        out["tilt_share_"+sign] = out["tilt_"+sign]/out["direct_"+sign]
        out["tilt_upper_share_"+sign] = out["upper_"+sign]/out["direct_"+sign]
    out["tilt_positive_both"] = avg(lambda r: r["tilt0"] > 0 and r["tilt1"] > 0)
    return out


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("side",type=int, choices=(8,16,32))
    p.add_argument("--chains",type=int,default=8)
    p.add_argument("--kept",type=int,default=128)
    p.add_argument("--workers",type=int,default=4)
    args = p.parse_args()
    if args.chains<3 or args.kept<2 or args.workers<1: p.error("invalid pilot size")
    RAW.mkdir(parents=True,exist_ok=True)
    with ThreadPoolExecutor(args.workers) as pool:
        inputs = list(pool.map(lambda i:run_chain(args.side,i,args.kept),range(args.chains)))
    panels = {}
    for j, stage in enumerate(STAGES):
        groups = [rows[j::4] for rows,_ in inputs]
        center = estimate(groups,args.side)
        loo = [estimate(groups[:i]+groups[i+1:],args.side) for i in range(len(groups))]
        se = {k:math.sqrt(len(groups)-1)*pstdev(a[k] for a in loo) for k in center}
        half = args.kept//2
        panels[stage] = dict(central=center,chain_se=se,
                             halves=[estimate([g[:half] for g in groups],args.side),
                                     estimate([g[half:] for g in groups],args.side)])
    out = OUTPUT / f"seam-fold-tilt-{args.side}-{args.chains}-{args.kept}.json"
    out.write_text(json.dumps(dict(side=args.side, kept=args.kept, chains=args.chains, burn=512, stride=6,
                                   beta=BETA, site_sampling="uniform internal site per outer report; double-sech weighted cavity mixture",
                                   windows=[[1,1],[2,4],[5,16],[17,32]],
                                   records=[r for _,r in inputs],panels=panels),indent=2,allow_nan=False)+"\n")
    for stage, d in panels.items():
        print(args.side, stage, {k:(round(d["central"][k],6),round(d["chain_se"][k],6))
                                 for k in ("coalesced","tilt_share_minus","tilt_share_plus",
                                           "tilt_upper_share_plus","tilt_score","total_score","direct_score")}, flush=True)


if __name__=="__main__":
    main()
