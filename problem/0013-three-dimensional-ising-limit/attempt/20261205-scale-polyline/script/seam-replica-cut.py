"""Estimate the two-color across-cut deficit using independent pairs of native chains."""
import argparse
import concurrent.futures
import csv
import hashlib
import json
import math
from pathlib import Path
import statistics
import subprocess
import time

OUTPUT = Path(__file__).resolve().parent.parent / "output"
RAW = OUTPUT / "raw" / "seam-replica-cut"
PROTOCOL = {16: 512, 32: 512, 64: 256, 128: 128, 256: 64}


def calibration(side):
    if side == 16:
        source = OUTPUT / "seam-fold-cavity-star-16-6-192.json"
        variance = json.loads(source.read_text())["central"]["native_variance"]
    else:
        source_count = {32: 256, 64: 256, 128: 128, 256: 64}[side]
        source = OUTPUT / f"seam-fold-mark-{side}-8-{source_count}.json"
        variance = side**5 * json.loads(source.read_text())["calibration_variance_in_l5"]
    return source.name, math.sqrt(variance)


def chain(side, index, kept, unit, allow_run, minimum, ranks=False):
    suffix = "" if minimum == 1 else "-twice"
    if ranks:
        suffix = "-ranks"
    path = RAW / f"{side}-{index}-{kept}{suffix}.csv"
    seeds = [int.from_bytes(hashlib.sha256(f"replica-cut/v1/{side}/{index}/{name}".encode()).digest()[:8], "big")
             for name in ("sigma", "tau", "bonds")]
    start = "ordered" if index % 2 else "random"
    if not path.exists():
        if not allow_run:
            raise FileNotFoundError(path)
        subprocess.run([RAW / "sample", str(side), *map(str, seeds), str(kept), start, str(unit), path,
                        *(["--ranks"] if ranks else (["--two-per-side"] if minimum == 2 else []))], check=True)
    with path.open() as stream:
        rows = [dict((key, float(value)) for key, value in row.items()) for row in csv.DictReader(stream)]
    if len(rows) != kept:
        raise ValueError(f"Invalid chain length in {path}")
    for i, row in enumerate(rows):
        if row["report"] != i:
            raise ValueError(f"Invalid sweep order in {path}")
        for k in (1, 2):
            x, y, u, v = [row[f"{key}{k}"] for key in ("plus", "minus", "union", "at_least_two")]
            if abs(u-(x+y-x*y))>1e-10 or min(x,y,v)<-1e-10 or min(u-v,v-x*y)<-1e-10:
                raise ValueError(f"Invalid event counts in {path}")
    if ranks:
        for row in rows:
            a,b=row["largest_plus"],row["largest_minus"]
            first,second=row["largest"],row["second"]
            total=row["lin_plus"]+row["lin_minus"]
            if not all(math.isfinite(value) for value in row.values()):
                raise ValueError(f"nonfinite rank sample in {path}")
            if (min(a,b,second)<0 or abs(first-max(a,b))>1e-12 or second+1e-12<min(a,b)
                or first+1e-12<second or first+second>total+1e-12
                or a>row["lin_plus"]+1e-12 or b>row["lin_minus"]+1e-12
                or abs(total-2*row["lr"])>1e-10 or row["variance"]<=0):
                raise ValueError(f"rank, moments, or color mass mismatch in {path}")
    # Smaller sizes have archived ordinary runs for deterministic replay; at 256
    # the predeclared rank holdout is a fresh one-pass draw.
    replay = minimum == 2 or (ranks and side != 256)
    if replay:
        baseline = RAW / f"{side}-{index}-{kept}.csv"
        with baseline.open() as stream:
            original = list(csv.DictReader(stream))
        if len(original) != len(rows):
            raise ValueError("replica replay length mismatch")
        if any(r[k] != float(old[k]) for r,old in zip(rows,original)
               for k in ("report","variance","lin_plus","lin_minus","lin_pairs","m4")):
            raise ValueError("replica replay mismatch")
        for row,old in zip(rows,original):
            if ranks:
                continue
            for tag in ("1","2"):
                if abs(row["ordinary_union"+tag]-float(old["union"+tag]))>1e-12:
                    raise ValueError("one-per-side mark replay mismatch")
                if (row["ordinary_ceiling"+tag]+1e-12 < float(old["plus"+tag])*float(old["minus"+tag])
                    or row["ceiling"+tag]+1e-12 < row["plus"+tag]*row["minus"+tag]
                    or row["lin_ceiling"]+1e-12 < row["lin_plus"]*row["lin_minus"]):
                    raise ValueError("invalid uncolored ceiling")
    record = dict(file=str(path.relative_to(OUTPUT)), start=start, seeds=seeds, baseline_replay=replay,
                  sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    return rows, record


def averages(rows):
    means = {k: statistics.fmean(r[k] for r in rows) for k in rows[0] if k != "report"}
    for tag, a, b in [("lin", "lin_plus", "lin_minus"), ("1", "plus1", "minus1"), ("2", "plus2", "minus2")]:
        means["joint"+tag] = statistics.fmean(r[a]*r[b] for r in rows)
    return means


def estimate(chains):
    def mean(k):
        return statistics.fmean(c[k] for c in chains)

    def cross(f, g):
        return statistics.fmean(f(a)*g(b) for i, a in enumerate(chains) for j, b in enumerate(chains) if i != j)

    def independent(a, b):
        return cross(lambda c: c[a], lambda c: c[b])

    norm = mean("variance")**2
    out = dict(variance_ratio=mean("variance"))
    for tag, a, b in [("lin","lin_plus","lin_minus"),("1","plus1","minus1"),("2","plus2","minus2")]:
        product = independent(a,b)
        joint = mean("joint"+tag)
        gap = product-joint
        coefficient = 12/norm/(1 if tag=="lin" else int(tag)**4)
        out.update({f"{tag}_{key}": val for key,val in
                    [("plus",mean(a)),("minus",mean(b)),("independent",product),("joint",joint),
                     ("gap",gap),("relative_gap",gap/product),("lower",coefficient*gap)]})
        if tag != "lin":
            u,v="union"+tag,"at_least_two"+tag
            total = lambda c: c[u]+c[v]
            blind = .25*cross(total,total)-mean(v)
            out.update({tag+"_union":mean(u),tag+"_two":mean(v)})
        else:
            total = lambda c: c[a]+c[b]
            blind = .25*cross(total,total)-mean("lin_pairs")
        out.update({tag+"_blind_gap":blind,tag+"_blind_lower":coefficient*blind})
    if "lin_ceiling" in chains[0]:
        total_lin = lambda c: c["lin_plus"]+c["lin_minus"]
        linear = .25*cross(total_lin,total_lin)-mean("lin_ceiling")
        out.update(lin_partition_gap=linear,lin_partition_lower=12*linear/norm)
        for k in (1,2):
            tag=str(k)
            for prefix in ("","ordinary_"):
                j,u=prefix+"ceiling"+tag,prefix+"union"+tag
                total=lambda c: c[u]+c[j]
                partition=.25*cross(total,total)-mean(j)
                out.update({prefix+tag+"_partition_gap":partition,
                            prefix+tag+"_partition_lower":12*partition/(k**4*norm),
                            prefix+tag+"_joint_ceiling":mean(j)})
    wick = independent("left","right")+2*independent("lr","lr")-mean("m4")
    out["six_native_wick"]=6*wick/norm
    return out


def run(side, jobs, count, allow_run, minimum):
    source, unit = calibration(side)
    kept = PROTOCOL[side]
    start = time.monotonic()
    with concurrent.futures.ThreadPoolExecutor(jobs) as pool:
        results = list(pool.map(lambda i: chain(side,i,kept,unit,allow_run,minimum),range(count)))
    rows, records = zip(*results)
    all_keys = [seed for record in records for seed in record["seeds"]]
    if len(set(all_keys)) != len(all_keys):
        raise ValueError("RNG key reused")
    cs = [averages(r) for r in rows]
    central = estimate(cs)
    leaves = [estimate(cs[:i]+cs[i+1:]) for i in range(count)]
    error = {k: math.sqrt(count-1)*statistics.pstdev(l[k] for l in leaves) for k in central}
    halves = [estimate([averages(r[:kept//2]) for r in rows]),estimate([averages(r[kept//2:]) for r in rows])]
    report = dict(side=side, chains=count, kept=kept, burn=1024, stride=8, primary_rate=1, cut_axis=0, minimum_marks_per_side=minimum,
                  calibration_source=source, frozen_unit=unit, central=central, chain_se=error, halves=halves, records=records)
    tag = "" if minimum == 1 else "-twice"
    dest = OUTPUT / f"seam-replica-cut{tag}-{side}-{count}-{kept}.json"
    dest.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    shown = ["1_gap","1_relative_gap","1_lower","1_blind_gap","lin_lower","lin_blind_lower","six_native_wick"]
    if minimum == 2:
        shown.extend(["ordinary_1_partition_lower","1_blind_lower","lin_partition_lower"])
    print(side, round(time.monotonic()-start,1),
          [(k,round(central[k],6),round(error[k],6)) for k in shown], flush=True)


def cross_mean(a,b):
    return statistics.fmean(x*y for i,x in enumerate(a) for j,y in enumerate(b) if i!=j)


def train_ranks(chains):
    # Fixed grid in the independent frozen calibration units; only L=16 trains.
    grid = [k/40. for k in range(1,81)]
    p1 = {t:[statistics.fmean(r["largest"]>=t for r in rows) for rows in chains] for t in grid}
    p2 = {t:statistics.fmean(r["second"]>t for rows in chains for r in rows) for t in grid}
    return max(((t0,t1) for t0 in grid for t1 in grid if t0<t1),
               key=lambda pair:(pair[1]-pair[0])**2*
                   (cross_mean(p1[pair[1]],p1[pair[1]])/4-p2[pair[0]]))


def rank_statistics(chains,t0,t1):
    width=t1-t0
    def moment(f):
        return [statistics.fmean(map(f,rows)) for rows in chains]
    avg=statistics.fmean
    scale=avg(moment(lambda r:r["variance"]))**2
    prob1=moment(lambda r:r["largest"]>=t1)
    prob2=moment(lambda r:r["second"]>t0)
    signal=cross_mean(prob1,prob1)/4-avg(prob2)
    peak=moment(lambda r:r["largest"])
    runner=moment(lambda r:r["second"])
    squared=cross_mean(peak,peak)
    mixed=avg(moment(lambda r:r["largest"]*r["second"]))
    # Each random substitute for E M1 is independent of the indexed chain.
    # Convexity of (M1-m/2)_+ makes this a conservative plug-in penalty in expectation.
    penalties=[]
    for i,rows in enumerate(chains):
        external=avg(peak[:i]+peak[i+1:])
        penalties.append(avg(r["second"]*max(0.,r["largest"]-external/2) for r in rows))
    cap=lambda x:min(width,max(0.,x-t0))
    plus=moment(lambda r:cap(r["largest_plus"]))
    minus=moment(lambda r:cap(r["largest_minus"]))
    joint=avg(moment(lambda r:cap(r["largest_plus"])*cap(r["largest_minus"])))
    factor=16/(3*scale)
    # Training side 16 has E M1/2 = 0.10577. Round to one decimal for the held-out check.
    a=.1
    score=avg(moment(lambda r:a*(r["largest"]-a)-r["second"]*max(0.,r["largest"]-a)))
    def bounded_score(r):
        m=min(1.,r["largest"])
        z=min(1.,r["second"])
        return a*(m-a)-z*max(0.,m-a)
    capped=avg(moment(bounded_score))
    return dict(rank_bounded_lower=factor*capped,rank_bounded_mean=capped,
                rank_fixed_lower=factor*score,rank_fixed_mean=score,p_first=avg(prob1),p_second=avg(prob2),threshold_gap=signal,
                threshold_lower=factor*width**2*signal,
                clip_color_lower=factor*(cross_mean(plus,minus)-joint),
                mean_first=avg(peak),mean_second=avg(runner),pair=mixed,shifted_pair=avg(penalties),
                first_squared=squared,rank_first_lower=factor*(squared/4-mixed),
                rank_shift_lower=factor*(squared/4-avg(penalties)),variance_ratio=math.sqrt(scale))


def rank_run(sides,jobs,count,allow_run):
    for side in sides:
        source,unit=calibration(side)
        kept=PROTOCOL[side]
        with concurrent.futures.ThreadPoolExecutor(jobs) as pool:
            data=list(pool.map(lambda i:chain(side,i,kept,unit,allow_run,1,True),range(count)))
        rows,records=map(list,zip(*data))
        keys=[seed for record in records for seed in record["seeds"]]
        if len(set(keys))!=len(keys):
            raise ValueError("RNG key reused among rank chains")
        training=OUTPUT / f"seam-replica-cut-ranks-16-{count}-{PROTOCOL[16]}.json"
        if side==16:
            t0,t1=train_ranks(rows)
        else:
            t0,t1=json.loads(training.read_text())["thresholds"]
        def rank_estimate(groups):
            central=rank_statistics(groups,t0,t1)
            leaves=[rank_statistics(groups[:i]+groups[i+1:],t0,t1) for i in range(len(groups))]
            error={k:math.sqrt(len(groups)-1)*statistics.pstdev(l[k] for l in leaves) for k in central}
            return dict(central=central,chain_se=error)
        result=rank_estimate(rows)
        central,error=result["central"],result["chain_se"]
        middle=kept//2
        halves=[rank_estimate([r[:middle] for r in rows]),rank_estimate([r[middle:] for r in rows])]
        start_groups={start:rank_estimate([r for r,provenance in zip(rows,records) if provenance["start"]==start])
                      for start in ("ordered","random") if sum(f["start"]==start for f in records)>=3}
        report=dict(side=side,chains=count,kept=kept,beta=0.221654626,burn=1024,stride=8,
                    thresholds=[t0,t1],fixed_score_scale=.1,fixed_score_cap=1.,training=training.name,grid="k/40, k=1..80, t1>t0",
                    calibration_source=source,frozen_unit=unit,central=central,chain_se=error,
                    halves=halves,start_groups=start_groups,records=records,counts_first=sum(r["largest"]>=t1 for c in rows for r in c),
                    counts_second=sum(r["second"]>t0 for c in rows for r in c))
        dest=OUTPUT / f"seam-replica-cut-ranks-{side}-{count}-{kept}.json"
        dest.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
        print(side,(t0,t1),[(k,round(central[k],8),round(error[k],8)) for k in
              ("p_first","p_second","threshold_lower","clip_color_lower","rank_first_lower","rank_shift_lower","rank_fixed_lower","rank_bounded_lower")],flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sides",type=int,nargs="+",choices=PROTOCOL,default=[16,32,64])
    ap.add_argument("--chains",type=int,default=8)
    ap.add_argument("--minimum",type=int,choices=(1,2),default=1)
    ap.add_argument("--jobs",type=int,default=3)
    ap.add_argument("--ranks",action="store_true",help="replay top two uncolored crossing masses")
    ap.add_argument("--collect",action="store_true")
    args=ap.parse_args()
    if args.chains<3 or args.jobs<1:
        ap.error("need at least three chains and one worker")
    if args.ranks:
        rank_run(args.sides,args.jobs,args.chains,args.collect)
    else:
        for side in args.sides:
            run(side,args.jobs,args.chains,args.collect,args.minimum)
