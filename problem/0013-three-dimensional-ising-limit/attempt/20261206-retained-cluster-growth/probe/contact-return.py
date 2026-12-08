"""Read the conditional contact return probability from the same frozen native leaf faces."""

import argparse
from array import array
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
import csv
from functools import cache
import gzip
import json
import math
from pathlib import Path
import runpy
from statistics import mean
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PAIR = runpy.run_path(str(HERE / "native-face-pair.py"))
SIDES, FRAMES, CHAINS = (PAIR[k] for k in ("SIDES", "FRAMES", "CHAINS"))
ARCHIVE = HERE / "contact-return-rows.csv.gz"
FRACTIONS = (1, 2, 3, 4)
OVERLAP_CAPS = (1, 2, 4, 8, 16)
BASE = ("L", "sample", "chain", "roots", "contacts", "output")
COLUMNS = (*BASE, *(f"{prefix}{j}" for j in FRACTIONS for prefix in ("touch", "area")),
           "target_large", "crowded", "separate_large_sum", "single_left", "single_right",
           "common", "exclusive", "one_hop_all", "common_fourth", "crowded_product",
           *(f"exclusive_cap_{k}" for k in OVERLAP_CAPS))


@cache
def grades(s, size, overlap):
    # The jth test requires the ratio size/overlap to reach s^(j/4).
    left, right = size**4, overlap**4
    return tuple(j for j in FRACTIONS if left >= right * s**j)


def read_side(directory, L):
    s = L // 4
    area = s*s
    cut = next(x for x in range(s, area+1) if x**4 >= s**5)
    rows = []
    paths = [directory / f"inner-{L}-{chain}.bin" for chain in CHAINS]
    if any(p.stat().st_size != 4*FRAMES*24*area for p in paths):
        raise ValueError("unexpected native trace length")
    with ExitStack() as stack:
        streams = [stack.enter_context(p.open("rb")) for p in paths]
        for sample in range(FRAMES):
            planes = []
            for f in streams:
                frame = array("I")
                frame.fromfile(f, 24*area)
                planes.append(frame)
            batch = [dict.fromkeys(COLUMNS, 0) for _ in CHAINS]
            for chain, row in enumerate(batch):
                row.update(L=L, sample=sample, chain=chain)
            for slot in range(12):
                start = 2*slot*area
                left = [v[start:start+area] for v in planes]
                right = [v[start+area:start+2*area] for v in planes]
                ls, rs = list(map(Counter, left)), list(map(Counter, right))
                large_right = [[b[x] >= s for x in tags] for b, tags in zip(rs, right)]
                for chain, row in enumerate(batch):
                    a, b = ls[chain], rs[chain]
                    row["roots"] += sum(size for size in a.values() if size >= cut)
                    pairs = Counter(zip(left[chain], right[chain]))
                    for (u, v), n in pairs.items():
                        size, target = a[u], b[v]
                        row["single_left"] += n * size
                        row["single_right"] += n * target
                        row["common"] += n * n
                        exclusive = (size-n)*(target-n)
                        row["exclusive"] += exclusive
                        for cap in OVERLAP_CAPS:
                            if n <= cap:
                                row[f"exclusive_cap_{cap}"] += exclusive
                        row["one_hop_all"] += size*target
                        row["common_fourth"] += n**5
                        if n**3 > s:
                            row["crowded_product"] += n*size*target
                        if size < cut:
                            continue
                        contact, mass = size*n, size*target
                        row["contacts"] += contact
                        row["output"] += mass
                        for j in grades(s, target, n):
                            row[f"touch{j}"] += contact
                            row[f"area{j}"] += mass
                        if target >= s:
                            row["target_large"] += contact
                            if n*n > s:
                                row["crowded"] += contact
                    # Save the unnormalised result for each distinct right chain.
                    # Deleting a chain later requires dropping both of its roles.
                    for other in CHAINS:
                        if chain == other:
                            continue
                        value = sum(a[x] for x, yes in zip(left[chain], large_right[other])
                                    if yes and a[x] >= cut)
                        row["separate_large_sum"] += value
                        row[f"with_{other}"] = row.get(f"with_{other}", 0) + value
                        product_mass = sum(a[x] * rs[other][y] for x,y in zip(left[chain],right[other]))
                        row[f"prod_{other}"] = row.get(f"prod_{other}", 0) + product_mass
            for row in batch:
                row[f"with_{row['chain']}"] = 0
                row[f"prod_{row['chain']}"] = 0
            rows.extend(batch)
    return rows


