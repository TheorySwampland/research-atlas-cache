"""Resolve native overlap bridges by cluster mass, rank, and endpoint geometry."""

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
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BULK = runpy.run_path(str(HERE / "bulk-overlap.py"))
SIDES, CHAINS, FRAMES, PAIRS, SCOPES, RANK = (BULK[k] for k in ("SIDES", "CHAINS", "FRAMES", "PAIRS", "SCOPES", "RANK"))
ARCHIVE = HERE / "overlap-bridge-rows.csv.gz"
IDENTITY = ("L", "sample", "left", "right", "w", "scope")
CUTS = ("w", "w5_4", "w3_2", "w7_4")
COUNTS = ("square", "cross", "far3", "far_m3", "far_le_w3", "far_le_w3_2_3", *(f"cross_le_{k}" for k in CUTS))
FLOATS = ("gain", "bridge", "gain_top1", "gain_top4", "gain_both1", "gain_both4", "far_discount3",
          *(f"{m}_le_{k}" for k in CUTS for m in ("gain", "bridge")))
FIELDS = (*IDENTITY, *COUNTS, *FLOATS)
QUANTITIES = (*COUNTS, *FLOATS)


def decode(raw, size=None):
    def field(name):
        if name == "L" and size is not None:
            return size
        if name == "scope":
            return raw[name]
        return (float if name in FLOATS else int)(raw[name])

    return {k: field(k) for k in FIELDS}


def read_archive(path):
    with gzip.open(path, "rt") as stream:
        return [decode(row) for row in csv.DictReader(stream)]


def build(directory):
    binary = directory / "overlap-bridge"
    subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                    HERE / "overlap-bridge.cpp", "-o", binary], check=True)
    return binary


def replay(labels, directory, jobs):
    binary = build(directory)

    def analyze(L):
        files = [labels / f"labels-{L}-{c}.bin" for c in CHAINS]
        if any(p.stat().st_size != FRAMES * 2 * max(BULK["widths"](L))**3 * 4 for p in files):
            raise ValueError(f"incomplete ES labels at L={L}")
        output = directory / f"bridge-{L}.csv"
        subprocess.run([binary, str(L), str(FRAMES), output, *files], check=True)
        with output.open() as stream:
            return [decode(row, L) for row in csv.DictReader(stream)]

    with ThreadPoolExecutor(jobs) as pool:
        return [row for group in pool.map(analyze, SIDES) for row in group]


def key(row):
    return tuple(row[k] for k in IDENTITY)


def audit_previous(rows):
    previous = {tuple(r[k] for k in IDENTITY[:-1]): r for r in BULK["read_archive"](BULK["ARCHIVE"])}
    for row in rows:
        sample = previous[key(row)[:-1]]
        scope = row["scope"]
        for name in ("square", "cross"):
            if row[name] != sample[f"{scope}_{name}"]:
                raise ValueError(f"old joint integer histogram changed at {key(row)} in {name}")
        expected = sample[f"{scope}_fractional"] - sample[f"{scope}_fractional_within"]
        if not math.isclose(expected, row["gain"], rel_tol=1e-9, abs_tol=1e-9):
            raise ValueError(f"old fractional gain changed at {key(row)}")


