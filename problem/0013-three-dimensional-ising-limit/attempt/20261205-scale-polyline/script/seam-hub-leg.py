"""Measure a two-point lower bound on the conditional two-hub fourth gain."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
from importlib import import_module
import json
import math
from pathlib import Path
from statistics import fmean
import subprocess
import time

base = import_module("seam-forest-increment")
RAW = base.OUTPUT / "raw" / "seam-hub-leg"


def estimate(chains, side):
    rows = [row for group in chains for row in group]
    second = fmean(row["t16"] for row in rows)
    unit = second**2
    cov = lambda x, y: base.cross_chain_covariance([[(r[x], r[y]) for r in group] for group in chains])
    fee = 3 * cov("t16", "t16") / unit
    fee_floor = 3 * max(0.0, 2 * cov("t16", "v2") - cov("v2", "v2")) / unit
    forest = fmean(row["k0"] for row in rows) / unit
    gain = fmean(row["k2"] - row["k0"] for row in rows) / unit
    leg = fmean(row["f2"] - row["f0"] for row in rows) / unit
    marked = [row for row in rows if row["k0"] >= row["v0"]**2]
    subset_gain = sum(row["k2"] - row["k0"] for row in marked) / (len(rows) * unit)
    result = dict(forest_lower=forest-fee, two_hub_lower=forest+gain-fee, leg_lower=forest+leg-fee,
                leg_upper=forest+leg-fee_floor, gain=gain, leg_gain=leg,
                gain_fraction=leg/gain, omitted_gain=gain-leg, fee=fee, second=second,
                marked_probability=len(marked)/len(rows), marked_lower=forest+subset_gain-fee)
    # Uncapped lower joins only. Root-active components and their coupled updates agree.
    # The sampling program uses side**2.5 as its external magnetic mass unit.
    native_variance = second * side**5
    raw_sd = math.sqrt(fee / 3)
    for spacing in (4, 8):
        max_sites = (spacing - 1)**3
        eps = max_sites * side**3 / native_variance
        fourth_loss = 2 * max_sites**2 * eps / native_variance
        terminal_cost = fourth_loss + 3 * eps * raw_sd + 0.75 * eps**2
        return_cost = 3 * eps * (raw_sd + eps / 2) + 0.75 * eps**2
        result[f"mesh_{spacing}_second_error"] = eps
        result[f"mesh_{spacing}_terminal_lower"] = result["leg_lower"] - terminal_cost
        result[f"mesh_{spacing}_returned_lower"] = result["leg_lower"] - terminal_cost - return_cost
    return result


def study(side, kept, count, jobs, collect):
    records = []
    for i in range(count):
        tag = f"two-hub-leg/v1/{side}/{i}"
        seed = int.from_bytes(hashlib.sha256(tag.encode()).digest()[:8],"big")
        records.append(dict(side=side, seed=seed, burn=1024, kept=kept, stride=8,
                            start="ordered" if i%2 else "random", path=f"{side}-{i}-{kept}.csv"))
    if collect:
        def run(record):
            path = RAW / record["path"]
            if not path.exists():
                args = [record[k] for k in ("side","seed","burn","kept","stride","start")]
                begin = time.monotonic()
                subprocess.run([RAW / "sample", *map(str,args),path],check=True)
                print(path.name, round(time.monotonic()-begin,1), "seconds",flush=True)
        with ThreadPoolExecutor(jobs) as pool:
            list(pool.map(run,records))
    chains = []
    for r in records:
        path = RAW / r["path"]
        with path.open() as f:
            chain = [{k:float(v) for k,v in row.items()} for row in csv.DictReader(f)]
        if len(chain)!=kept or any(not math.isfinite(v) for row in chain for v in row.values()):
            raise ValueError(path)
        r["path"] = str(path.relative_to(base.OUTPUT))
        r["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        chains.append(chain)
    def calculate(groups):
        return estimate(groups, side)
    result = dict(L=side,beta=.221654626,budget=side**2//128,records=records,
                  **base.jackknife(chains,calculate))
    result["halves"]=[calculate([c[:kept//2] for c in chains]),calculate([c[kept//2:] for c in chains])]
    if side == 256:
        # At L=256 both campaigns used exactly the same frozen magnetic mass unit.
        # The original chains estimate the two-hub certificate; subtract only the
        # missing increment, which has much smaller variance on the independent chains.
        historical = base.OUTPUT / "raw" / "metal-seam"
        paths = [historical / f"{arm}-256-{i}-64.csv"
                 for arm, n in (("area", 4), ("confirm", 8)) for i in range(n)]
        anchor = import_module("seam-hub-budget").panel(paths, 2, 3)
        result["independent_anchor"] = dict(
            files=anchor["files"],
            central=anchor["central"]["after_lower2"] - result["central"]["omitted_gain"],
            se=math.hypot(anchor["chain_se"]["after_lower2"], result["chain_se"]["omitted_gain"]),
        )
    out = base.OUTPUT / f"seam-hub-leg-{side}-{count}-{kept}.json"
    out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(side,{key:(round(result["central"][key],4), round(result["chain_se"][key],4))
                for key in ("forest_lower","leg_lower","leg_upper","two_hub_lower","gain_fraction","marked_lower")},flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side",choices=(64,128,256),type=int,required=True)
    parser.add_argument("--kept",type=int,default=128)
    parser.add_argument("--chains",type=int,default=4)
    parser.add_argument("--jobs",type=int,default=4)
    parser.add_argument("--collect",action="store_true")
    args=parser.parse_args()
    if args.kept<2 or args.chains<3 or args.jobs<1:
        parser.error("need at least 2 reports, 3 independent chains and 1 worker")
    study(args.side,args.kept,args.chains,args.jobs,args.collect)
