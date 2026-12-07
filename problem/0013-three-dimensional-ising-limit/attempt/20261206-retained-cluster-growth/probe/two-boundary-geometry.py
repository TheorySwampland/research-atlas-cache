"""Classify complete gate-only components by their distinct seed boundary."""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
import gzip
from itertools import islice
import json
from pathlib import Path
import runpy
from time import monotonic


HERE = Path(__file__).resolve().parent
CORE = runpy.run_path(str(HERE / "outer-core.py"))
SEEDS = CORE["SEEDS"]
CLASSES = ("0", "1", "2", "3", "4+")
SUMS = ("components", "gates", "mass", "bundles", "physical_contacts", "arm_bundles",
        "cycle_bundles", "cyclic_components", "cyclic_mass")
MAXIMA = ("max_gates", "max_mass", "max_ports")


def gate_graph(shadow):
    size = sum(map(len, shadow["gates"]))
    neighbors = [[] for _ in range(size)]
    mass = []
    arms = []
    for parent, groups in enumerate(shadow["gates"]):
        for weight, contacts in groups:
            mass.append(weight)
            arms.append([(8 * parent + i, n) for i, n in enumerate(contacts) if n])
    bundles = []
    for a, b, count in shadow["outer"]:
        if b < SEEDS:
            continue
        if a < SEEDS:
            arms[b - SEEDS].append((a, count))
        else:
            u, v = a - SEEDS, b - SEEDS
            neighbors[u].append(v)
            neighbors[v].append(u)
            bundles.append((u, v, count))
    return mass, arms, neighbors, bundles


