"""Export exact unreduced stars from the matched seam-fusion geometry."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import gzip
from io import TextIOWrapper
from itertools import islice
import json
import math
import multiprocessing
from pathlib import Path
import resource
import runpy
from time import perf_counter


HERE = Path(__file__).resolve().parent
FUSION = runpy.run_path(str(HERE / "seam-fusion.py"))
LEGACY = FUSION["LEGACY"]
BASE = FUSION["BASE"]
BETA, CAP, PORTS, SEEDS = (FUSION[key] for key in ("BETA", "CAP", "PORTS", "SEEDS"))
Edge = BASE["Edge"]
add_edge = BASE["add_edge"]
DATA = HERE / "seam-fusion-factors"
TOP2 = HERE / "seam-fusion-graphs"


def add_star(stars, contacts, copies, total_mass):
    key = tuple(sorted(contacts))
    if key:
        count, mass = stars.get(key, (0, 0))
        stars[key] = count + copies, mass + total_mass


def local_background(original, full, inner, cap):
    graph, stars = {}, {}
    for parent_id, (parent, reports) in enumerate(zip(original["parents"], full["gates"], strict=True)):
        offset = parent_id * PORTS
        profile = LEGACY["residual_profile"](parent["independent"][inner], reports[:cap])
        for (a, b), n in zip(BASE["PAIRS"], parent["direct"], strict=True):
            if n:
                graph[offset + a, offset + b] = Edge(2 * BETA * n)
        for i, n, count, mass in profile["pendant"]:
            add_star(stars, ((offset + i, n),), count, mass)
        for contacts, count, mass in profile["multi"]:
            add_star(stars, ((offset + i, n) for i, n in enumerate(contacts) if n), count, mass)
    for a, b, n in original["outer"]:
        add_edge(graph, a, b, Edge(2 * BETA * n))
    return graph, stars


def added_stars(setup, labels, draws):
    gates, gate_edges, attachments = setup[3:6]
    components = BASE["Components"](len(labels) - SEEDS)
    if draws is not None:
        for a, b, count in gate_edges:
            if draws[a, b] < math.tanh(BETA * count):
                components.join(a, b)
    masses = Counter()
    neighbors = defaultdict(Counter)
    for gate, mass, contacts in gates:
        group = components.root(gate)
        masses[group] += mass
        for seed, n in contacts:
            neighbors[group][seed] += n
    for seed, gate, n in attachments:
        neighbors[components.root(gate)][seed] += n
    return [(ports.items(), masses[group]) for group, ports in neighbors.items()]


def reduce(raw, direct, stars, max_ports=None):
    weights, couplings, factors = list(raw), direct.copy(), []
    for incidence, (copies, total_mass) in stars.items():
        if len(incidence) <= 2 or max_ports == 2:
            BASE["reduce_group"](total_mass, [(seed, Edge(2 * BETA * n)) for seed, n in incidence],
                                 raw, weights, couplings, copies)
        else:
            factors.append(([(seed, BETA * n) for seed, n in incidence], copies, total_mass))
    base = list(weights)
    for (a, b), edge in couplings.items():
        contribution = BASE["probability"](edge) * edge.bonus / 2
        weights[a] += contribution
        weights[b] += contribution
    sorted_couplings = sorted(couplings.items())
    edges = [(a, b, edge.strength / 2) for (a, b), edge in sorted_couplings]
    edge_bonus = [edge.bonus for _, edge in sorted_couplings]
    return weights, edges, factors, base, edge_bonus


def check_top2(trial, prior):
    weights, edges = trial[:2]
    equal = lambda a, b: math.isclose(a, b, rel_tol=2e-12, abs_tol=1e-12)
    if not all(equal(a, b) for a, b in zip(weights, prior["w"], strict=True)):
        raise ValueError("restored top-two effective seed weights differ from the previous graph")
    for seen, old in zip(edges, prior["edges"], strict=True):
        if seen[:2] != tuple(old[:2]) or not equal(seen[2], old[2]):
            raise ValueError("restored top-two coupling differs from the previous graph")


def record(setup, local, labels, prior, native, export, stats, draws=None):
    raw_mass, anchors = setup[0], setup[-1]
    if raw_mass != prior["raw_seed_mass"] or anchors != prior["old_anchors"]:
        raise ValueError("the uncapped replay changed raw seed masses or old anchors")
    direct, local_stars = local
    stars = local_stars.copy()
    for contacts, mass in added_stars(setup, labels, draws):
        add_star(stars, contacts, 1, mass)
    check_top2(reduce(raw_mass, direct, stars, 2), prior)
    weights, edges, factors, base, edge_bonus = reduce(raw_mass, direct, stars)
    row = {**prior, "w": weights, "edges": edges, "factors": factors, "base": base, "edge_bonus": edge_bonus,
           "native_root_largest": native}
    export.write(json.dumps(row, separators=(",", ":")) + "\n")
    for ports, copies, mass in factors:
        stats["arities"][len(ports)] += 1
        stats["copies"][len(ports)] += copies
        stats["mass"][len(ports)] += mass


def write_frame(original, old, complete, prior, export, stats):
    ident = tuple(original[field] for field in ("side", "chain", "sample"))
    if any(tuple(record[field] for field in ("side", "chain", "sample")) != ident for record in (old, complete)):
        raise ValueError(f"the three input records do not align at {ident}")
    native = original["native"]["root_largest"]
    for inner, (full, reserve) in enumerate(zip(complete["shadows"], old["shadows"], strict=True)):
        labels, cap_flags = FUSION["unpack"](original, full, reserve)
        limit = FUSION["prepare"](original, full, inner, cap_flags, CAP, False)
        all_gates = FUSION["prepare"](original, full, inner, cap_flags, None, False)
        local_limit = local_background(original, full, inner, CAP)
        local_full = local_background(original, full, inner, None)
        cases = [("no-fusion32", None, limit, local_limit, None)]
        for outer in range(2):
            draws = {(a, b): FUSION["uniform"](labels[a + SEEDS], labels[b + SEEDS], ident, inner, outer)
                     for a, b, _ in all_gates[4]}
            cases.extend((("fused32", outer, limit, local_limit, draws),
                          ("fused-all", outer, all_gates, local_full, draws)))
        for name, outer, setup, local, draws in cases:
            baseline = json.loads(next(prior))
            fields = ("side", "chain", "sample", "inner", "outer", "variant")
            if tuple(baseline[field] for field in fields) != (*ident, inner, outer, name):
                raise ValueError("the uncapped factor and previous paired graph IDs do not align")
            record(setup, local, labels, baseline, native, export, stats[name], draws)


def run_chain(complete_dir, side, chain, kept, destination):
    start = perf_counter()
    name = f"free-{side}-{chain}.jsonl.gz"
    output = destination / name
    temporary = output.with_suffix(".partial")
    stats = {mode: {key: Counter() for key in ("arities", "copies", "mass")} for mode in FUSION["MODES"]}
    count = 0
    with (gzip.open(BASE["DATA"] / name, "rt") as original,
          gzip.open(LEGACY["DATA"] / name, "rt") as old,
          gzip.open(complete_dir / name, "rt") as complete,
          gzip.open(TOP2 / name, "rt") as prior,
          temporary.open("wb") as target,
          gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as compressed,
          TextIOWrapper(compressed, encoding="ascii") as export):
        for count, lines in enumerate(zip(*(islice(s, kept) for s in (original, old, complete)), strict=True), 1):
            write_frame(*map(json.loads, lines), prior, export, stats)
        if count != kept:
            raise ValueError(f"the archived frame prefix is incomplete at L={side}, chain={chain}")
    temporary.replace(output)
    seconds = perf_counter() - start
    memory = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(f"L={side} chain={chain}: {10 * kept} top2 regressions passed, {seconds:.1f} s, {memory/1048576:.1f} MiB",
          flush=True)
    return {"side": side, "chain": chain, "rows": 10 * kept, "seconds": seconds,
            "python_peak_bytes": memory, "gzip_bytes": output.stat().st_size, "stars": stats}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--complete", type=Path)
    parser.add_argument("--sides", nargs="+", type=int, choices=(64, 128), default=[64, 128])
    parser.add_argument("--kept", type=int, choices=range(1, 33), default=32)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--output", type=Path, default=DATA)
    args = parser.parse_args()
    if args.complete is None:
        manifest = json.loads((HERE / "port-complete-record-manifest.json").read_text())
        args.complete = HERE / manifest["directory"]
    args.output.mkdir(parents=True, exist_ok=True)
    results = []
    start = perf_counter()
    with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
        pending = [pool.submit(run_chain, args.complete, side, chain, args.kept, args.output)
                   for side in args.sides for chain in range(4)]
        for future in as_completed(pending):
            results.append(future.result())
    report = {"elapsed_seconds": perf_counter() - start, "chains": sorted(results, key=lambda r: (r["side"], r["chain"]))}
    (args.output / "summary.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
