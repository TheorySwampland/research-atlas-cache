"""Count full-graph bridges among original outer gate-to-gate bundles."""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import gzip
from itertools import islice
import json
from pathlib import Path
import runpy
from time import monotonic


HERE = Path(__file__).resolve().parent
CORE = runpy.run_path(str(HERE / "outer-core.py"))
SEEDS = CORE["SEEDS"]
KEYS = (
    "bundles", "bridges", "seed_free_bundles", "seed_free_bridges",
    "seed_bearing_bundles", "seed_bearing_bridges", "two_sided_seed_bridges",
)


def count_bridges(graph):
    """Run iterative Tarjan DFS and count seed vertices in bridge subtrees."""
    seen_at = [-1] * len(graph)
    low = [0] * len(graph)
    parent = [-1] * len(graph)
    seeds = [0] * len(graph)
    clock = 0
    totals = Counter({key: 0 for key in KEYS})

    for start, edges in enumerate(graph):
        if seen_at[start] >= 0 or not edges:
            continue
        seen_at[start] = low[start] = clock
        clock += 1
        seeds[start] = int(start < SEEDS)
        stack = [(start, iter(edges))]
        component_bundles = 0
        bridge_seed_sides = []
        while stack:
            vertex, adjacent = stack[-1]
            other = next(adjacent, -1)
            if other >= 0:
                if SEEDS <= vertex < other:
                    component_bundles += 1
                if other == parent[vertex]:
                    continue
                if seen_at[other] >= 0:
                    low[vertex] = min(low[vertex], seen_at[other])
                    continue
                parent[other] = vertex
                seen_at[other] = low[other] = clock
                clock += 1
                seeds[other] = int(other < SEEDS)
                stack.append((other, iter(graph[other])))
                continue

            stack.pop()
            previous = parent[vertex]
            if previous < 0:
                continue
            if previous >= SEEDS and vertex >= SEEDS and low[vertex] > seen_at[previous]:
                bridge_seed_sides.append(seeds[vertex])
            low[previous] = min(low[previous], low[vertex])
            seeds[previous] += seeds[vertex]

        component_seeds = seeds[start]
        component_bridges = len(bridge_seed_sides)
        totals["bundles"] += component_bundles
        totals["bridges"] += component_bridges
        if component_seeds:
            totals["seed_bearing_bundles"] += component_bundles
            totals["seed_bearing_bridges"] += component_bridges
            totals["two_sided_seed_bridges"] += sum(0 < n < component_seeds for n in bridge_seed_sides)
        else:
            totals["seed_free_bundles"] += component_bundles
            totals["seed_free_bridges"] += component_bridges
    return totals


def collect(job):
    side, chain, path, kept = job
    start = monotonic()
    inner_path = HERE / "data" / "two-port" / path.name
    totals = Counter()
    processed = 0
    with gzip.open(path, "rt") as complete, gzip.open(inner_path, "rt") as inner:
        for sample, (outer_line, inner_line) in enumerate(zip(islice(complete, kept), islice(inner, kept), strict=True)):
            outer, local = map(json.loads, (outer_line, inner_line))
            if any((row["side"], row["chain"], row["sample"]) != (side, chain, sample) for row in (outer, local)):
                raise ValueError(f"bridge analysis sample mismatch at {side=} {chain=} {sample=}")
            for rep, shadow in enumerate(outer["shadows"]):
                graph, _, provenance = CORE["make_graph"](shadow, local, rep)
                counts = count_bridges(graph)
                if counts["bundles"] != provenance.get("outer_gate_gate", 0):
                    raise ValueError("full graph and outer gate-to-gate bundle counts disagree")
                totals.update(counts)
                processed += 1
    if processed != 2 * kept:
        raise ValueError(f"incomplete bridge analysis at {side=} {chain=}")
    print(f"L={side} chain={chain}: {processed} graphs, {monotonic() - start:.1f} s", flush=True)
    return {"side": side, "chain": chain, "graphs": processed, **totals}


def aggregate(rows, side):
    selected = [row for row in rows if row["side"] == side]
    return {"side": side, "graphs": sum(row["graphs"] for row in selected),
            **{key: sum(row[key] for row in selected) for key in KEYS}}


def rate(numerator, denominator):
    return None if denominator == 0 else numerator / denominator


def proportions(counts):
    return {
        "bridge_fraction": rate(counts["bridges"], counts["bundles"]),
        "seed_free_bridge_fraction": rate(counts["seed_free_bridges"], counts["seed_free_bundles"]),
        "seed_bearing_bridge_fraction": rate(counts["seed_bearing_bridges"], counts["seed_bearing_bundles"]),
        "two_sided_fraction_of_bridges": rate(counts["two_sided_seed_bridges"], counts["bridges"]),
        "two_sided_fraction_of_seed_bearing_bridges": rate(
            counts["two_sided_seed_bridges"], counts["seed_bearing_bridges"],
        ),
        "two_sided_fraction_of_bundles": rate(counts["two_sided_seed_bridges"], counts["bundles"]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", nargs="+", type=int, default=(64, 128, 256))
    parser.add_argument("--chain", nargs="+", type=int, default=range(4))
    parser.add_argument("--kept", type=int, choices=range(1, 33), default=32)
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--output", type=Path, default=HERE / "outer-core-bridges.json")
    args = parser.parse_args()
    paths = CORE["files"]()
    tasks = [(side, chain, paths[side, chain], args.kept) for side in args.size for chain in args.chain]
    with ProcessPoolExecutor(args.jobs) as executor:
        rows = list(executor.map(collect, tasks))
    summary = [{**counts, **proportions(counts)} for counts in (aggregate(rows, side) for side in args.size)]
    payload = {"by_size": summary, "by_chain": [{**row, **proportions(row)} for row in rows]}
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    for row in summary:
        print(json.dumps(row))


if __name__ == "__main__":
    main()
