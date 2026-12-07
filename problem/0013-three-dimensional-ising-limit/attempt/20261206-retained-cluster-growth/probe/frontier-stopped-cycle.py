"""Read deterministic fundamental-cycle prices from archived three-step reports."""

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
COUNTS = ("edges", "covered_edges", "target_mass", "unchanged_mass")
MASS = ("direct", "original", "fixed_path", "reselected")
SCORES = (*MASS, "tree_k4", "bypass_lower")
PAIRS = (
    ("fixed_path", "original"),
    ("reselected", "original"),
    ("reselected", "fixed_path"),
    ("fixed_path", "tree_k4"),
    ("reselected", "tree_k4"),
    ("fixed_path", "bypass_lower"),
)
MODES = (("raw", False), ("calibrated", True))


def parse_cycle(row, cols):
    if len(cols) != len(COUNTS) + len(MASS):
        raise ValueError("incomplete fundamental-cycle observer record")
    counts = dict(zip(COUNTS, map(int, cols[:len(COUNTS)]), strict=True))
    mass = dict(zip(MASS, map(float, cols[len(COUNTS):]), strict=True))
    if (
        not 0 <= counts["covered_edges"] <= counts["edges"]
        or not 0 <= counts["unchanged_mass"] <= counts["target_mass"] <= row["L"]**3 - row["m0"]
        or any(not math.isfinite(v) or v < 0 for v in mass.values())
        or any(mass[b] < mass[a] - 1e-6 for a, b in zip(MASS, MASS[1:]))
    ):
        raise ValueError(f"inconsistent cycle prices at {tuple(row[k] for k in IDENTITY)}")
    row.update(counts | mass)


def records(file):
    with gzip.open(HERE / file, "rt") as stream:
        return {tuple(int(row[k]) for k in IDENTITY): row for row in csv.DictReader(stream)}


def compare_archives(rows):
    outlet = records("frontier-stopped-outlet-rows.csv.gz")
    bypass = records("frontier-stopped-bypass-rows.csv.gz")
    forest = records("frontier-stopped-tree-rows.csv.gz")
    for row in rows:
        key = tuple(row[k] for k in IDENTITY)
        if (
            row["edges"] != int(forest[key]["all_edges"])
            or row["target_mass"] != int(bypass[key]["target_mass"])
            or not math.isclose(row["original"], float(outlet[key]["path"]), rel_tol=1e-12, abs_tol=1e-7)
            or not math.isclose(row["direct"], float(outlet[key]["direct"]), rel_tol=1e-12, abs_tol=1e-7)
        ):
            raise ValueError(f"fundamental-cycle probe changed the original frozen graph at {key}")
        row["tree_k4"] = float(outlet[key]["k4"])
        row["bypass_lower"] = float(bypass[key]["lower"])


def ratio(values, denominator):
    a, b = sum(values.values()), sum(denominator.values())
    if b <= 0.:
        return {"mean": None, "chain_se": None}
    drops = [(a - values[c]) / (b - denominator[c]) for c in CHAINS if b > denominator[c]]
    err = None
    if len(drops) == len(CHAINS):
        err = math.sqrt((len(CHAINS) - 1) / len(CHAINS) * sum((r - mean(drops))**2 for r in drops))
    return {"mean": a/b, "chain_se": err}


def summarize(rows):
    archived = RANK["read_chain_data"]()
    by_size = {}
    for L in SIZES:
        frames = {c: [r for r in rows if (r["L"], r["chain"]) == (L, c)] for c in CHAINS}
        fields = ("m0", *COUNTS, *SCORES)
        by_size[L] = {c: {k: mean(r[k] for r in frames[c]) for k in fields} for c in CHAINS}

    def field(groups, L, key):
        return mean(by_size[L][c][key] for c in groups[L])

    def growth(groups, L, method, calibrated):
        total = field(groups, L, "m0") + field(groups, L, method)
        if calibrated:
            total += mean(archived[L][c]["native"] - archived[L][c]["prefix"] for c in groups[L])
        return total / (4**2.25 * mean(archived[L//4][c]["native"] for c in groups[L//4]))

    results = {}
    for L in SIZES:
        def values(key):
            return {c: by_size[L][c][key] for c in CHAINS}

        results[L] = {
            "scores": {
                k: {
                    "near_mass": RANK["jackknife"]((L,), lambda g: field(g, L, k)),
                    "growth": {
                        mode: RANK["jackknife"]((L, L//4), lambda g: growth(g, L, k, cal))
                        for mode, cal in MODES
                    },
                }
                for k in SCORES
            },
            "paired_difference": {
                f"{p}_minus_{q}": RANK["jackknife"]((L,), lambda g: field(g, L, p) - field(g, L, q))
                for p, q in PAIRS
            },
            "covered_edge_fraction": ratio(values("covered_edges"), values("edges")),
            "unchanged_outlet_fraction": ratio(values("unchanged_mass"), values("target_mass")),
        }

    aligned, paired = {}, {}
    if {64, 256} <= by_size.keys():
        def product(groups, key, calibrated):
            return growth(groups, 64, key, calibrated) * growth(groups, 256, key, calibrated)

        aligned = {
            k: {
                mode: RANK["jackknife"]((16, 64, 256), lambda g: product(g, k, cal))
                for mode, cal in MODES
            }
            for k in SCORES
        }
        paired = {
            f"{p}_minus_{q}": {
                mode: RANK["jackknife"](
                    (16, 64, 256), lambda g: product(g, p, cal) - product(g, q, cal)
                )
                for mode, cal in MODES
            }
            for p, q in PAIRS
        }
    return {
        "sizes": results,
        "aligned_16_64_256": aligned,
        "aligned_paired_difference": paired,
        "chain_means": by_size,
    }


def collect(directory, jobs, binary=None):
    return STOPPED["collect"](directory, jobs, binary, ("--cycle",), parse_cycle)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--replay-directory", type=Path, help="reuse existing cycle observer CSV")
    args = parser.parse_args()
    if args.replay_directory is not None:
        rows = collect(args.replay_directory, args.jobs)
    else:
        with TemporaryDirectory(prefix="frontier-stopped-cycle-") as temp:
            directory = Path(temp)
            rows = collect(directory, args.jobs, STOPPED["build"](directory))
    STOPPED["verify_original"](rows)
    compare_archives(rows)
    result = summarize(rows)
    with gzip.open(HERE / "frontier-stopped-cycle-rows.csv.gz", "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "frontier-stopped-cycle-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