def compare_previous(rows):
    archive = HERE / "native-face-collision-rows.csv.gz"
    with gzip.open(archive, "rt") as stream:
        trials = list(csv.DictReader(stream))
    old = {(int(r["L"]),int(r["sample"]),int(r["left"])): r for r in trials
           if r["left"] == r["right"] and int(r["H"]) == 2}
    unconditioned = {(int(r["L"]),int(r["sample"]),int(r["left"]),int(r["right"])): r
                     for r in trials if int(r["H"]) == 0}
    for row in rows:
        key = tuple(row[k] for k in ("L","sample","chain"))
        previous = old[key]
        unit = 12 * (row["L"]//4)**2
        for name, field in (("roots", "P"), ("contacts", "F0"), ("output", "Y")):
            if abs(row[name] - float(previous[field])*unit) > 1e-5:
                raise ValueError(f"contact audit failed at {key}: {name}")
        for other in CHAINS:
            record = unconditioned[(*key, other)]
            if other == row["chain"]:
                value, reference = row["one_hop_all"], float(record["Y"])*unit
            else:
                value, reference = row[f"prod_{other}"], float(record["F1"])*unit
            if not math.isclose(value, reference, abs_tol=1e-5, rel_tol=1e-12):
                raise ValueError(f"unconditioned contact audit failed at {key}, {other}")


def summarize(rows):
    expected={(L,i,c) for L in SIDES for i in range(FRAMES) for c in CHAINS}
    if len(rows) != len(expected) or {(r["L"],r["sample"],r["chain"]) for r in rows} != expected:
        raise ValueError("incomplete contact-return data")
    by_chain = {(L,c):Counter() for L in SIDES for c in CHAINS}
    for r in rows:
        if r["separate_large_sum"] != sum(r[f"with_{j}"] for j in CHAINS):
            raise ValueError("mismatched independent source roles")
        if r["single_left"]+r["single_right"]-r["common"]+r["exclusive"] != r["one_hop_all"]:
            raise ValueError("pointed one-hop decomposition failed")
        by_chain[r["L"],r["chain"]].update({k:v for k,v in r.items() if k not in BASE[:3]})

    @cache
    def values(L, chains):
        c = sum((by_chain[L,i] for i in chains),Counter())
        touch, output, roots = c["contacts"], c["output"], c["roots"]
        s = L//4
        separate = sum(by_chain[L,i][f"with_{j}"] for i in chains for j in chains if j!=i)
        separate /= (len(chains)-1)*touch
        result = {"probability":roots/(len(chains)*FRAMES*12*s*s), "source":touch/roots,
                  "dilation":output/touch, "conditional_output":output/roots,
                  "native_large":c["target_large"]/touch, "independent_large":separate,
                  "crowded":c["crowded"]/touch,
                  "certified_half_tail":max(0.,separate-c["crowded"]/touch)}
        for name in ("single_left","single_right","common","exclusive","one_hop_all","common_fourth",
                     "crowded_product",*(f"exclusive_cap_{k}" for k in OVERLAP_CAPS)):
            result[name] = c[name] / (len(chains)*FRAMES*12*s*s)
        product_sum = sum(by_chain[L,i][f"prod_{j}"] for i in chains for j in chains if j != i)
        independent_product = product_sum / (len(chains)*(len(chains)-1)*FRAMES*12*s*s)
        result["independent_product"] = independent_product
        result["truncated_product_lower"] = max(0., independent_product-result["crowded_product"]) / s**(1/3)
        for j in FRACTIONS:
            fraction = c[f"touch{j}"]/touch
            result[f"tail_{j}"] = fraction
            result[f"scale_tail_{j}"] = fraction*s**(j/4)
            result[f"excess_share_{j}"] = (c[f"area{j}"]-c[f"touch{j}"])/(output-touch)
        return result

    jack = PAIR["RANK"]["jackknife"]
    sizes, slopes = {}, {}
    for L in SIDES:
        sizes[L] = {m:jack((L,),lambda g:values(L,tuple(g[L]))[m]) for m in values(L,CHAINS)}
    for lo,hi in ((64,128),(128,256),(64,256)):
        slopes[f"{lo//4}_to_{hi//4}"] = {
            m:jack((lo,hi),lambda g:math.log(values(hi,tuple(g[hi]))[m] /
                                              values(lo,tuple(g[lo]))[m])/math.log(hi/lo))
            for m in ("source","dilation","conditional_output","common","exclusive","one_hop_all","common_fourth",
                      *(f"exclusive_cap_{k}" for k in OVERLAP_CAPS),
                      *(f"scale_tail_{j}" for j in FRACTIONS))}
    return {"sizes":sizes, "effective_exponents":slopes}


def collect(directory, jobs):
    with ThreadPoolExecutor(jobs) as workers:
        parts=list(workers.map(lambda L:read_side(directory,L),SIDES))
    return [r for chunk in parts for r in chunk]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--traces", type=Path, help="use verified inner-L-chain.bin records")
    parser.add_argument("--summarize", action="store_true")
    parser.add_argument("--jobs", type=int, default=5)
    args = parser.parse_args()
    if args.summarize:
        with gzip.open(ARCHIVE,"rt") as f:
            rows=[{k:int(v) for k,v in r.items()} for r in csv.DictReader(f)]
        compare_previous(rows)
        print(json.dumps(summarize(rows),indent=2))
        return
    if args.traces:
        rows = collect(args.traces,args.jobs)
    else:
        with TemporaryDirectory(prefix="contact-return-") as tmp:
            directory = Path(tmp)
            PAIR["BRIDGE"]["native_header"](directory)
            binary=directory/"pair"
            subprocess.run(["c++","-std=c++20","-O3","-I",directory,HERE/"native-face-pair.cpp","-o",binary],check=True)
            with ThreadPoolExecutor(args.jobs) as pool:
                tasks=[pool.submit(PAIR["capture"],binary,directory,L,c) for L in reversed(SIDES) for c in CHAINS]
                for task in tasks:
                    task.result()
            rows = collect(directory,args.jobs)
    compare_previous(rows)
    result = summarize(rows)
    with gzip.open(ARCHIVE,"wt",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=(*COLUMNS,*(f"with_{c}" for c in CHAINS),*(f"prod_{c}" for c in CHAINS)))
        writer.writeheader()
        writer.writerows(rows)
    (HERE/"contact-return-result.json").write_text(json.dumps(result,indent=2)+"\n")


if __name__ == "__main__":
    main()
