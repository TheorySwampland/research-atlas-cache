"""Rao–Blackwellize bulk overlap on independent, native-temperature FK replicas."""

import argparse
import csv
import gzip
import hashlib
import json
import math
import runpy
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ENERGY = runpy.run_path(str(HERE / "overlap-energy.py"))
SIDES, CHAINS, FRAMES, PAIRS = (ENERGY[k] for k in ("SIDES", "CHAINS", "FRAMES", "PAIRS"))
RANK = ENERGY["SEPARATED"]["RANK"]
BETA = RANK["BETA"]
SEED_SCHEME = "bulk-overlap/es/v1"
ARCHIVE = HERE / "bulk-overlap-rows.csv.gz"
SCOPES = ("cropped", "full")
IDENTITY = ("L", "sample", "left", "right", "w")
COUNTS = tuple(f"{scope}_{key}" for scope in SCOPES for key in ("square", "within", "cross"))
FRACTIONAL = tuple(f"{scope}_{key}" for scope in SCOPES for key in ("fractional", "fractional_within"))
Q_FIELDS = ("q_square", "q_within")
INTEGERS = (*IDENTITY, "left_seed", "right_seed", *COUNTS, *Q_FIELDS)
FIELDS = (*INTEGERS, *FRACTIONAL)


def seed(L, c, sample):
    text = f"{SEED_SCHEME}/{L}/{c}/{sample}"
    return int.from_bytes(hashlib.sha256(text.encode()).digest()[:8], "big")


def widths(L):
    return tuple(w for w in (8, 16, 32, 64) if w <= L//2)


def build(directory):
    binary = directory / "bulk-overlap"
    subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                    HERE / "bulk-overlap.cpp", "-o", binary], check=True)
    return binary


def sample_labels(binary, spins, temporary, L, c):
    source = ENERGY["spin_path"](spins, L, c)
    if source.stat().st_size != FRAMES * L**3:
        raise ValueError(f"unexpected spin length at {(L,c)}")
    if ENERGY["audit_path"](spins, L, c).exists():
        ENERGY["verify_capture"](spins, L, c, FRAMES)
    labels = temporary / f"labels-{L}-{c}.bin"
    seeds = "".join(f"{seed(L,c,i)}\n" for i in range(FRAMES))
    subprocess.run([binary, "sample", str(L), str(FRAMES), str(BETA), source, labels],
                   input=seeds, text=True, check=True)


def pair_labels(binary, directory, L):
    files = [directory / f"labels-{L}-{c}.bin" for c in CHAINS]
    if any(p.stat().st_size != FRAMES * 2 * max(widths(L))**3 * 4 for p in files):
        raise ValueError(f"incomplete center labels at L={L}")
    destination = directory / f"pairs-{L}.csv"
    subprocess.run([binary, "analyze", str(L), str(FRAMES), destination, *files], check=True)
    return destination


def collect(directory):
    with gzip.open(HERE / "overlap-energy-cube-rows.csv.gz", "rt") as stream:
        prior = {tuple(int(r[k]) for k in IDENTITY):
                 (int(r["overlap_square"]), int(r["within_overlap_square"])) for r in csv.DictReader(stream)}
    rows = []
    for L in SIDES:
        with (directory / f"pairs-{L}.csv").open() as stream:
            for raw in csv.DictReader(stream):
                i,a,b,w = (int(raw[k]) for k in IDENTITY[1:])
                q, qw = prior.pop((L,i,a,b,w))
                rows.append({"L":L, "sample":i, "left":a, "right":b, "w":w, "left_seed":seed(L,a,i),
                             "right_seed":seed(L,b,i), "q_square":q, "q_within":qw}
                            | {k:int(raw[k]) for k in COUNTS} | {k:float(raw[k]) for k in FRACTIONAL})
    if prior:
        raise ValueError("some archived spin overlaps are missing")
    return rows


def read_archive(path):
    with gzip.open(path, "rt") as stream:
        return [{k:int(r[k]) for k in INTEGERS} | {k:float(r[k]) for k in FRACTIONAL}
                for r in csv.DictReader(stream)]


