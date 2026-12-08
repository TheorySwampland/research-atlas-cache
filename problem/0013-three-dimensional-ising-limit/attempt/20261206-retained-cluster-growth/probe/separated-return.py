"""Measure a native component of the two-bond Edwards–Sokal covariance."""

import argparse
import csv
import gzip
import json
import math
import runpy
import subprocess
from array import array
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from itertools import islice
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PAIR = runpy.run_path(str(HERE / "native-face-pair.py"))
SIDES, CHAINS, FRAMES, BRIDGE, RANK = (PAIR[k] for k in ("SIDES", "CHAINS", "FRAMES", "BRIDGE", "RANK"))
ARCHIVE = HERE / "separated-return-rows.csv.gz"
RADII = {64: (2, 4, 6, 8), 128: (2, 4, 6, 8, 12, 16), 256: (2, 4, 6, 8, 12, 16)}
SCOPES = ("inner", "full")
CORE = ((64, 4), (128, 6), (256, 8))
IDENTITY = ("L", "sample", "chain", "scope", "r")
METRICS = ("all", "parallel", "crossed", "same_leaf", "leaf_2to4", "leaf_5to16", "leaf_over16")
FIELDS = (*IDENTITY, "distinct_sites", *METRICS)
AUDIT_FIELDS = ("native_root_open", "native_second", *(f"native_a{i}" for i in range(1, 257)))


def build(directory):
    BRIDGE["native_header"](directory)
    binary = directory / "separated-return"
    subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
                    HERE / "separated-return.cpp", "-o", binary], check=True)
    return binary


def capture(binary, destination, L, c):
    meta = BRIDGE["REPLAY"]["sample_metadata"](L, c)
    trace = destination / f"labels-{L}-{c}.bin"
    log = subprocess.check_output([binary, "capture", str(L), str(meta["seed"]), str(meta["burn"]), str(FRAMES), trace],
                                  text=True)
    (destination / f"audit-{L}-{c}.csv").write_text(log)


def verify_trace(directory, old_labels, L, c):
    trace = directory / f"labels-{L}-{c}.bin"
    log = (directory / f"audit-{L}-{c}.csv").read_text()
    prior = BRIDGE["REPLAY"]["OLD_DATA"] / f"free-{L}-{c}.csv"
    with prior.open() as stream:
        expected = [[int(r[k]) for k in AUDIT_FIELDS] for r in islice(csv.DictReader(stream), FRAMES)]
    seen = [[int(v) for v in line.split(",")] for line in log.splitlines()]
    frame_size = 6*L*L
    if seen != expected or len(seen) != FRAMES or trace.stat().st_size != FRAMES * 2*frame_size*4:
        raise ValueError(f"native replay mismatch at {(L,c)}")
    ell = L // 4
    old = None if old_labels is None else old_labels / f"inner-{L}-{c}.bin"
    if old is not None:
        with trace.open("rb") as full, old.open("rb") as archived:
            for sample in range(FRAMES):
                frozen, expected_labels = array("I"), array("I")
                frozen.fromfile(full, frame_size)
                full.seek(frame_size*4, 1)
                expected_labels.fromfile(archived, 24*ell*ell)
                interior = array("I")
                for axis in range(3):
                    for u in (1, 2):
                        for v in (1, 2):
                            for wing in (0, 1):
                                start = (2*axis + wing)*L*L
                                for i in range(u*ell, (u+1)*ell):
                                    row = start + i*L + v*ell
                                    interior.extend(frozen[row:row+ell])
                if interior != expected_labels:
                    raise ValueError(f"frozen leaf labels changed at {(L,c,sample)}")
    return trace


def read_rows(stream):
    return [{k: row[k] if k == "scope" else int(row[k]) for k in FIELDS} for row in csv.DictReader(stream)]


def analyze(binary, traces, old_labels, folder, jobs, reuse=False):
    cases = [(L, c) for L in reversed(SIDES) for c in CHAINS]

    def run(case):
        L, c = case
        if not reuse:
            capture(binary, traces, L, c)
        trace = verify_trace(traces, old_labels, L, c)
        output = folder / f"separated-{L}-{c}.csv"
        subprocess.run([binary, "analyze", str(L), str(FRAMES), trace, output, *map(str, RADII[L])], check=True)
        with output.open() as stream:
            return [
                ({"L": L, "chain": c}
                 | {k: row[k] if k == "scope" else int(row[k]) for k in FIELDS if k not in ("L", "chain")})
                for row in csv.DictReader(stream)
            ]

    with ThreadPoolExecutor(jobs) as pool:
        return [row for group in pool.map(run, cases) for row in group]


