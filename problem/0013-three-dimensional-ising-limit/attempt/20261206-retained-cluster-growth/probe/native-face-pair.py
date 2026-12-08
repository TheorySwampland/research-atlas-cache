"""Separate same-parent coupling from the marginal effect of embedding a leaf in a native box."""

import argparse
from array import array
import csv
import gzip
import json
import math
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from itertools import islice
from pathlib import Path
import runpy
from statistics import mean
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BRIDGE = runpy.run_path(str(HERE / "seed-bridge.py"))
RANK = runpy.run_path(str(HERE / "seed-bridge-rank.py"))
SIDES, FRAMES = BRIDGE["SIZES"], BRIDGE["FRAMES"]
CHAINS = tuple(range(4))
FIELDS = ("L", "sample", "left", "right", "slot", "d0", "d1", "d2", "d3", "d4", "d5",
          "priced", "top1", "top4", "top16", "root_mean")
ARCHIVE = HERE / "native-face-pair-rows.csv.gz"


def capture(binary, tmp, L, c):
    meta = BRIDGE["REPLAY"]["sample_metadata"](L, c)
    trace = tmp / f"inner-{L}-{c}.bin"
    original = BRIDGE["REPLAY"]["OLD_DATA"] / f"free-{L}-{c}.csv"
    log = subprocess.check_output(
        [binary, "capture", str(L), str(meta["seed"]), str(meta["burn"]), str(FRAMES), trace], text=True
    ).splitlines()
    keys = ["native_root_open", "native_second"] + [f"native_a{i}" for i in range(1,257)]
    with original.open() as f:
        expected = [[int(r[k]) for k in keys] for r in islice(csv.DictReader(f), FRAMES)]
    if (list(list(map(int, row.split(","))) for row in log) != expected or len(expected) != FRAMES
        or trace.stat().st_size != FRAMES*24*(L//4)**2*4):
        raise ValueError(f"native FK replay mismatch at {L}, chain {c}")
    return trace


def audit_sets(traces, L, trials):
    area = (L//4)**2
    frames = []
    for trace in traces[:2]:
        sites = array("I")
        with trace.open("rb") as f:
            sites.fromfile(f, 24*area)
        frames.append(sites)
    for trial in trials:
        l, r, slot = (int(trial[k]) for k in ("left", "right", "slot"))
        wings = [frames[l][2*slot*area:(2*slot+1)*area], frames[r][(2*slot+1)*area:(2*slot+2)*area]]
        hist = list(map(Counter, wings))
        max_mass, top = [0]*6, [0]*3
        for start in range(2):
            w = start
            root = max(hist[w], key=hist[w].get)
            positions = {j for j, tag in enumerate(wings[w]) if tag == root}
            for d in range(6):
                max_mass[d] = max(max_mass[d],len(positions))
                if d == 3:
                    sizes = sorted(Counter(wings[w][j] for j in positions).values(),reverse=True)
                    top = [max(old,sum(sizes[:k])) for old,k in zip(top,(1,4,16),strict=True)]
                w = 1-w
                labels = {wings[w][j] for j in positions}
                positions = {j for j,tag in enumerate(wings[w]) if tag in labels}
        if max_mass+top != [int(trial[k]) for k in (*FIELDS[5:11],"top1","top4","top16")]:
            raise ValueError("face-set dilation audit failed")
        if float(trial["root_mean"]) != sum(n*n for h in hist for n in h.values())/(2*area):
            raise ValueError("site-weighted trace audit failed")


def replay(jobs):
    rows = []
    with TemporaryDirectory(prefix="native-face-pair-") as temp, ThreadPoolExecutor(jobs) as workers:
        tmp=Path(temp)
        BRIDGE["native_header"](tmp)
        binary=tmp/"pair"
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-I",tmp,
                        HERE/"native-face-pair.cpp","-o",binary], check=True)
        pending={(L,c):workers.submit(capture,binary,tmp,L,c) for L in reversed(SIDES) for c in CHAINS}
        for L in SIDES:
            traces=[pending[L,c].result() for c in CHAINS]
            out=tmp/f"pairs-{L}.csv"
            subprocess.run([binary,"analyze",str(L),str(FRAMES),out,*traces],check=True)
            with out.open(newline="") as f:
                added=list(csv.DictReader(f))
            test=[r for r in added if r["sample"]=="0" and r["left"]=="0" and r["right"] in ("0","1")
                  and r["slot"] in ("0","4","8")]
            assert len(test)==6
            audit_sets(traces,L,test)
            rows.extend(added)
    return rows


def summarize(rows):
    grouped=defaultdict(list)
    keys=set()
    for r in rows:
        L,i,l,c,slot=(int(r[k]) for k in FIELDS[:5])
        key=L,i,l,c,slot
        if key in keys:
            raise ValueError("duplicate trace trial")
        keys.add(key)
        d=[int(r[k]) for k in FIELDS[5:11]]
        t=[int(r[k]) for k in ("top1","top4","top16")]
        if not (d==sorted(d) and 1 <= t[0] <= t[1] <= t[2] <= d[3] <= d[-1] <= (L//4)**2
                and d[0] <= float(r["priced"])+1e-8 and float(r["priced"]) <= (L//4)**2+1e-8):
            raise ValueError(f"invalid trace at {key}")
        grouped[L,l,c].append([float(r[k]) for k in FIELDS[5:]])
    if keys!={(L,i,l,c,h) for L in SIDES for i in range(FRAMES) for l in CHAINS for c in CHAINS for h in range(12)}:
        raise ValueError("incomplete trace set")
    cell={}
    for (L,l,c), block in grouped.items():
        s=L//4
        for j,metric in enumerate(FIELDS[5:]):
            v=[e[j] for e in block]
            cell[L,l,c,metric,"mean"]=mean(v)
            cell[L,l,c,metric,"log2"]=mean(map(math.log2,v))
            cell[L,l,c,metric,"hit"]=mean(x**3>=s**4 for x in v)
    def read(L, chains, same, metric, fn):
        return mean(cell[L,l,c,metric,fn] for l in chains for c in chains if (l==c)==same)
    jack=RANK["jackknife"]
    sizes={}
    for L in SIDES:
        sizes[L]={}
        for typ,same in (("native",True),("spliced",False)):
            sizes[L][typ]={metric:{fn:jack((L,),lambda g:read(L,g[L],same,metric,fn))
                                   for fn in ("mean","log2","hit")} for metric in FIELDS[5:]}
        sizes[L]["paired_native_minus_spliced_log2"]={
            metric: jack((L,),lambda g:read(L,g[L],True,metric,"log2")-read(L,g[L],False,metric,"log2"))
            for metric in FIELDS[5:]}
    slopes={}
    for lo,hi in ((64,128),(128,256),(64,256)):
        slopes[f"{lo//4}_to_{hi//4}"]={}
        for typ,same in (("native",True),("spliced",False)):
            slopes[f"{lo//4}_to_{hi//4}"][typ]={
                metric:jack((lo,hi),lambda g:(read(hi,g[hi],same,metric,"log2")-
                                              read(lo,g[lo],same,metric,"log2"))/math.log2(hi/lo))
                for metric in FIELDS[5:]}
    return {"sizes":sizes,"log_slopes":slopes}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs",type=int,default=6)
    parser.add_argument("--summarize",action="store_true")
    args=parser.parse_args()
    if args.summarize:
        with gzip.open(ARCHIVE,"rt") as f:
            print(json.dumps(summarize(list(csv.DictReader(f))),indent=2))
        return
    rows=replay(args.jobs)
    result=summarize(rows)
    with gzip.open(ARCHIVE,"wt",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE/"native-face-pair-result.json").write_text(json.dumps(result,indent=2)+"\n")


if __name__=="__main__":
    main()
