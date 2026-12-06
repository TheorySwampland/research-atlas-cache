"""Compare the raw absolute magnetization in H2 with the native Gaussian unit."""
import argparse
import csv
import hashlib
import json
import math
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import fmean
import subprocess

OUTPUT = Path(__file__).resolve().parent.parent / "output"
RAW = OUTPUT / "raw" / "seam-hub-convex"


def load(path):
    with path.open() as stream:
        return [{k: float(v) for k,v in row.items()} for row in csv.DictReader(stream)]


def evaluate(samples, reference):
    rows = [r for chain in samples for r in chain]
    sd = math.sqrt(fmean(r["t16"] for chain in reference for r in chain))
    # Coefficient 1.0 is frozen in the external L**2.5 units.
    # Given the physical report E[squared-v2]=0, including the donor isolated signs.
    mag = fmean(r["abs"] - (r["squared"] - r["v2"]) for r in rows) / sd
    raw = fmean(r["abs"] for r in rows) / sd
    variance_ratio = fmean(r["v2"] for r in rows) / sd**2
    gaussian = math.sqrt(2/math.pi)
    result = dict(gap=mag-gaussian, raw_gap=raw-gaussian,
                shape=mag / math.sqrt(variance_ratio) - gaussian,
                variance_cost=gaussian * (1-math.sqrt(variance_ratio)),
                unit_sd=sd, retained_variance=variance_ratio,
                sampler_null=fmean(r["squared"]-r["v2"] for r in rows)/sd**2)
    for i,tau in enumerate((.175,.35,.525)):
        cv = 1 / math.sqrt(1+(tau/.35)**2)
        smooth = fmean(r[f"smooth{i}"] - cv*(r["squared"]-r["v2"]) for r in rows)
        naive = smooth - gaussian*math.sqrt(tau**2+sd**2)
        upper = fmean(-gaussian*tau*math.expm1(-r["v2"]/(2*tau**2)) for r in rows)
        native = fmean(r[f"native_credit{i}"] for r in rows)
        credit = native - fmean(r[f"edited_credit{i}"] for r in rows)
        extra = fmean(r[f"fourth_credit{i}"] for r in rows)
        result[f"smooth_gap{i}"] = naive / sd
        result[f"concavity_gain_lower{i}"] = (native - upper) / sd
        result[f"gain_lower{i}"] = credit / sd
        result[f"compensated_gap{i}"] = (naive + credit) / sd
        result[f"bounded_fourth_gain{i}"] = extra / sd
        result[f"full_gap{i}"] = (naive + credit + extra) / sd
    return result


def jack(center, leaves):
    n=len(leaves)
    return {k:math.sqrt((n-1)*fmean((v[k]-fmean(y[k] for y in leaves))**2 for v in leaves)) for k in center}


def run(side, count, kept, draws, jobs):
    folder = RAW / "fourth"
    folder.mkdir(parents=True,exist_ok=True)
    def chain(i):
        key=f"seam-hub-convex/v1/{side}/{i}"
        seed=int.from_bytes(hashlib.sha256(key.encode()).digest()[:8],"big")
        name=folder/f"{side}-{i}-{kept}-{draws}.csv"
        if not name.exists():
            subprocess.run([RAW/"sample",str(side),str(seed),str(kept),"ordered" if i%2 else "random",str(draws),name],check=True)
        values=load(name)
        if len(values)!=kept:
            raise ValueError(name)
        return name,values,seed
    with ThreadPoolExecutor(jobs) as pool:
        records=list(pool.map(chain,range(count)))
    main=[r[1] for r in records]
    ref_count, ref_kept = {64:(32,192), 128:(8,144), 256:(4,64)}[side]
    refs = [OUTPUT/"raw"/"seam-hub-leg"/f"{side}-{i}-{ref_kept}.csv" for i in range(ref_count)]
    independent=[load(p) for p in refs]
    if side==256:
        # Both producers used L**2.5 here. Reading one stage per draw keeps chain
        # weights unchanged; the physical expectation of t16 is the native variance.
        for name,number in (("reveal",4),("area",4),("confirm",8)):
            for i in range(number):
                path=OUTPUT/"raw"/"metal-seam"/f"{name}-256-{i}-64.csv"
                refs.append(path)
                independent.append([row for row in load(path) if row["stage"]==128])
    center=evaluate(main,main)
    first=evaluate(main,independent)
    paired_se=jack(center,[evaluate(main[:i]+main[i+1:],main[:i]+main[i+1:]) for i in range(count)])
    numer=jack(first,[evaluate(main[:i]+main[i+1:],independent) for i in range(count)])
    denom=jack(first,[evaluate(main,independent[:i]+independent[i+1:]) for i in range(len(independent))])
    independent_se={k:math.hypot(numer[k],denom[k]) for k in first}
    result=dict(side=side,start="alternating random / ordered",burn=1024,stride=8,kept=kept,
                conditional_draws=draws,paired=center,paired_se=paired_se,
                independent=first,independent_se=independent_se,
                halves=[evaluate([c[a:b] for c in main],[c[a:b] for c in main]) for a,b in ((0,kept//2),(kept//2,kept))],
                paths=[dict(file=str(r[0].relative_to(OUTPUT)),seed=r[2]) for r in records],
                reference=[str(p.relative_to(OUTPUT)) for p in refs])
    (OUTPUT/f"seam-hub-convex-fourth-{side}-{count}-{kept}.json").write_text(json.dumps(result,indent=2)+"\n")
    print(side,"paired",center,paired_se,"independent",first,independent_se,flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("side",type=int,choices=(64,128,256))
    p.add_argument("--kept",default=128,type=int)
    p.add_argument("--draws",default=24,type=int)
    p.add_argument("--chains",default=8,type=int)
    p.add_argument("--jobs",default=4,type=int)
    a=p.parse_args()
    if a.kept<2 or a.chains<3 or a.draws<=0 or a.jobs<=0:
        p.error("invalid sample sizes")
    run(a.side,a.chains,a.kept,a.draws,a.jobs)