@cache
def geometry(L, scope, r):
    side, faces = (L//4, 12) if scope == "inner" else (L, 3)
    offsets = range(1-2*r, 2*r)
    pairs = sum((side-abs(i))*(side-abs(j)) for i in offsets for j in offsets if max(abs(i),abs(j)) >= r)
    return faces*side**2, faces*pairs


def summarize(rows):
    identities = {(L, i, c, scope, r) for L in SIDES for i in range(FRAMES) for c in CHAINS
                  for scope in SCOPES for r in RADII[L]}
    if len(rows) != len(identities) or {tuple(r[k] for k in IDENTITY) for r in rows} != identities:
        raise ValueError("incomplete frame-shell archive")
    frames, sums, distinct = {}, {}, {}
    for row in rows:
        L, i, c, scope, r = (row[k] for k in IDENTITY)
        area, pairs = geometry(L, scope, r)
        if not (0 <= row["all"] <= pairs and row["all"] == row["parallel"] + row["crossed"]
                and 0 <= row["same_leaf"] <= row["parallel"]
                and row["same_leaf"] == row["leaf_2to4"] + row["leaf_5to16"] + row["leaf_over16"]
                and all(row[k] >= 0 and row[k] % 2 == 0 for k in METRICS)
                and 0 <= row["distinct_sites"] <= area):
            raise ValueError(f"impossible Edwards–Sokal count at {(L,i,c,scope,r)}")
        if distinct.setdefault((L, i, c, scope), row["distinct_sites"]) != row["distinct_sites"]:
            raise ValueError("eligible site count depends on radius")
        frames[L, i, c, scope, r] = row
        chain_sum = sums.setdefault((L, scope, r, c), Counter())
        chain_sum.update({k: row[k] for k in (*METRICS, "distinct_sites")})
    for (L, i, c, scope, r), row in frames.items():
        if scope == "inner" and any(row[k] > frames[L, i, c, "full", r][k] for k in (*METRICS, "distinct_sites")):
            raise ValueError(f"inner shell exceeds the full center seam at {(L,i,c,r)}")

    @cache
    def total(L, scope, r, chosen, metric):
        return sum(sums[L, scope, r, c][metric] for c in chosen)

    def read(L, scope, r, chosen, key, norm):
        area, pairs = geometry(L, scope, r)
        n = total(L, scope, r, tuple(chosen), key)
        return n/(len(chosen)*FRAMES*area) if norm == "per_site" else r**3*n/(len(chosen)*FRAMES*pairs)

    choices = [tuple(CHAINS), *(tuple(c for c in CHAINS if c != drop) for drop in CHAINS)]

    def share(L, scope, r, chosen, key):
        return total(L, scope, r, tuple(chosen), key)/total(L, scope, r, tuple(chosen), "all")

    def describe(L, scope, r):
        area, pairs = geometry(L, scope, r)
        denominator_valid = all(total(L, scope, r, group, "all") > 0 for group in choices)
        return {
            "sites_per_frame": area, "available_pairs_per_site": pairs/area,
            "distinct_site_share": RANK["jackknife"]((L,), lambda g: read(L, scope, r, g[L], "distinct_sites", "per_site")),
            "events": {
                k: {
                    "total": total(L, scope, r, tuple(CHAINS), k),
                    "by_chain": {c: sums[L, scope, r, c][k] for c in CHAINS},
                    "positive_frames": sum(frames[L, i, c, scope, r][k] > 0 for c in CHAINS for i in range(FRAMES)),
                    **{norm: RANK["jackknife"]((L,), lambda g: read(L, scope, r, g[L], k, norm))
                       for norm in ("per_site", "scaled_probability")},
                } for k in METRICS
            },
            "shares": {k: RANK["jackknife"]((L,), lambda g: share(L, scope, r, g[L], k)) for k in METRICS[1:]}
            if denominator_valid else None,
        }

    def contrasts(selections):
        answer = {}
        for (a, r0), (b, r1) in selections:
            widths = (a,) if a == b else (a, b)
            answer[f"{a//4}_{r0}_to_{b//4}_{r1}"] = {
                scope: {norm: {
                    k: RANK["jackknife"](
                        widths, lambda g: read(b, scope, r1, g[b], k, norm)-read(a, scope, r0, g[a], k, norm))
                    for k in METRICS} for norm in ("per_site", "scaled_probability")
                } for scope in SCOPES
            }
        return answer

    fixed = [(256,r) for r in RADII[256]]
    return {
        "sizes": {L: {scope: {r: describe(L, scope, r) for r in RADII[L]} for scope in SCOPES} for L in SIDES},
        "square_root_contrasts": contrasts([(CORE[0], CORE[1]), (CORE[1], CORE[2]), (CORE[0], CORE[2])]),
        "fixed_parent_contrasts": contrasts([*zip(fixed[:-1], fixed[1:]), ((256,4),(256,8)), ((256,4),(256,16))]),
    }


def write(rows):
    result = summarize(rows)
    with gzip.open(ARCHIVE,"wt",newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "separated-return-result.json").write_text(json.dumps(result, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--frozen-check", type=Path, help="old frozen leaf-label directory")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--traces", type=Path, help="read prior traces including the final labels and audit logs")
    source.add_argument("--aggregate", type=Path, help="summarize a frame-shell table")
    args = parser.parse_args()
    if args.aggregate is not None:
        with gzip.open(args.aggregate, "rt") as stream:
            print(json.dumps(summarize(read_rows(stream)), indent=2))
        return
    with TemporaryDirectory(prefix="separated-return-") as temp:
        directory=Path(temp)
        rows = analyze(build(directory), args.traces or directory, args.frozen_check, directory, args.jobs,
                       reuse=args.traces is not None)
    write(rows)


if __name__ == "__main__":
    main()
