"""Paired native and protected-grid FK flows on exactly the same free-box configurations."""
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
from pathlib import Path
from statistics import fmean, pstdev
import subprocess

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "seam-grid-flow"
KEPT, BURN, STRIDE = 192, 768, 6


def sample(job):
    l, chain = job
    path = RAW / f"free-{l}-{chain}-{KEPT}.csv"
    seed = int.from_bytes(hashlib.sha256(f"grid-flow/v1/{l}/{chain}".encode()).digest()[:8], "big")
    if not path.exists():
        partial = path.with_suffix(".partial")
        subprocess.run([str(RAW / "sample"), str(l), str(seed), str(BURN), str(KEPT), str(STRIDE), str(partial)], check=True)
        partial.replace(path)
    return path, seed


def collect(path, side):
    groups = {}
    with path.open() as stream:
        for row in csv.DictReader(stream):
            key = (int(row["h"]), int(row["level"]))
            groups.setdefault(key, []).append({k: float(v) for k, v in row.items()})
    levels = (16, 32) if side == 32 else (16, 32, 64)
    if set(groups) != {(h, level) for h in (0, 4, 8, 16) for level in levels}:
        raise ValueError(f"missing layer in {path}")
    for (h, level), group in groups.items():
        if len(group) != KEPT or [r["report"] for r in group] != list(range(KEPT)):
            raise ValueError(f"wrong sample count in {path}")
        for r in group:
            valid_queries = (0 <= r["keptopen"] <= r["open"] <= r["eligible"]
                             and r["keptopen"] <= r["queried"] <= r["eligible"])
            if not valid_queries or not 0 <= r["signloss"] <= r["native2"] - r["t2"]:
                raise ValueError(f"inconsistent graph in {path}")
        avg = {k: fmean(r[k] for r in group) for k in group[0]}
        avg["native2_sq"] = fmean(r["native2"]**2 for r in group)
        avg["t2_sq"] = fmean(r["t2"]**2 for r in group)
        groups[(h, level)] = avg
    return groups


def cross(values):
    return fmean(x*y for i, x in enumerate(values) for j, y in enumerate(values) if i != j)


def panel(chains, h, side):
    levels = (16, 32) if side == 32 else (16, 32, 64)
    groups = [c[(h, side)] for c in chains]
    def mean(k):
        return fmean(r[k] for r in groups)
    var = mean("native2")
    def fourth(t, s):
        return (2*mean(s) - 3*(mean(t+"_sq")-cross([r[t] for r in groups])))/var**2
    native = fourth("native2","native4")
    edited = fourth("t2","s4")
    metrics = dict(native_fourth=native, edited_fourth=edited, fourth_loss=native-edited,
                   variance_loss=1-mean("t2")/var, sign_loss=mean("signloss")/var,
                   split_site_fraction=mean("lostsites")/side**3)
    eligible = queried = 0.
    for w in levels:
        layer = [c[(h,w)] for c in chains]
        n = fmean(r["eligible"] for r in layer)
        used = fmean(r["queried"] for r in layer)
        eligible += n
        queried += used
        metrics[f"query_fraction_{w}"] = used / n
        metrics[f"open_fraction_kept_{w}"] = fmean(r["keptopen"] for r in layer)/fmean(r["open"] for r in layer)
    metrics["query_fraction_all"] = queried/eligible
    return metrics


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    subprocess.run(["c++", "-O3", "-std=c++20", HERE/"seam-grid-flow.cpp", "-o", RAW/"sample"],check=True)
    result = dict(leaf=8, beta=.221654626, burn=BURN, kept=KEPT, stride=STRIDE, phase="h/2 in all coordinates",
                  records=[], panels=[])
    for side in (32,64):
        with ThreadPoolExecutor(4) as pool:
            inputs=list(pool.map(sample, [(side,i) for i in range(4)]))
        chains=[collect(path,side) for path, _ in inputs]
        result["records"] += [dict(side=side,seed=seed,path=str(path.relative_to(OUTPUT))) for path,seed in inputs]
        for h in (0,4,8,16):
            center=panel(chains,h,side)
            loo=[panel(chains[:i]+chains[i+1:],h,side) for i in range(len(chains))]
            se={k:(len(chains)-1)**0.5*pstdev(d[k] for d in loo) for k in center}
            result["panels"].append(dict(L=side,h=h,central=center,chain_se=se))
        (OUTPUT/"seam-grid-flow.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
        print(side,flush=True)


if __name__=="__main__":
    main()
