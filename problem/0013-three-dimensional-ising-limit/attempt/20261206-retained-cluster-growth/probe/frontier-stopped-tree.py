"""Read deterministic Ising forest bounds from the archived three-step reports."""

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
GRAPHS = ("all", "z", "z_split")
METHODS = ("direct", "one", "tree", "max")
INTEGER = ("edges", "tree_edges")
IDENTITY = ("L", "chain", "sample")
TOLERANCE = 1e-6


def parse_tree(row, cols):
    fields_per_graph = len(INTEGER) + len(METHODS)
    if len(cols) != len(GRAPHS) * fields_per_graph:
        raise ValueError("incomplete tree observer record")
    for i, graph in enumerate(GRAPHS):
        start = i * fields_per_graph
        ends = start + len(INTEGER)
        sizes = dict(zip(INTEGER, map(int, cols[start:ends]), strict=True))
        reads = dict(zip(METHODS, map(float, cols[ends:start + fields_per_graph]), strict=True))
        a, b, c, d = (reads[k] for k in METHODS)
        if (
            not all(math.isfinite(m) for m in reads.values())
            or not 0 <= a <= min(b, c) + TOLERANCE
            or not max(b, c) <= d + TOLERANCE
            or d > row["L"]**3 - row["m0"] + TOLERANCE
            or not 0 <= sizes["tree_edges"] <= sizes["edges"]
        ):
            where = tuple(row[k] for k in IDENTITY)
            raise ValueError(f"inconsistent tree price at {where} in {graph}")
        row.update({f"{graph}_{k}": v for k, v in (sizes | reads).items()})
    if any(abs(row[f"{g}_direct"] - row["all_direct"]) > TOLERANCE for g in GRAPHS):
        raise ValueError("deleting or splitting passive couplings changed the direct star")


def check_plane(rows):
    with gzip.open(HERE / "frontier-stopped-plane-rows.csv.gz", "rt") as stream:
        before = {tuple(int(r[k]) for k in IDENTITY): float(r["direct_near"]) for r in csv.DictReader(stream)}
    for row in rows:
        key = tuple(row[k] for k in IDENTITY)
        if abs(row["all_direct"] - before[key]) > TOLERANCE:
            raise ValueError(f"direct near star differs from the previous probe at {key}")


def summarize(rows):
    archived = RANK["read_chain_data"]()
    by_size = {}
    for L in SIZES:
        frames = {c: [r for r in rows if (r["L"], r["chain"]) == (L, c)] for c in CHAINS}
        fields = ("m0",) + tuple(f"{g}_{k}" for g in GRAPHS for k in INTEGER + METHODS)
        by_size[L] = {c: {k: mean(r[k] for r in frames[c]) for k in fields} for c in CHAINS}

    def read(groups, L, key):
        return mean(by_size[L][c][key] for c in groups[L])

    def fitted(groups, L, key, normalize):
        total = read(groups, L, "m0") + read(groups, L, key)
        if normalize:
            total += mean(archived[L][c]["native"] - archived[L][c]["prefix"] for c in groups[L])
        return total / (4**2.25 * mean(archived[L//4][c]["native"] for c in groups[L//4]))

    sizes = {}
    aligned = {}
    modes = (("raw", False), ("calibrated", True))
    for L in SIZES:
        def value(key):
            return RANK["jackknife"]((L,), lambda g: read(g, L, key))

        def delta(a, b):
            return RANK["jackknife"]((L,), lambda g: read(g, L, a) - read(g, L, b))

        cutoff = {}
        for graph in GRAPHS:
            levels = {}
            for method in METHODS:
                name = f"{graph}_{method}"
                levels[method] = {
                    "mean_near": value(name),
                    "mean_with_m0": RANK["jackknife"]((L,), lambda g: read(g, L, "m0") + read(g, L, name)),
                    "gain_over_direct": delta(name, f"{graph}_direct"),
                    "growth": {
                        m: RANK["jackknife"]((L, L//4), lambda g: fitted(g, L, name, flag))
                        for m, flag in modes
                    },
                }
            cutoff[graph] = {
                "mean_edges": value(f"{graph}_edges"),
                "mean_tree_edges": value(f"{graph}_tree_edges"),
                "levels": levels,
                "max_over_one": delta(f"{graph}_max", f"{graph}_one"),
                "max_over_tree": delta(f"{graph}_max", f"{graph}_tree"),
            }
        sizes[L] = {
            "graphs": cutoff,
            "max_all_minus_z": delta("all_max", "z_max"),
            "max_z_minus_z_split": delta("z_max", "z_split_max"),
        }
    if {64, 256} <= by_size.keys():
        for graph in GRAPHS:
            aligned[graph] = {}
            for method in METHODS:
                key = f"{graph}_{method}"
                aligned[graph][method] = {
                    m: RANK["jackknife"](
                        (16, 64, 256), lambda g: fitted(g, 64, key, flag) * fitted(g, 256, key, flag)
                    )
                    for m, flag in modes
                }
    return {"sizes": sizes, "aligned_16_64_256": aligned, "chain_means": by_size}


def collect(directory, jobs, binary=None):
    return STOPPED["collect"](directory, jobs, binary, ("--tree",), parse_tree)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--replay-directory", type=Path, help="reuse existing tree observer CSV")
    args = parser.parse_args()
    if args.replay_directory is not None:
        rows = collect(args.replay_directory, args.jobs)
    else:
        with TemporaryDirectory(prefix="frontier-stopped-tree-") as temp:
            directory = Path(temp)
            rows = collect(directory, args.jobs, STOPPED["build"](directory))
    STOPPED["verify_original"](rows)
    check_plane(rows)
    result = summarize(rows)
    with gzip.open(HERE / "frontier-stopped-tree-rows.csv.gz", "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "frontier-stopped-tree-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
