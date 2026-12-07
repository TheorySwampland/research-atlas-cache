"""Bound the response of the fixed best-path outlet with all passive routes restored."""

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
IDENTITY = ("L", "chain", "sample")
SITE_COUNTS = ("target_mass", "connected_mass", "path_open_mass")
MASS_FIELDS = ("direct", "path", "lower_gain", "upper_gain", "unweighted_bypass")
EXTRA = ("lower", "upper", "tree", "tree_k4")


def parse_bypass(row, cols):
    if len(cols) != len(SITE_COUNTS) + len(MASS_FIELDS):
        raise ValueError("incomplete bypass observer record")
    count = dict(zip(SITE_COUNTS, map(int, cols[:len(SITE_COUNTS)]), strict=True))
    mass = dict(zip(MASS_FIELDS, map(float, cols[len(SITE_COUNTS):]), strict=True))
    if (
        not 0 <= count["path_open_mass"] <= count["connected_mass"] <= count["target_mass"]
        or count["target_mass"] > row["L"]**3 - row["m0"]
        or not all(map(math.isfinite, mass.values()))
        or not 0 <= mass["lower_gain"] <= mass["unweighted_bypass"] + 1e-6
        or not 0 <= mass["direct"] <= mass["path"] + 1e-6
    ):
        where = tuple(row[k] for k in IDENTITY)
        raise ValueError(f"invalid bypass record at {where}")
    row.update(count | mass)
    row["lower"] = row["path"] + row["lower_gain"]
    row["upper"] = row["path"] + row["upper_gain"]


def match_fixed_scores(rows):
    with gzip.open(HERE / "frontier-stopped-outlet-rows.csv.gz", "rt") as stream:
        before = {tuple(int(row[k]) for k in IDENTITY): row for row in csv.DictReader(stream)}
    for row in rows:
        key = tuple(row[k] for k in IDENTITY)
        old = before[key]
        for k in ("direct", "path"):
            if not math.isclose(row[k], float(old[k]), rel_tol=1e-12, abs_tol=1e-7):
                raise ValueError(f"fixed {k} differs from the previous replay at {key}")
        row["tree"] = float(old["tree"])
        row["tree_k4"] = float(old["k4"])


def paired_ratio(numerator, denominator):
    a, b = sum(numerator.values()), sum(denominator.values())
    if b <= 1e-6:
        return {"mean": None, "chain_se": None}
    drops = [
        (a - numerator[c]) / (b - denominator[c]) for c in CHAINS
        if b - denominator[c] > 1e-6
    ]
    se = None
    if len(drops) == len(CHAINS):
        se = math.sqrt((len(CHAINS) - 1) / len(CHAINS) * sum((p - mean(drops))**2 for p in drops))
    return {"mean": a/b, "chain_se": se}


def summarize(rows):
    result = {}
    for L in SIZES:
        frames = {c: [r for r in rows if (r["L"], r["chain"]) == (L, c)] for c in CHAINS}
        fields = SITE_COUNTS + MASS_FIELDS + EXTRA
        by_chain = {c: {k: mean(r[k] for r in frames[c]) for k in fields} for c in CHAINS}

        def values(key):
            return {c: by_chain[c][key] for c in CHAINS}

        def diff(a, b):
            return {c: by_chain[c][a] - by_chain[c][b] for c in CHAINS}

        def estimate(stats):
            return RANK["jackknife"]((L,), lambda g: mean(stats[c] for c in g[L]))

        tree_gain = diff("tree", "direct")
        result[L] = {
            "mass": {k: estimate(values(k)) for k in MASS_FIELDS + EXTRA},
            "share_of_tree_gain": {
                k: paired_ratio(diff(k, "direct"), tree_gain)
                for k in ("path", "lower", "upper", "tree_k4")
            },
            "gain_share_of_tree": {
                k: paired_ratio(values(k), tree_gain)
                for k in ("lower_gain", "upper_gain", "unweighted_bypass")
            },
            "paired_difference": {
                f"{p}_minus_{q}": estimate(diff(p, q))
                for p, q in (("lower", "tree_k4"), ("upper", "tree_k4"), ("upper", "lower"))
            },
            "connection": {
                "connected_share_of_targets": paired_ratio(values("connected_mass"), values("target_mass")),
                "path_open_share_of_targets": paired_ratio(values("path_open_mass"), values("target_mass")),
                "bypass_share_of_targets": paired_ratio(diff("connected_mass", "path_open_mass"), values("target_mass")),
                "upper_below_lower_frames": sum(r["upper"] < r["lower"] for g in frames.values() for r in g),
            },
            "chain_means": by_chain,
        }
    return result


def collect(directory, jobs, binary=None):
    return STOPPED["collect"](directory, jobs, binary, ("--bypass",), parse_bypass)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--replay-directory", type=Path, help="reuse existing bypass observer CSV")
    args = parser.parse_args()
    if args.replay_directory is not None:
        rows = collect(args.replay_directory, args.jobs)
    else:
        with TemporaryDirectory(prefix="frontier-stopped-bypass-") as temp:
            directory = Path(temp)
            rows = collect(directory, args.jobs, STOPPED["build"](directory))
    STOPPED["verify_original"](rows)
    match_fixed_scores(rows)
    result = summarize(rows)
    with gzip.open(HERE / "frontier-stopped-bypass-rows.csv.gz", "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "frontier-stopped-bypass-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
