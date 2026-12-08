"""Integrate sparse Poisson marks exactly on retained bulk FK overlap partitions."""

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
SIDES, CHAINS, FRAMES, PAIRS, SCOPES, IDENTITY = (
    BULK[k] for k in ("SIDES", "CHAINS", "FRAMES", "PAIRS", "SCOPES", "IDENTITY")
)
widths = BULK["widths"]
jackknife = BULK["RANK"]["jackknife"]
COUNTS = ("square", "within", "cross", "top1_square", "top4_square", "cube")
MARKS = ("ed_all", "p_all", "ed_far", "p_far")
INTEGERS = (*IDENTITY, *COUNTS)
FIELDS = (*IDENTITY, "scope", *COUNTS, "square_squared", *MARKS)
ARCHIVE = HERE / "overlap-mark-rows.csv.gz"


def decode(stream, parent=None):
    rows = []
    for raw in csv.DictReader(stream):
        if parent is not None:
            raw["L"] = parent
        row = {k: int(raw[k]) for k in INTEGERS} | {k: float(raw[k]) for k in MARKS} | {"scope": raw["scope"]}
        # Preserve the integer square of the square sum in the archive.
        row["square_squared"] = row["square"]**2
        if parent is None:
            valid = int(raw["square_squared"]) == row["square_squared"]
        else:
            valid = math.isclose(float(raw["square_squared"]), row["square_squared"], rel_tol=2e-16)
        if not valid:
            raise ValueError(f"raw square-sum square mismatch at {tuple(row[k] for k in IDENTITY)}")
        rows.append(row)
    return rows


def measure(binary, temporary, labels, L):
    files = [labels / f"labels-{L}-{c}.bin" for c in CHAINS]
    if any(path.stat().st_size != FRAMES * 2 * max(widths(L))**3 * 4 for path in files):
        raise ValueError(f"incomplete retained label file at L={L}")
    out = temporary / f"mark-{L}.csv"
    subprocess.run([binary, str(L), str(FRAMES), out, *files], check=True)
    with out.open() as stream:
        return decode(stream, L)


def build(directory):
    binary = directory / "overlap-mark"
    subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                    HERE / "overlap-mark.cpp", "-o", binary], check=True)
    return binary


