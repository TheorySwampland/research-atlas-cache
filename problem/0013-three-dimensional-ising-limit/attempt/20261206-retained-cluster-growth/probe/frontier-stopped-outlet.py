"""Measure exact tree outlet budgets and strongest single paths from frozen reports."""

import argparse
import csv
import gzip
import json
import math
import runpy
from pathlib import Path
from statistics import mean
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
STOPPED = runpy.run_path(str(HERE / "frontier-stopped.py"))
SIZES, CHAINS, RANK = (STOPPED[k] for k in ("SIZES", "CHAINS", "RANK"))
BUDGETS = ("k1", "k2", "k4", "k8", "k16")
TREE = ("direct", *BUDGETS, "tree")
SCORES = (*TREE, "path", "joint")
DIFFERENCES = ("tree_over_path", "path_over_tree")
IDENTITY = ("L", "chain", "sample")
TOLERANCE = 1e-6


def parse_outlet(row, cols):
    data = dict(zip(SCORES + DIFFERENCES, map(float, cols), strict=True))
    if (
        not all(math.isfinite(value) and value >= 0 for value in data.values())
        or any(data[b] < data[a] - TOLERANCE for a, b in zip(TREE, TREE[1:]))
        or data["path"] < data["k1"] - TOLERANCE
        or data["joint"] > row["L"]**3 - row["m0"] + TOLERANCE
        or abs(data["joint"] - data["path"] - data["tree_over_path"]) > TOLERANCE
        or abs(data["joint"] - data["tree"] - data["path_over_tree"]) > TOLERANCE
    ):
        where = tuple(row[k] for k in IDENTITY)
        raise ValueError(f"inconsistent outlet budgets at {where}")
    row.update(data)


def check_previous_tree(rows):
    with gzip.open(HERE / "frontier-stopped-tree-rows.csv.gz", "rt") as stream:
        before = {
            tuple(int(row[k]) for k in IDENTITY): (float(row["all_direct"]), float(row["all_tree"]))
            for row in csv.DictReader(stream)
        }
    for row in rows:
        key = tuple(row[k] for k in IDENTITY)
        for name, old in zip(("direct", "tree"), before[key], strict=True):
            if abs(row[name] - old) > TOLERANCE:
                raise ValueError(f"the new {name} differs from the previous probe at {key}")


def paired_ratio(values, denominator):
    a, b = sum(values.values()), sum(denominator.values())
    if b <= TOLERANCE:
        return {"mean": None, "chain_se": None}
    drops = [(a - values[c]) / (b - denominator[c]) for c in CHAINS if b - denominator[c] > TOLERANCE]
    if len(drops) != len(CHAINS):
        return {"mean": a/b, "chain_se": None}
    variance = (len(CHAINS) - 1) / len(CHAINS) * sum((r - mean(drops))**2 for r in drops)
    return {"mean": a/b, "chain_se": math.sqrt(variance)}


def summarize(rows):
    archived = RANK["read_chain_data"]()
    chain = {}
    for L in SIZES:
        frames = {c: [r for r in rows if (r["L"], r["chain"]) == (L, c)] for c in CHAINS}
        fields = ("m0", *SCORES, *DIFFERENCES)
        chain[L] = {c: {k: mean(r[k] for r in frames[c]) for k in fields} for c in CHAINS}

    def field(groups, L, key):
        return mean(chain[L][c][key] for c in groups[L])

    def normalized(groups, L, method, calibrated):
        total = field(groups, L, "m0") + field(groups, L, method)
        if calibrated:
            total += mean(archived[L][c]["native"] - archived[L][c]["prefix"] for c in groups[L])
        return total / (4**2.25 * mean(archived[L//4][c]["native"] for c in groups[L//4]))

    modes = (("raw", False), ("calibrated", True))
    sizes = {}
    for L in SIZES:
        def values(key):
            return {c: chain[L][c][key] for c in CHAINS}

        def improvement(key, base):
            return {c: chain[L][c][key] - chain[L][c][base] for c in CHAINS}

        def estimate(data):
            return RANK["jackknife"]((L,), lambda g: mean(data[c] for c in g[L]))

        tree_gain = improvement("tree", "direct")
        sizes[L] = {
            "scores": {
                k: {
                    "near_mass": estimate(values(k)),
                    "gain_over_direct": estimate(improvement(k, "direct")),
                    "share_of_tree_gain": paired_ratio(improvement(k, "direct"), tree_gain),
                    "growth": {
                        mode: RANK["jackknife"]((L, L//4), lambda g: normalized(g, L, k, cal))
                        for mode, cal in modes
                    },
                }
                for k in SCORES
            },
            "positive_differences": {
                k: {"mass": estimate(values(k)), "share_of_tree_gain": paired_ratio(values(k), tree_gain)}
                for k in DIFFERENCES
            },
            "path_minus_tree_k1": estimate(improvement("path", "k1")),
        }

    aligned = {}
    if {64, 256} <= chain.keys():
        for k in SCORES:
            aligned[k] = {
                mode: RANK["jackknife"](
                    (16, 64, 256), lambda g: normalized(g, 64, k, cal) * normalized(g, 256, k, cal)
                )
                for mode, cal in modes
            }
    return {"sizes": sizes, "aligned_16_64_256": aligned, "chain_means": chain}


def collect(directory, jobs, binary=None):
    return STOPPED["collect"](directory, jobs, binary, ("--outlet",), parse_outlet)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--replay-directory", type=Path, help="reuse existing outlet observer CSV")
    args = parser.parse_args()
    if args.replay_directory is not None:
        rows = collect(args.replay_directory, args.jobs)
    else:
        with TemporaryDirectory(prefix="frontier-stopped-outlet-") as temp:
            directory = Path(temp)
            rows = collect(directory, args.jobs, STOPPED["build"](directory))
    STOPPED["verify_original"](rows)
    check_previous_tree(rows)
    result = summarize(rows)
    with gzip.open(HERE / "frontier-stopped-outlet-rows.csv.gz", "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "frontier-stopped-outlet-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