def summarize(rows):
    seen, groups = set(), defaultdict(list)
    for r in rows:
        L,i,a,b,w = (r[k] for k in IDENTITY)
        ident = L,i,a,b,w
        volume = w**3
        if ident in seen or (r["left_seed"],r["right_seed"]) != (seed(L,a,i),seed(L,b,i)):
            raise ValueError(f"duplicate measurement or changed seed at {ident}")
        seen.add(ident)
        for scope in SCOPES:
            n, within, cross = (r[f"{scope}_{key}"] for key in ("square","within","cross"))
            f, fw = (r[f"{scope}_{key}"] for key in ("fractional","fractional_within"))
            if not (volume <= within <= n <= volume**2 and n == within+cross and cross % 2 == 0
                    and volume*(1-1e-10) <= fw <= f*(1+1e-10) <= n*(1+2e-10)
                    and fw <= within*(1+1e-10)):
                raise ValueError(f"invalid overlap histogram at {(ident,scope)}")
        if any(r[f"full_{key}"] < r[f"cropped_{key}"] for key in ("square","within","cross")) or any(
            r[f"full_{key}"]*(1+1e-10) < r[f"cropped_{key}"] for key in ("fractional","fractional_within")
        ):
            raise ValueError(f"completing the parent lost connections at {ident}")
        gains = {scope: r[f"{scope}_fractional"] - r[f"{scope}_fractional_within"] for scope in SCOPES}
        if gains["full"] + 1e-10*r["full_fractional"] < gains["cropped"]:
            raise ValueError(f"fractional gain shrank when restoring edges at {ident}")
        if not 0 <= r["q_square"] <= r["q_within"]*8 <= volume**2:
            raise ValueError(f"invalid archived spin overlap at {ident}")
        groups[L,w,a,b].append(r)
    expected = {(L,i,a,b,w) for L in SIDES for i in range(FRAMES) for a,b in PAIRS for w in widths(L)}
    if seen != expected:
        raise ValueError("incomplete replica pair and width archive")
    sums = {k: {s: (math.fsum(r[s] for r in entries) if s in FRACTIONAL else sum(r[s] for r in entries))
                for s in (*COUNTS,*Q_FIELDS,*FRACTIONAL)} for k,entries in groups.items()}

    @cache
    def read(L,w,chains):
        pairs = list(combinations(chains,2))
        denom = len(pairs)*FRAMES*w**3
        sums_by_pair = [sums[L,w,a,b] for a,b in pairs]
        full,crop,cross,crop_cross,q,qw = (sum(t[k] for t in sums_by_pair) for k in
            ("full_square","cropped_square","full_cross","cropped_cross","q_square","q_within"))
        if not q:
            raise ValueError("archived signed overlap denominator is zero")
        result = {
            "full_Z": full/denom, "cropped_Z": crop/denom, "full_F": cross/full,
            "cropped_F": crop_cross/crop, "cropped_cross_over_full": crop_cross/full,
            "q_Z": q/denom, "q_F": (q-qw)/q, "paired_Z_minus_q": (full-q)/denom,
            "paired_F_minus_q": cross/full-(q-qw)/q,
        }
        for k in FRACTIONAL:
            result[k] = math.fsum(t[k] for t in sums_by_pair)/denom
        for scope in SCOPES:
            result[f"{scope}_gain"] = result[f"{scope}_fractional"] - result[f"{scope}_fractional_within"]
        return result

    def metric(groups,L,w,k):
        return read(L,w,tuple(groups[L]))[k]

    def estimate(L,w):
        return {k:RANK["jackknife"]((L,),lambda g:metric(g,L,w,k)) for k in read(L,w,tuple(CHAINS))}

    def contrast(a,w0,b,w1):
        dims = (a,) if a==b else (a,b)
        return {k:RANK["jackknife"](dims,lambda g:metric(g,b,w1,k)-metric(g,a,w0,k))
                for k in read(a,w0,tuple(CHAINS))}

    def powers(L,w,v):
        return {k:RANK["jackknife"]((L,),lambda g:math.log(metric(g,L,v,k)/metric(g,L,w,k))/math.log(v/w))
                for k in ("full_Z","cropped_Z",*FRACTIONAL)}

    ladders = {}
    doubling = {}
    growth = {}
    for L in SIDES:
        ws = widths(L)
        ladders[L] = {w:estimate(L,w) for w in ws}
        steps = [*zip(ws[:-1],ws[1:]),(ws[0],ws[-1])]
        doubling[L] = {f"{w}_to_{v}":contrast(L,w,L,v) for w,v in steps}
        growth[L] = {f"{w}_to_{v}":powers(L,w,v) for w,v in steps}
    cross_width = {w:contrast(128,w,256,w) for w in widths(128)}
    growth_difference = {
        k:RANK["jackknife"]((128,256),lambda g:
            (metric(g,256,64,k)-metric(g,256,32,k))-(metric(g,128,64,k)-metric(g,128,32,k)))
        for k in ("full_Z","full_F","cropped_cross_over_full","full_fractional","cropped_fractional")
    }
    return {
        "beta":BETA, "bond_probability":-math.expm1(-2*BETA), "seed_scheme":SEED_SCHEME,
        "sizes":ladders, "width_changes":doubling, "effective_exponents":growth, "256_minus_128":cross_width,
        "change_32_to_64_parent_difference":growth_difference,
    }


def write(rows):
    result = summarize(rows)
    with gzip.open(ARCHIVE,"wt",newline="") as stream:
        writer = csv.DictWriter(stream,fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE/"bulk-overlap-result.json").write_text(json.dumps(result,indent=2)+"\n")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs",type=int,default=8)
    source=parser.add_mutually_exclusive_group()
    source.add_argument("--spins",type=Path,help="read a verified native spin directory")
    source.add_argument("--aggregate",type=Path,help="summarize the archived joint intersection counts")
    args=parser.parse_args()
    if args.aggregate is not None:
        print(json.dumps(summarize(read_archive(args.aggregate)),indent=2))
        return
    with TemporaryDirectory(prefix="bulk-overlap-") as temp, ThreadPoolExecutor(args.jobs) as pool:
        directory=Path(temp)
        if args.spins is None:
            capture_binary=ENERGY["build_capture"](directory)
            list(pool.map(lambda q:ENERGY["capture"](capture_binary,directory,*q,FRAMES),
                          ((L,c) for L in reversed(SIDES) for c in CHAINS)))
        binary=build(directory)
        list(pool.map(lambda q:sample_labels(binary,args.spins or directory,directory,*q),
                      ((L,c) for L in reversed(SIDES) for c in CHAINS)))
        list(pool.map(lambda L:pair_labels(binary,directory,L),SIDES))
        write(collect(directory))


if __name__ == "__main__":
    main()
