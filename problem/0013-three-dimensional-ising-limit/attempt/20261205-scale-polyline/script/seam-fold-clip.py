"""Frozen reflection-plane clipping test with native magnetic normalization."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
import math
from pathlib import Path
from statistics import fmean
import subprocess

OUTPUT=Path(__file__).resolve().parent.parent/"output"
RAW=OUTPUT/"raw"/"seam-fold-clip"
# External native variances in L**5 units. Grid-flow reads gave L32 and the
# independent hub-leg samples gave L64,128. Thresholds stay fixed in the jackknife.
SCALE={32:0.15109573382263383,64:0.13255311480607665,128:0.12228961511416268,256:0.1057395082478032}


def estimate(chains, threshold):
    mean_x=fmean(fmean(r["x"] for r in group) for group in chains)
    mean_y=fmean(fmean(r["y"] for r in group) for group in chains)
    mean_s=fmean(fmean(r["s2"] for r in group) for group in chains)
    mean_d=fmean(fmean(r["d2"] for r in group) for group in chains)
    def negative_covariance(x,y,cap=None):
        pairs=[]
        for group in chains:
            if cap is None:
                pairs.append([(r[x],r[y]) for r in group])
            else:
                pairs.append([(min(r[x],cap),min(r[y],cap)) for r in group])
        averages=[(fmean(a for a,b in g),fmean(b for a,b in g)) for g in pairs]
        independent=fmean(a*d for i,(a,b) in enumerate(averages) for j,(c,d) in enumerate(averages) if i!=j)
        return (independent-fmean(fmean(a*b for a,b in g) for g in pairs))/mean_x**2
    # Finite rectangle trained on L32; the paired sizes beyond it check the same
    # three event thresholds in units of the previously frozen native variance.
    rectangular = []
    for group in chains:
        rectangular.append((fmean(r["x"] > threshold for r in group),
                            fmean(r["y"] > .5*threshold for r in group),
                            fmean(r["x"] > .95*threshold and r["y"] > .45*threshold for r in group)))
    indep=fmean(a*d for i,(a,b,_) in enumerate(rectangular)
                for j,(c,d,_) in enumerate(rectangular) if i!=j)
    joint=fmean(v[2] for v in rectangular)
    full=negative_covariance("x","y")
    direct=negative_covariance("s2","d2")
    clip1=negative_covariance("x","y",threshold)
    # Integrate the two independent uniform thresholds within each configuration.
    both=fmean(fmean(min(r["x"]/threshold,1.)*min(r["y"]/threshold,1.) for r in group)
               for group in chains)
    gap=clip1*(mean_x/threshold)**2
    return dict(clip1=clip1,clip2=negative_covariance("x","y",2*threshold),
                uniform_threshold_joint=both,uniform_threshold_independent=both+gap,uniform_threshold_gap=gap,
                full=full,direct=direct,identity_null=full-direct,native_unit=mean_x,
                fixed_cap_in_native_units=threshold/mean_x, empirical_unit_clip1=negative_covariance("x","y",mean_x),
                even_mean_null=(mean_x-mean_s)/mean_x,odd_mean_null=(mean_y-mean_d)/mean_x,
                odd_variance=mean_y/mean_x,
                rectangle_even=fmean(v[0] for v in rectangular),rectangle_odd=fmean(v[1] for v in rectangular),
                rectangle_product=indep,rectangle_joint=joint,
                rectangle_surplus=indep-joint,rectangle_lower=.0025*(threshold/mean_x)**2*(indep-joint))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("side",type=int,choices=tuple(SCALE));p.add_argument("--chains",type=int,default=8)
    p.add_argument("--kept",type=int,default=256);p.add_argument("--jobs",type=int,default=4)
    p.add_argument("--axes",type=int,choices=(1,2,3),default=3)
    args=p.parse_args()
    if args.chains<3 or args.kept<2 or args.jobs<1:p.error("invalid sizes")
    RAW.mkdir(parents=True,exist_ok=True)
    def work(i):
        l=args.side
        seed=int.from_bytes(hashlib.sha256(f"fold-clip/v1/{l}/{i}".encode()).digest()[:8],"big")
        path=RAW/f"{l}-{i}-{args.kept}-{args.axes}.csv"
        if not path.exists():
            subprocess.run([RAW/"sample",str(l),str(seed),str(args.kept),"ordered" if i%2 else "random",str(args.axes),path],check=True)
        with path.open() as stream:
            group=[{k:float(v) for k,v in r.items()} for r in csv.DictReader(stream)]
        if len(group)!=args.kept*args.axes:raise ValueError(path)
        for j,r in enumerate(group):
            if (r["report"],r["axis"])!=divmod(j,args.axes) or min(r.values())<0:raise ValueError(path)
        return group,dict(path=str(path.relative_to(OUTPUT)),seed=seed,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    with ThreadPoolExecutor(args.jobs) as pool:
        records=list(pool.map(work,range(args.chains)))
    groups=[g for g,r in records]
    threshold=SCALE[args.side]
    central=estimate(groups,threshold)
    leaves=[estimate(groups[:i]+groups[i+1:],threshold) for i in range(args.chains)]
    se={k:math.sqrt((args.chains-1)*fmean((r[k]-fmean(x[k] for x in leaves))**2 for r in leaves)) for k in central}
    mid=(args.kept//2)*args.axes
    result=dict(L=args.side,kept=args.kept,axes=args.axes,burn=1024,stride=8,
                threshold_in_external_variance_units=threshold,
                records=[r for g,r in records],central=central,chain_se=se,
                halves=[estimate([g[:mid] for g in groups],threshold),estimate([g[mid:] for g in groups],threshold)])
    (OUTPUT/f"seam-fold-clip-{args.side}-{args.chains}-{args.kept}.json").write_text(json.dumps(result,indent=2)+"\n")
    print(args.side,{k:(round(v,5),round(se[k],5)) for k,v in central.items()},flush=True)
if __name__=="__main__":
    main()
