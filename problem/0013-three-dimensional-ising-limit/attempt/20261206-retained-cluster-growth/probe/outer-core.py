"""Measure the pre-opening outer Ising primal on paired archived shadows."""

import argparse
from collections import Counter, deque
from concurrent.futures import ProcessPoolExecutor
import gzip
from heapq import heapify, heappop, heappush
from itertools import combinations, islice
import json
from pathlib import Path
from time import monotonic


HERE = Path(__file__).resolve().parent
PAIRS = [(i, j) for i in range(8) for j in range(i + 1, 8) if i ^ j in (1, 2, 4)]
SEEDS = 64


def make_graph(shadow, inner, rep):
    gates = shadow["gates"]
    count = SEEDS + sum(map(len, gates))
    graph = [set() for _ in range(count)]
    parents = [i // 8 for i in range(SEEDS)]
    provenance = Counter()

    def add(a, b):
        graph[a].add(b)
        graph[b].add(a)

    next_gate = SEEDS
    for parent, (groups, geometry) in enumerate(zip(gates, inner["parents"], strict=True)):
        start = 8 * parent
        parents.extend([parent] * len(groups))
        background = geometry["independent"][rep]
        interior = {tuple(counts): frequency for counts, frequency, _ in background["multi"]}
        for terminal, n, frequency, _ in background["pendant"]:
            interior[tuple(n if i == terminal else 0 for i in range(8))] = frequency
        for (i, j), count in zip(PAIRS, geometry["direct"], strict=True):
            if count:
                add(start + i, start + j)
                provenance["inner_direct_seed_pairs"] += 1
        for _, contact in groups:
            if any(contact):
                key = tuple(contact)
                interior[key] -= 1
                if interior[key] < 0:
                    raise ValueError("outgoing gates exceed their archived inner profile")
                for i, n in enumerate(contact):
                    if n:
                        add(start + i, next_gate)
                        provenance["inner_gate_seed_pairs"] += 1
            next_gate += 1
        clique = set()
        for contact, frequency in interior.items():
            if frequency:
                incident = tuple(start + i for i, n in enumerate(contact) if n)
                clique.update(combinations(incident, 2))
        for a, b in clique:
            add(a, b)
        provenance["inner_interior_seed_pairs"] += len(clique)

    for a, b, count in shadow["outer"]:
        if count <= 0:
            raise ValueError("nonpositive outer contact multiplicity")
        add(a, b)
        category = "outer_seed_seed" if b < SEEDS else "outer_gate_seed" if a < SEEDS else "outer_gate_gate"
        provenance[category] += 1
    return graph, parents, dict(provenance)


def components(graph):
    seen = bytearray(len(graph))
    for start in range(len(graph)):
        if seen[start]:
            continue
        members = [start]
        seen[start] = 1
        for v in members:
            for neighbor in graph[v]:
                if not seen[neighbor]:
                    members.append(neighbor)
                    seen[neighbor] = 1
        yield members


def eliminate(graph, vertex):
    adjacent = graph.pop(vertex)
    for other in adjacent:
        graph[other].remove(vertex)
    for a, b in combinations(adjacent, 2):
        graph[a].add(b)
        graph[b].add(a)
    return adjacent


def strip(graph, freeze_seeds):
    ready = deque(v for v, edges in graph.items() if len(edges) <= 2 and (not freeze_seeds or v >= SEEDS))
    width = 0
    while ready:
        v = ready.popleft()
        edges = graph.get(v)
        if edges is None or len(edges) > 2:
            continue
        width = max(width, len(edges))
        for u in eliminate(graph, v):
            if len(graph[u]) <= 2 and (not freeze_seeds or u >= SEEDS):
                ready.append(u)
    return width


def greedy_width(graph, cutoff, freeze_seeds=False):
    """Return an elimination-order width bound, with a trivial fallback on a large front."""
    queue = [(len(edges), v) for v, edges in graph.items() if not freeze_seeds or v >= SEEDS]
    heapify(queue)
    peak = 0
    work = 0
    stopped_at = None
    while queue:
        degree, v = heappop(queue)
        edges = graph.get(v)
        if edges is None or len(edges) != degree:
            continue
        if degree > cutoff:
            stopped_at = degree
            break
        peak = max(peak, degree)
        work += 1 << degree
        for u in eliminate(graph, v):
            if not freeze_seeds or u >= SEEDS:
                heappush(queue, (len(graph[u]), u))
    return {
        "width_upper": max(peak, len(graph) - 1) if stopped_at is not None else peak,
        "stopped_at_degree": stopped_at,
        "remaining": len(graph),
        "neighbor_assignments": work,
    }


def core_size(graph):
    return len(graph), sum(map(len, graph.values())) // 2


def conditioned_gate_summary(graph, cutoff):
    gate_graph = [set() for _ in range(SEEDS)] + [
        {neighbor for neighbor in edges if neighbor >= SEEDS} for edges in graph[SEEDS:]
    ]
    maxima = Counter()
    for members in components(gate_graph):
        if members[0] < SEEDS:
            continue
        adjacent_seeds = {u for v in members for u in graph[v] if u < SEEDS}
        if not adjacent_seeds:
            maxima["unattached_components"] += 1
            continue
        part = {v: gate_graph[v] for v in members}
        first_width = strip(part, freeze_seeds=False)
        maxima["max_gate_vertices"] = max(maxima["max_gate_vertices"], len(members))
        maxima["max_distinct_neighbor_seeds"] = max(maxima["max_distinct_neighbor_seeds"], len(adjacent_seeds))
        maxima["max_core"] = max(maxima["max_core"], len(part))
        order = greedy_width(part, cutoff)
        maxima["width_upper"] = max(maxima["width_upper"], first_width, order["width_upper"])
        maxima["stopped_components"] += order["stopped_at_degree"] is not None
    return dict(maxima)


def analyze(shadow, inner, rep, cutoff, conditioned=False):
    graph, parents, provenance = make_graph(shadow, inner, rep)
    raw_edges = sum(map(len, graph)) // 2
    totals = Counter()
    terminal_parts, large_free = [], []
    for members in components(graph):
        totals["components"] += 1
        seeds = sorted(v for v in members if v < SEEDS)
        if not seeds and len(members) < 4:
            totals["seed_free_components"] += 1
            totals["width_upper"] = max(totals["width_upper"], min(len(members) - 1, 2))
            continue
        part = {v: set(graph[v]) for v in members}
        original_edges = sum(map(len, part.values())) // 2
        first_strip_width = strip(part, freeze_seeds=bool(seeds))
        frozen_vertices, frozen_edges = core_size(part)
        if seeds:
            totals["terminal_components"] += 1
            frozen_order = greedy_width({v: edges.copy() for v, edges in part.items()}, cutoff, freeze_seeds=True)
            seed_elim_width = max(first_strip_width, frozen_order["width_upper"])
            totals["max_frozen_core"] = max(totals["max_frozen_core"], frozen_vertices)
            totals["max_frozen_gate_width_upper"] = max(totals["max_frozen_gate_width_upper"], seed_elim_width)
            totals["frozen_stops"] += frozen_order["stopped_at_degree"] is not None
            strip_width = strip(part, freeze_seeds=False)
        else:
            totals["seed_free_components"] += 1
            strip_width = 0
        core_vertices, core_edges = core_size(part)
        degree_lower = min(map(len, part.values()), default=0)
        origin_counts = Counter(parents[v] for v in part)
        order = greedy_width(part, cutoff)
        width_bound = max(first_strip_width, strip_width, order["width_upper"])
        totals["core_vertices"] += core_vertices
        totals["core_edges"] += core_edges
        totals["core_components"] += core_vertices > 0
        totals["max_core"] = max(totals["max_core"], core_vertices)
        totals["width_upper"] = max(totals["width_upper"], width_bound)
        totals["degree_lower"] = max(totals["degree_lower"], degree_lower)
        totals["stopped_components"] += order["stopped_at_degree"] is not None
        item = {
            "seeds": seeds,
            "raw_vertices": len(members),
            "raw_edges": original_edges,
            "core_vertices": core_vertices,
            "core_edges": core_edges,
            "core_by_parent": [origin_counts[parent] for parent in range(8)],
            "width_upper": width_bound,
            "degree_lower": degree_lower,
            "stopped_at_degree": order["stopped_at_degree"],
            "greedy_remaining": order["remaining"],
            "neighbor_assignments": order["neighbor_assignments"],
        }
        if seeds:
            item.update({"frozen_vertices": frozen_vertices, "frozen_edges": frozen_edges,
                         "frozen_gate_width_upper": seed_elim_width,
                         "frozen_stopped_at_degree": frozen_order["stopped_at_degree"],
                         "frozen_greedy_remaining": frozen_order["remaining"],
                         "frozen_neighbor_assignments": frozen_order["neighbor_assignments"]})
            terminal_parts.append(item)
            totals["max_terminal_core"] = max(totals["max_terminal_core"], core_vertices)
            totals["max_terminal_width_upper"] = max(totals["max_terminal_width_upper"], width_bound)
            totals["terminal_neighbor_assignments"] += order["neighbor_assignments"]
        elif core_vertices:
            large_free.append(item)
            totals["max_seed_free_core"] = max(totals["max_seed_free_core"], core_vertices)
    terminal_parts.sort(key=lambda item: (-len(item["seeds"]), -item["core_vertices"]))
    large_free.sort(key=lambda item: (-item["core_vertices"], -item["width_upper"]))
    result = {"vertices": len(graph), "edges": raw_edges, "provenance": provenance,
              "max_distinct_seeds": len(terminal_parts[0]["seeds"]), **totals,
              "terminal_components_detail": terminal_parts, "largest_seed_free_cores": large_free[:4]}
    if conditioned:
        result["conditioned_gate"] = conditioned_gate_summary(graph, cutoff)
    return result


def files():
    result = {}
    for name in ("port-complete-record-manifest.json", "port-complete-record-holdout-manifest.json"):
        manifest = json.loads((HERE / name).read_text())
        directory = HERE / manifest["directory"]
        for chain in manifest["chains"]:
            result[chain["side"], chain["chain"]] = directory / chain["file"]
    return result


def collect(task):
    side, chain, path, limit, cutoff, conditioned = task
    start = monotonic()
    inner_path = HERE / "data" / "two-port" / path.name
    result = []
    with gzip.open(path, "rt") as outer, gzip.open(inner_path, "rt") as inner:
        for sample, (outer_line, inner_line) in enumerate(zip(islice(outer, limit), islice(inner, limit), strict=True)):
            complete, local = map(json.loads, (outer_line, inner_line))
            if any((row["side"], row["chain"], row["sample"]) != (side, chain, sample) for row in (complete, local)):
                raise ValueError(f"sample mismatch at {side=} {chain=} {sample=}")
            for rep, shadow in enumerate(complete["shadows"]):
                result.append({"side": side, "chain": chain, "sample": sample, "shadow": rep,
                               **analyze(shadow, local, rep, cutoff, conditioned)})
    if len(result) != 2 * limit:
        raise ValueError(f"incomplete paired shadows at {side=} {chain=}")
    print(f"L={side} chain={chain}: {len(result)} complete primals, {monotonic() - start:.1f} s", flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", nargs="+", type=int, default=(64, 128, 256))
    parser.add_argument("--chain", nargs="+", type=int, default=range(4))
    parser.add_argument("--kept", type=int, choices=range(1, 33), default=32)
    parser.add_argument("--width-cutoff", type=int, default=96)
    parser.add_argument("--condition-seeds", action="store_true",
                        help="also measure gate topology after substituting numeric seed spins")
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    paths = files()
    tasks = [(side, chain, paths[side, chain], args.kept, args.width_cutoff, args.condition_seeds)
             for side in args.size for chain in args.chain]
    rows = []
    with ProcessPoolExecutor(args.jobs) as executor:
        for group in executor.map(collect, tasks):
            rows.extend(group)
    for side in args.size:
        group = [row for row in rows if row["side"] == side]
        for key in ("max_distinct_seeds", "max_core", "max_terminal_core", "width_upper",
                    "max_terminal_width_upper", "max_frozen_core", "max_frozen_gate_width_upper",
                    "stopped_components", "frozen_stops"):
            print(f"L={side} {key}: {min(row.get(key, 0) for row in group)}–{max(row.get(key, 0) for row in group)}")
        if args.condition_seeds:
            for key in ("max_gate_vertices", "max_distinct_neighbor_seeds", "max_core", "width_upper"):
                values = [row["conditioned_gate"].get(key, 0) for row in group]
                print(f"L={side} conditioned {key}: {min(values)}–{max(values)}")
    if args.output:
        with args.output.open("wb") as destination:
            with gzip.GzipFile(filename="", fileobj=destination, mode="wb", mtime=0) as compressed:
                for row in rows:
                    compressed.write((json.dumps(row, separators=(",", ":")) + "\n").encode())


if __name__ == "__main__":
    main()