def summarize(rows):
    prior = {tuple(r[k] for k in IDENTITY): r for r in BULK["read_archive"](BULK["ARCHIVE"])}
    records = defaultdict(dict)
    groups = defaultdict(list)
    for row in rows:
        ident = tuple(row[k] for k in IDENTITY)
        L, _, _, _, w = ident
        scope = row["scope"]
        if ident not in prior or scope not in SCOPES or scope in records[ident]:
            raise ValueError(f"unexpected or duplicate label record at {(ident, scope)}")
        if any(row[k] != prior[ident][f"{scope}_{k}"] for k in ("square", "within", "cross")):
            raise ValueError(f"overlap histogram differs from the retained FK archive at {(ident, scope)}")
        square, within, cross, top1, top4, cube = (row[k] for k in COUNTS)
        ed_all, p_all, ed_far, p_far = (row[k] for k in MARKS)
        if not (w**3 <= within <= square and square == within+cross and cross % 2 == 0
                and 1 <= top1 <= top4 <= square
                and square <= cube <= w**3*square
                and cube**2 >= top1**3
                and 0 <= p_far <= min(1., p_all+1e-12, ed_far+1e-12)
                and 0 <= p_all <= min(1., ed_all+1e-12)
                and 0 <= ed_far <= ed_all+1e-12
                and (cross == 0) == (p_all == ed_all == 0)):
            raise ValueError(f"invalid bulk mark record at {(ident, scope)}")
        records[ident][scope] = row
        groups[L, w, scope].append(row)
    if records.keys() != prior.keys():
        raise ValueError("retained FK pair or width missing")
    for ident, scopes in records.items():
        if len(scopes) != 2:
            raise ValueError(f"missing crop or full record at {ident}")
        cut, full = (scopes[k] for k in SCOPES)
        if any(cut[k] > full[k] for k in COUNTS) or any(cut[k] > full[k]+1e-12 for k in ("p_all", "p_far")):
            raise ValueError(f"completing the graph lost a mark event or mass dominance at {ident}")

    @cache
    def stats(L, w, kept):
        result = {}
        for scope in SCOPES:
            selected = [r for r in groups[L, w, scope] if r["left"] in kept and r["right"] in kept]
            n = len(selected)
            sums = {k: sum(r[k] for r in selected) for k in (*COUNTS, "square_squared")}
            square = sums["square"] / n
            part = {k: math.fsum(r[k] for r in selected)/n for k in MARKS}
            part |= {f"w_p_{k}": w*part[f"p_{k}"] for k in ("all", "far")}
            part |= {
                "square_sum": square, "square_sum_per_site": square/w**3,
                "square_sum_second_moment": sums["square_squared"]/n,
                "cube_sum": sums["cube"]/n,
                "cube_normalized": (sums["cube"]/n)/square**1.5,
                "relative_square_variance": (n*sums["square_squared"]-sums["square"]**2)/sums["square"]**2,
                "F": sums["cross"]/sums["square"],
                "top1_share": sums["top1_square"]/sums["square"],
                "top4_share": sums["top4_square"]/sums["square"],
                "top1_square": sums["top1_square"]/n, "top4_square": sums["top4_square"]/n,
            }
            result |= {f"{scope}_{k}": v for k, v in part.items()}
        for k in ("top1", "top4"):
            result[f"cropped_{k}_over_full"] = result[f"cropped_{k}_square"]/result["full_square_sum"]
        for k in ("w_p_all", "w_p_far", "ed_all", "ed_far", "F", "top1_share", "top4_share"):
            result[f"full_minus_cropped_{k}"] = result[f"full_{k}"] - result[f"cropped_{k}"]
        return result

    def field(kept, L, w, name):
        return stats(L, w, tuple(kept[L]))[name]

    def estimate(L, w):
        return {k: jackknife((L,), lambda g: field(g, L, w, k)) for k in stats(L, w, tuple(CHAINS))}

    def step(a, w, b, v):
        dimensions = (a,) if a == b else (a, b)
        return {k: jackknife(dimensions, lambda g: field(g, b, v, k)-field(g, a, w, k))
                for k in stats(a, w, tuple(CHAINS))}

    fixed = {}
    for L in SIDES:
        ws = widths(L)
        comparisons = sorted(set(zip(ws[:-1], ws[1:])) | {(ws[0], ws[-1])})
        fixed[L] = {f"{w}_to_{v}": step(L, w, L, v) for w, v in comparisons}
    matched = [(L, L//4) for L in SIDES]
    return {
        "original_frames": len(SIDES)*len(CHAINS)*FRAMES,
        "records": len(rows),
        "sampling": "four original chains per size; all six unordered interchain pairs",
        "marks": "independent Poisson per site, rate w^-2; far averages three axis-specific events",
        "scales": {L: {w: estimate(L, w) for w in widths(L)} for L in SIDES},
        "fixed_parent_differences": fixed,
        "matched_parent_differences": {f"{w}_to_{v}": step(a, w, b, v)
            for (a, w), (b, v) in (*zip(matched[:-1], matched[1:]), (matched[0], matched[-1]))},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sources = parser.add_mutually_exclusive_group(required=True)
    sources.add_argument("--labels", type=Path, help="directory of retained cropped/full label binaries")
    sources.add_argument("--aggregate", type=Path, help="recompute summaries from the frame archive")
    args = parser.parse_args()
    if args.aggregate is not None:
        with gzip.open(args.aggregate, "rt") as stream:
            print(json.dumps(summarize(decode(stream)), indent=2))
        return
    with TemporaryDirectory(prefix="overlap-mark-") as temporary:
        directory = Path(temporary)
        binary = build(directory)
        with ThreadPoolExecutor(max_workers=len(SIDES)) as pool:
            rows = [row for part in pool.map(lambda L: measure(binary, directory, args.labels, L), SIDES)
                    for row in part]
    result = summarize(rows)
    with gzip.open(ARCHIVE, "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "overlap-mark-result.json").write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
