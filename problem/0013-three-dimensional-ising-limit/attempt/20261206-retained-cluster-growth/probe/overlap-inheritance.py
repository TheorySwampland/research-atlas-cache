"""Measure ranked child inheritance under the retained FK bond realization."""

import argparse
import csv
import gzip
import json
import math
import runpy
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BULK = runpy.run_path(str(HERE / "bulk-overlap.py"))
SIDES, CHAINS, FRAMES, PAIRS, IDENTITY = (BULK[k] for k in ("SIDES", "CHAINS", "FRAMES", "PAIRS", "IDENTITY"))
widths = BULK["widths"]
jackknife = BULK["RANK"]["jackknife"]
SCOPES = ("inner", "cropped", "full")
RANKS = (1, 4, 16)
CHILDREN = tuple(f"child{i}_max" for i in range(8))
PARENT = ("max_square", "square", "within", "t3")
ANCHORS = (*(f"anchor{i}_mass" for i in range(8)), "oracle1_square", "oracle4_square")
PICKED = ("y_square", "y_diag", "y_children", "t3_retained")
SCORED = (*PARENT, *ANCHORS, *(f"{k}{r}" for r in RANKS for k in PICKED))
FIELDS = (*IDENTITY, *CHILDREN, "baseline", *(f"{g}_{k}" for g in SCOPES for k in SCORED))
ARCHIVE = HERE / "overlap-inheritance-rows.csv.gz"


def decode(stream, L=None):
    return [{k: L if k == "L" and L is not None else int(row[k]) for k in FIELDS} for row in csv.DictReader(stream)]


def build(directory):
    binary = directory / "overlap-inheritance"
    subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                    HERE / "overlap-inheritance.cpp", "-o", binary], check=True)
    return binary


def replay(binary, directory, spins, labels, L):
    files = []
    for c in CHAINS:
        source = BULK["ENERGY"]["spin_path"](spins, L, c)
        label = labels / f"labels-{L}-{c}.bin"
        if source.stat().st_size != FRAMES*L**3 or label.stat().st_size != FRAMES*2*max(widths(L))**3*4:
            raise ValueError(f"unexpected retained source length at {(L,c)}")
        if BULK["ENERGY"]["audit_path"](spins, L, c).exists():
            BULK["ENERGY"]["verify_capture"](spins, L, c, FRAMES)
        files.extend((source, label))
    out = directory / f"rows-{L}.csv"
    seeds = "".join(f"{BULK['seed'](L,c,i)}\n" for i in range(FRAMES) for c in CHAINS)
    subprocess.run([binary, str(L), str(FRAMES), str(BULK["BETA"]), out, *files],
                   input=seeds, text=True, check=True)
    with out.open() as stream:
        return decode(stream, L)