def partition(neighbors, arms):
    owner = [-1] * len(neighbors)
    regions = []
    for start in range(len(neighbors)):
        if owner[start] >= 0:
            continue
        region = len(regions)
        nodes = [start]
        owner[start] = region
        boundary = set()
        edge_twice = 0
        for v in nodes:
            edge_twice += len(neighbors[v])
            boundary.update(seed for seed, _ in arms[v])
            for u in neighbors[v]:
                if owner[u] == -1:
                    owner[u] = region
                    nodes.append(u)
        regions.append((nodes, tuple(sorted(boundary)), edge_twice // 2))
    return regions, owner


def count_cycle_bundles(neighbors, nodes, bundles, seen, low, parent):
    if bundles == len(nodes) - 1:
        return 0
    start = nodes[0]
    stack = [(start, iter(neighbors[start]))]
    seen[start] = low[start] = 0
    time = 1
    bridges = 0
    while stack:
        v, adjacent = stack[-1]
        u = next(adjacent, -1)
        if u >= 0:
            if u == parent[v]:
                continue
            if seen[u] != -1:
                low[v] = min(low[v], seen[u])
                continue
            parent[u] = v
            seen[u] = low[u] = time
            time += 1
            stack.append((u, iter(neighbors[u])))
            continue
        stack.pop()
        p = parent[v]
        if p >= 0:
            bridges += low[v] > seen[p]
            low[p] = min(low[p], low[v])
    if time != len(nodes):
        raise ValueError("cycle DFS lost part of a gate-only component")
    return bundles - bridges


def classify(shadow):
    mass, arms, neighbors, edges = gate_graph(shadow)
    regions, owner = partition(neighbors, arms)
    totals = [{key: 0 for key in SUMS + MAXIMA} for _ in CLASSES]
    seen, low, parent = ([-1] * len(mass) for _ in range(3))
    largest = {"gate_mass": 0, "gates": 0, "seed_ids": [], "lowest_gate": None,
               "bundles": 0, "cycle_bundles": 0}
    for nodes, boundary, bundles in regions:
        slot = totals[min(len(boundary), 4)]
        weight = sum(mass[v] for v in nodes)
        cycles = count_cycle_bundles(neighbors, nodes, bundles, seen, low, parent)
        if boundary and weight > largest["gate_mass"]:
            largest = {"gate_mass": weight, "gates": len(nodes), "seed_ids": list(boundary),
                       "lowest_gate": SEEDS + nodes[0], "bundles": bundles, "cycle_bundles": cycles}
        slot["components"] += 1
        slot["gates"] += len(nodes)
        slot["mass"] += weight
        slot["bundles"] += bundles
        slot["arm_bundles"] += sum(len(arms[v]) for v in nodes)
        slot["cycle_bundles"] += cycles
        slot["cyclic_components"] += bool(cycles)
        slot["cyclic_mass"] += weight if cycles else 0
        slot["max_gates"] = max(slot["max_gates"], len(nodes))
        slot["max_mass"] = max(slot["max_mass"], weight)
        slot["max_ports"] = max(slot["max_ports"], len(boundary))
    for a, b, count in edges:
        if owner[a] != owner[b]:
            raise ValueError("gate-only partition split a real bundle")
        totals[min(len(regions[owner[a]][1]), 4)]["physical_contacts"] += count
    total_mass, attached_mass = (sum(slot["mass"] for slot in parts) for parts in (totals, totals[1:]))
    if sum(slot["bundles"] for slot in totals) != len(edges) or total_mass != sum(mass):
        raise ValueError("gate partition failed to conserve edges or mass")
    largest["seed_count"] = len(largest["seed_ids"])
    largest["total_gate_mass"] = total_mass
    largest["attached_gate_mass"] = attached_mass
    largest["fraction_of_gate_mass"] = largest["gate_mass"] / total_mass if total_mass else None
    largest["fraction_of_attached_gate_mass"] = largest["gate_mass"] / attached_mass if attached_mass else None
    return dict(zip(CLASSES, totals, strict=True)), largest


def pool_counts(rows):
    return {
        label: {**{key: sum(row[label][key] for row in rows) for key in SUMS},
                **{key: max(row[label][key] for row in rows) for key in MAXIMA}}
        for label in CLASSES
    }


def collect(job):
    side, chain, path, kept = job
    start = monotonic()
    rows, largest = [], []
    with gzip.open(path, "rt") as source:
        for sample, line in enumerate(islice(source, kept)):
            row = json.loads(line)
            if (row["side"], row["chain"], row["sample"]) != (side, chain, sample) or len(row["shadows"]) != 2:
                raise ValueError(f"bad archived geometry at {side=} {chain=} {sample=}")
            for rep, shadow in enumerate(row["shadows"]):
                counts, component = classify(shadow)
                rows.append(counts)
                largest.append({"side": side, "chain": chain, "sample": sample, "inner": rep, **component})
    if len(rows) != 2 * kept:
        raise ValueError(f"incomplete geometry at {side=} {chain=}")
    print(f"L={side} chain={chain}: classified {len(rows)} shadows in {monotonic() - start:.1f}s", flush=True)
    return {"side": side, "chain": chain, "shadows": len(rows), "counts": pool_counts(rows)}, largest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=(64, 128, 256), default=(64, 128, 256))
    parser.add_argument("--kept", type=int, choices=range(1, 33), default=32)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--output", type=Path, default=HERE / "two-boundary-geometry.json")
    args = parser.parse_args()
    paths = CORE["files"]()
    with ProcessPoolExecutor(args.workers) as executor:
        pending = [executor.submit(collect, (side, chain, paths[side, chain], args.kept))
                   for side in args.sides for chain in range(4)]
        results = sorted((job.result() for job in as_completed(pending)),
                         key=lambda pair: (pair[0]["side"], pair[0]["chain"]))
    rows = [row for row, _ in results]
    largest = [component for _, components in results for component in components]
    summary = {side: pool_counts([row["counts"] for row in rows if row["side"] == side]) for side in args.sides}
    payload = {"per_size": summary, "per_chain": rows, "largest_attached_per_graph": largest}
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    for side, counts in summary.items():
        print(f"L={side} {json.dumps(counts)}")


if __name__ == "__main__":
    main()