def summarize(rows):
    expected = {(L, i, a, b, w, scope) for L in SIDES for i in range(FRAMES) for a, b in PAIRS
                for w in BULK["widths"](L) for scope in SCOPES}
    if len(rows) != len(expected) or {key(r) for r in rows} != expected:
        raise ValueError("missing or duplicate pair/window rows")
    groups = defaultdict(list)
    for r in rows:
        L, i, a, b, w, scope = key(r)
        if not (w**3 <= r["square"] <= w**6 and 0 <= r["cross"] <= r["square"] - w**3
                and .75*r["bridge"] <= r["gain"]*(1+1e-12) <= r["bridge"]*(1+2e-12)
                and 0 <= r["gain_top1"] <= r["gain_top4"]*(1+1e-12) <= r["gain"]*(1+2e-12)
                and 0 <= r["gain_both1"] <= min(r["gain_top1"], r["gain_both4"])*(1+1e-12)
                and r["gain_both4"] <= r["gain"]*(1+1e-12)
                and 0 <= r["far_le_w3"] <= r["far_le_w3_2_3"] <= r["far3"] <= 3*r["cross"]):
            raise ValueError(f"bridge or far-pair decomposition failed at {key(r)}")
        if r["far3"]:
            if not (r["far3"] <= r["far_m3"] <= w**3*r["far3"]
                    and r["far_discount3"]*(1+1e-12) >= r["far3"]*(r["far_m3"]/r["far3"])**(-.25)
                    and r["far_discount3"] <= min(r["far3"], 3*r["bridge"])*(1+1e-12)):
                raise ValueError(f"Jensen inequality or discounted mass failed at {key(r)}")
        elif r["far_m3"] or r["far_discount3"]:
            raise ValueError("empty far geometry has nonzero weighted mass")
        for name in ("cross", "gain", "bridge"):
            cuts = [r[f"{name}_le_{cut}"] for cut in CUTS]
            if not 0 <= cuts[0] <= cuts[1] <= cuts[2] <= cuts[3] <= r[name]*(1+1e-12):
                raise ValueError(f"nested mass strata failed at {key(r)}")
        groups[L,w,scope,a,b].append(r)
    totals = {
        key: {m: (sum if m in COUNTS else math.fsum)(r[m] for r in group) for m in QUANTITIES}
        for key,group in groups.items()
    }

    @cache
    def read(L,w,scope,chains):
        pairs = list(combinations(chains,2))
        marked = [totals[L,w,scope,a,b] for a,b in pairs]
        weight = {k: (sum if k in COUNTS else math.fsum)(r[k] for r in marked) for k in QUANTITIES}
        volume = len(pairs)*FRAMES*w**3
        if min(weight[k] for k in ("gain", "cross", "bridge", "far3")) <= 0:
            raise ValueError(f"empty pooled bridge weight at {(L,w,scope,chains)}")
        mass = weight["far_m3"] / weight["far3"]
        far = weight["far3"] / (3*volume)
        discounted = weight["far_discount3"] / (3*volume)
        jensen = far * mass**(-.25)
        result = {
            "C_density": weight["cross"]/volume,
            "L_density": weight["gain"]/volume,
            "bridge_density": weight["bridge"]/volume,
            "gain_over_bridge": weight["gain"]/weight["bridge"],
            "far_density": far,
            "far_discount_density": discounted,
            "far_weighted_mass": mass,
            "far_jensen_density": jensen,
            "far_discount_over_jensen": discounted/jensen,
            "far_discount_minus_jensen": discounted-jensen,
            "far_le_w_share": weight["far_le_w3"]/weight["far3"],
            "far_le_w3_2_share": weight["far_le_w3_2_3"]/weight["far3"],
        }
        for name in ("top1", "top4", "both1", "both4"):
            result[f"gain_{name}_share"] = weight[f"gain_{name}"]/weight["gain"]
        for cut in CUTS:
            for m in ("cross", "gain", "bridge"):
                result[f"{m}_le_{cut}_share"] = weight[f"{m}_le_{cut}"]/weight[m]
        return result

    def value(groups,L,w,scope,metric):
        return read(L,w,scope,tuple(groups[L]))[metric]

    def summarize_width(L,w,scope):
        metrics = read(L,w,scope,tuple(CHAINS))
        return {k:RANK["jackknife"]((L,),lambda g:value(g,L,w,scope,k)) for k in metrics}

    def contrast(a,w0,b,w1):
        widths = (a,) if a == b else (a,b)
        return {
            scope: {k:RANK["jackknife"](widths,lambda g:value(g,b,w1,scope,k)-value(g,a,w0,scope,k))
                    for k in read(a,w0,scope,tuple(CHAINS))}
            for scope in SCOPES
        }

    matched = [(64,16),(128,32),(256,64)]
    fixed = [(256,w) for w in BULK["widths"](256)]
    return {
        "sizes": {L:{scope:{w:summarize_width(L,w,scope) for w in BULK["widths"](L)} for scope in SCOPES} for L in SIDES},
        "matched_parent_contrasts": {
            f"{a}_{r}_to_{b}_{s}":contrast(a,r,b,s) for (a,r),(b,s) in combinations(matched,2)
        },
        "fixed_parent_contrasts": {
            f"{a}_{r}_to_{b}_{s}":contrast(a,r,b,s) for (a,r),(b,s) in combinations(fixed,2)
        },
        "crop_to_full": {
            L:{w:{k:RANK["jackknife"](
                (L,),lambda g:value(g,L,w,"full",k)-value(g,L,w,"cropped",k))
                for k in read(L,w,"full",tuple(CHAINS))}
               for w in BULK["widths"](L)} for L in SIDES
        },
    }


def write(rows):
    audit_previous(rows)
    result = summarize(rows)
    with gzip.open(ARCHIVE, "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "overlap-bridge-result.json").write_text(json.dumps(result, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs",type=int,default=3)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--labels",type=Path,help="read unchanged original-temperature ES labels")
    source.add_argument("--aggregate",type=Path,help="summarize the archived frame/pair/scope rows")
    args = parser.parse_args()
    if args.aggregate is not None:
        print(json.dumps(summarize(read_archive(args.aggregate)),indent=2))
        return
    with TemporaryDirectory(prefix="overlap-bridge-") as temp:
        rows = replay(args.labels,Path(temp),args.jobs)
    write(rows)


if __name__ == "__main__":
    main()