def summarize(rows):
    prior = {tuple(r[k] for k in IDENTITY): r for r in BULK["read_archive"](BULK["ARCHIVE"])}
    largest = {}
    with gzip.open(HERE / "overlap-mark-rows.csv.gz", "rt") as stream:
        for row in csv.DictReader(stream):
            ident = tuple(int(row[k]) for k in IDENTITY)
            largest[ident, row["scope"]] = int(row["top1_square"])
    groups = defaultdict(list)
    for row in rows:
        ident = tuple(row[k] for k in IDENTITY)
        L, _, _, _, w = ident
        old = prior.pop(ident)
        maxima = [row[k] for k in CHILDREN]
        baseline = row["baseline"]
        if baseline != sum(m*m for m in maxima) or not (1 <= min(maxima) <= max(maxima) <= (w//2)**3):
            raise ValueError(f"invalid child maximum at {ident}")
        for g in SCOPES:
            K, S, within, T = (row[f"{g}_{k}"] for k in PARENT)
            if not (w**3 <= within <= S <= w**6 and baseline <= within and max(maxima)**2 <= K <= S
                    and 0 <= T <= w**9 and T % 6 == 0):
                raise ValueError(f"invalid parent histogram at {(ident,g)}")
            completion = [row[f"{g}_{k}"] for k in ANCHORS[:8]]
            oracle1, oracle4 = (row[f"{g}_{k}"] for k in ANCHORS[8:])
            if not (all(m >= k for k,m in zip(maxima,completion)) and max(completion)**2 == oracle1
                    and row[f"{g}_y_square1"] <= oracle1 <= oracle4 <= K and row[f"{g}_y_square4"] <= oracle4):
                raise ValueError(f"invalid completed anchor mass at {(ident,g)}")
            for r in RANKS:
                y, diag, children, retained = (row[f"{g}_{k}{r}"] for k in PICKED)
                if not (max(maxima)**2 <= y <= K and 1 <= diag <= y and 1 <= children <= 8 and
                        0 <= retained <= T and retained % 6 == 0):
                    raise ValueError(f"invalid ranked selection at {(ident,g,r)}")
            if g in ("cropped", "full") and (S, within, S-within, K) != (
                old[f"{g}_square"], old[f"{g}_within"], old[f"{g}_cross"], largest[ident,g]
            ):
                raise ValueError(f"old parent square statistics disagree at {(ident,g)}")
        if w == L//2 and any(row[f"inner_{k}"] != row[f"cropped_{k}"] for k in SCORED):
            raise ValueError(f"complete inner box differs from its equal-size crop at {ident}")
        if any(not row[f"inner_{k}"] <= row[f"cropped_{k}"] <= row[f"full_{k}"] for k in ANCHORS):
            raise ValueError(f"completing the graph lost anchor mass at {ident}")
        groups[L,w].append(row)
    if prior:
        raise ValueError("some old FK pairs are missing")

    @cache
    def read(L, w, chains):
        kept = [r for r in groups[L,w] if r["left"] in chains and r["right"] in chains]
        n = len(kept)
        total = {k: sum(r[k] for r in kept) for k in FIELDS if k not in IDENTITY}
        result = {"baseline": total["baseline"]/n, "full_S": total["full_square"]/n}
        B, S = total["baseline"], total["full_square"]
        pooled_S32 = n*(S/n)**1.5
        mean_S32 = math.fsum(r["full_square"]**1.5 for r in kept)
        anchors = []
        for row in kept:
            squared = [row[k]**2 for k in CHILDREN]
            chosen = max(range(8), key=squared.__getitem__)
            anchors.append((row, squared, chosen, math.sqrt(row["baseline"])))
        for g in SCOPES:
            K, T = (total[f"{g}_{k}"] for k in ("max_square", "t3"))
            part = {
                "K2_over_B": K/B, "K2_over_full_S": K/S,
                "T3_over_full_ES32": T/mean_S32, "T3_over_full_ES_pow32": T/pooled_S32,
            }
            fixed = [(row[f"{g}_anchor{chosen}_mass"], root_B) for row, _, chosen, root_B in anchors]
            fixed_square = sum(m*m for m,_ in fixed)
            fixed_weighted = math.fsum(m*root_B for m,root_B in fixed)/B
            random_weighted = math.fsum(sum(k*row[f"{g}_anchor{i}_mass"] for i,k in enumerate(squared))/root_B
                                        for row,squared,_,root_B in anchors)/B
            part |= {
                "anchor_fixed_2_over_B": fixed_square/B,
                "anchor_fixed_weighted": fixed_weighted,
                "anchor_fixed_certificate": fixed_weighted**2,
                "anchor_random_weighted": random_weighted,
                "anchor_random_certificate": random_weighted**2,
                "anchor_oracle1_2_over_B": total[f"{g}_oracle1_square"]/B,
                "anchor_oracle4_2_over_B": total[f"{g}_oracle4_square"]/B,
                "anchor_oracle1_minus_fixed_2_over_B": (total[f"{g}_oracle1_square"]-fixed_square)/B,
                "anchor_fixed_minus_Y1_2_over_B": (fixed_square-total[f"{g}_y_square1"])/B,
            }
            for r in RANKS:
                Y, diag, nchild, picked_T3 = (total[f"{g}_{x}{r}"] for x in PICKED)
                part |= {
                    f"Y{r}_2_over_B": Y/B,
                    f"Y{r}_2_over_K2": Y/K,
                    f"Y{r}_2_over_full_S": Y/S,
                    f"Y{r}_diag_over_B": diag/B,
                    f"Y{r}_cross_over_B": (Y-diag)/B,
                    f"Y{r}_cross_share": (Y-diag)/Y,
                    f"Y{r}_children": nchild/n,
                    f"Y{r}_multi_child_frequency": sum(q[f"{g}_y_children{r}"] > 1 for q in kept)/n,
                    f"T3_r{r}_over_full_ES32": picked_T3/mean_S32,
                    f"T3_r{r}_over_full_ES_pow32": picked_T3/pooled_S32,
                }
            result |= {f"{g}_{k}": v for k,v in part.items()}
        for r in RANKS:
            for outer, inner in (("cropped", "inner"), ("full", "inner"), ("full", "cropped")):
                metric = f"Y{r}_2_over_B"
                result[f"{outer}_minus_{inner}_{metric}"] = result[f"{outer}_{metric}"] - result[f"{inner}_{metric}"]
        return result

    def get(kept, L, w, key):
        return read(L,w,tuple(kept[L]))[key]

    def estimate(L, w):
        return {k: jackknife((L,), lambda g: get(g,L,w,k)) for k in read(L,w,tuple(CHAINS))}

    def contrast(L1, w1, L2, w2):
        dimensions = (L1,) if L1 == L2 else (L1,L2)
        return {k: jackknife(dimensions, lambda g: get(g,L2,w2,k)-get(g,L1,w1,k))
                for k in read(L1,w1,tuple(CHAINS))}

    matched = [(L, L//4) for L in SIDES]
    fixed = {}
    for L in SIDES:
        ws = widths(L)
        fixed[L] = {f"{w}_to_{v}": contrast(L,w,L,v)
                    for w,v in sorted(set(zip(ws[:-1],ws[1:])) | {(ws[0],ws[-1])})}
    return {
        "original_frames": len(SIDES)*len(CHAINS)*FRAMES, "pair_windows": len(rows),
        "ranks_per_child": RANKS, "scopes": SCOPES,
        "scales": {L: {w: estimate(L,w) for w in widths(L)} for L in SIDES},
        "fixed_parent_differences": fixed,
        "matched_parent_differences": {f"{w1}_to_{w2}": contrast(L1,w1,L2,w2)
                       for (L1,w1),(L2,w2) in (*zip(matched[:-1],matched[1:]), (matched[0],matched[-1]))},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spins", type=Path, help="directory of the already retained native spin frames")
    parser.add_argument("--labels", type=Path, help="directory of the retained cropped/full FK labels")
    parser.add_argument("--aggregate", type=Path, help="recompute summaries from the integer archive")
    args = parser.parse_args()
    if args.aggregate is not None and args.spins is None and args.labels is None:
        with gzip.open(args.aggregate, "rt") as stream:
            print(json.dumps(summarize(decode(stream)), indent=2))
        return
    if args.spins is None or args.labels is None or args.aggregate is not None:
        parser.error("supply --spins and --labels together, or --aggregate")
    with TemporaryDirectory(prefix="overlap-inheritance-") as tmp, ThreadPoolExecutor(len(SIDES)) as pool:
        directory = Path(tmp)
        binary = build(directory)
        rows = [row for part in pool.map(lambda L: replay(binary,directory,args.spins,args.labels,L), SIDES)
                for row in part]
    result = summarize(rows)
    with gzip.open(ARCHIVE, "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE/"overlap-inheritance-result.json").write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
