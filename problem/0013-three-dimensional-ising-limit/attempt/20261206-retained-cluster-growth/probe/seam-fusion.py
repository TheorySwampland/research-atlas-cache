"""Fuse complete outer-seam reports before eliminating at most two seed ports."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import gzip
from hashlib import sha256
from io import TextIOWrapper
from itertools import islice
import json
import math
import multiprocessing
from pathlib import Path
import resource
import runpy
import statistics
import struct
import subprocess
import tempfile
from time import perf_counter


HERE = Path(__file__).resolve().parent
LEGACY = runpy.run_path(str(HERE / "port-reserve-transfer.py"))
BASE = LEGACY["BASE"]
REFERENCE = BASE["REFERENCE"]
BETA = BASE["BETA"]
Edge = BASE["Edge"]
add_edge = BASE["add_edge"]
PORTS, SEEDS, CAP = 8, 64, 32
MODES = ("no-fusion32", "fused32", "fused-all")
SCORES = ("path", "path_old_anchors", "local_exact", "local_exact_old_anchors",
          "block_exact", "block_exact_old_anchors", "min_fill_width")
INPUT = struct.Struct(f"<{SEEDS + SEEDS * (SEEDS - 1) // 2 + PORTS}d")
OUTPUT = struct.Struct(f"<{len(SCORES)}d")


def stable_gate(parent, rank):
    if rank < CAP:
        return SEEDS + CAP * parent + rank
    return SEEDS + CAP * PORTS + PORTS * (rank - CAP) + parent


def unpack(row, complete, reserve):
    labels = list(range(SEEDS))
    cap_flags = [True] * SEEDS
    for parent, (groups, old) in enumerate(zip(complete["gates"], reserve["gates"], strict=True)):
        if groups[:CAP] != old:
            raise ValueError("complete gate rankings disagree with the old top 32")
        labels.extend(stable_gate(parent, rank) for rank in range(len(groups)))
        cap_flags.extend(rank < CAP for rank in range(len(groups)))
    seed_edges = [edge for edge in complete["outer"] if edge[1] < SEEDS]
    if seed_edges != row["outer"]:
        raise ValueError("complete outgoing geometry changed original direct seed edges")
    old_edges = sorted([*sorted((labels[a], labels[b])), count] for a, b, count in complete["outer"]
                       if cap_flags[a] and cap_flags[b])
    if old_edges != reserve["outer"]:
        raise ValueError("complete outgoing geometry does not project to the old top-32 edges")
    return labels, cap_flags


def prepare(row, shadow, inner, cap_flags, cap, audit):
    raw_mass, carried_mass, graph, gates, old_anchors = [], [], {}, [], []
    index = SEEDS
    for parent_id, (parent, groups) in enumerate(zip(row["parents"], shadow["gates"], strict=True)):
        offset = PORTS * parent_id
        profile = parent["independent"][inner]
        selected = groups if cap is None else groups[:cap]
        base_mass, base_graph = BASE["reduce_parent"](parent, LEGACY["residual_profile"](profile, selected))
        full_mass, full_graph = BASE["reduce_parent"](parent, profile)
        anchor = max(range(PORTS), key=BASE["anchor_scores"](full_mass, full_graph).__getitem__)
        old_anchors.append(offset + anchor)
        if audit:
            restored_links = [(a, [(i, Edge(2 * BETA * n)) for i, n in enumerate(contacts) if n])
                              for a, contacts in selected]
            LEGACY["validate_restoration"](parent, base_mass, base_graph, restored_links, full_mass, full_graph)
        raw_mass.extend(parent["masses"])
        carried_mass.extend(base_mass)
        for (a, b), edge in base_graph.items():
            graph[offset + a, offset + b] = edge
        for rank, (mass, contacts) in enumerate(selected):
            gate_id = index + rank - SEEDS
            gates.append((gate_id, mass, tuple((offset + i, n) for i, n in enumerate(contacts) if n)))
        index += len(groups)
    gate_edges, attachments = [], []
    for a, b, count in shadow["outer"]:
        if b < SEEDS:
            add_edge(graph, a, b, Edge(2 * BETA * count))
        elif cap is None or (cap_flags[a] and cap_flags[b]):
            if a < SEEDS:
                attachments.append((a, b - SEEDS, count))
            else:
                gate_edges.append((a - SEEDS, b - SEEDS, count))
    return raw_mass, carried_mass, graph, gates, gate_edges, attachments, old_anchors


def uniform(label_a, label_b, ident, inner, replica):
    a, b = sorted((label_a, label_b))
    seed = f"two-port-transfer/1/{ident}/{inner}/{replica}"
    digest = sha256(f"port-reserve-transfer/1/{seed}/{a}/{b}".encode()).digest()
    return (int.from_bytes(digest[:8], "big") >> 11) * 2**(-53)


def contract(setup, partition, opened):
    raw_mass, base_mass, local_graph, gates, gate_edges, attachments, anchors = setup
    graph = local_graph.copy()
    carried_mass = list(base_mass)
    masses = Counter()
    ports = defaultdict(Counter)
    for gate, mass, contacts in gates:
        group = partition.root(gate)
        masses[group] += mass
        for seed, n in contacts:
            ports[group][seed] += n
    for seed, gate, n in attachments:
        ports[partition.root(gate)][seed] += n
    for group, bonds in ports.items():
        BASE["reduce_group"](masses[group], [(seed, Edge(2 * BETA * n)) for seed, n in bonds.items()],
                             raw_mass, carried_mass, graph)
    if any(value < 0 for value in carried_mass) or sum(carried_mass) > sum(raw_mass) + sum(masses.values()) + sum(base_mass):
        raise ValueError("invalid nonnegative carried seed masses")

    dressed = list(carried_mass)
    couplings = [[0.0] * SEEDS for _ in range(SEEDS)]
    for (a, b), edge in graph.items():
        couplings[a][b] = edge.strength / 2
        credit = BASE["probability"](edge) * edge.bonus / 2
        dressed[a] += credit
        dressed[b] += credit
    packed = [couplings[a][b] for a in range(SEEDS) for b in range(a + 1, SEEDS)]
    details = {
        "reported_gates": len(gates), "gate_bundles": len(gate_edges), "opened_bundles": opened,
        "components": len(masses), "components_with_seed": len(ports),
        "total_seed_magnetic_weight": sum(dressed),
    }
    return INPUT.pack(*dressed, *packed, *anchors), details, (dressed, graph, raw_mass, anchors)


def score(engine, setup, labels, export, identity, draws=None):
    partition = BASE["Components"](len(labels) - SEEDS)
    opened = 0
    if draws is not None:
        for a, b, count in setup[4]:
            if draws[a, b] < math.tanh(BETA * count):
                partition.join(a, b)
                opened += 1
    packed, details, (weights, graph, raw_mass, anchors) = contract(setup, partition, opened)
    row = {
        **identity, "w": weights, "raw_seed_mass": raw_mass, "old_anchors": anchors,
        "edges": [[a, b, edge.strength / 2] for (a, b), edge in sorted(graph.items())],
    }
    export.write(json.dumps(row, separators=(",", ":")) + "\n")
    engine.stdin.write(packed)
    engine.stdin.flush()
    payload = engine.stdout.read(OUTPUT.size)
    if len(payload) != OUTPUT.size:
        raise ValueError("missing seam-fusion response")
    result = dict(zip(SCORES, OUTPUT.unpack(payload), strict=True))
    if not (result["path"] <= result["local_exact"] * (1 + 1e-12)
            and result["local_exact"] <= result["block_exact"] * (1 + 1e-12)
            and result["block_exact"] <= details["total_seed_magnetic_weight"] * (1 + 1e-12)):
        raise ValueError("seam-fusion responses outside correlation bounds")
    return {**result, **details}


def frame(engine, original, capped, complete, export, free_denominator):
    ident = tuple(original[field] for field in ("side", "chain", "sample"))
    if any(ident != tuple(record[field] for field in ("side", "chain", "sample"))
           for record in (capped, complete)):
        raise ValueError(f"unaligned geometry records at {ident}")
    results = {mode: [] for mode in MODES}
    for inner, (full, old) in enumerate(zip(complete["shadows"], capped["shadows"], strict=True)):
        labels, cap_flags = unpack(original, full, old)
        limit = prepare(original, full, inner, cap_flags, CAP, ident[2] < 2)
        all_gates = prepare(original, full, inner, cap_flags, None, ident[2] < 2)
        if limit[-1] != all_gates[-1]:
            raise ValueError("old anchors changed across arms")
        identity = {**dict(zip(("side", "chain", "sample"), ident, strict=True)),
                    "inner": inner, "free_denominator": free_denominator}
        results["no-fusion32"].append(score(engine, limit, labels, export, {
            **identity, "variant": "no-fusion32", "outer": None,
        }))
        for replica in range(2):
            draws = {(a, b): uniform(labels[a + SEEDS], labels[b + SEEDS], ident, inner, replica)
                     for a, b, _ in all_gates[4]}
            for variant, setup in (("fused32", limit), ("fused-all", all_gates)):
                results[variant].append(score(engine, setup, labels, export, {
                    **identity, "variant": variant, "outer": replica,
                }, draws))
    return {mode: {key: statistics.mean(row[key] for row in values) for key in values[0]}
            for mode, values in results.items()}


def run_chain(binary, complete_dir, side, chain, kept, pairs, output_dir):
    start = perf_counter()
    name = f"free-{side}-{chain}.jsonl.gz"
    output = output_dir / name
    partial = output.with_suffix(".partial")
    free_denominator = (64 * statistics.mean(REFERENCE["free_child"](side // 4, i) for i in range(4))
                        if side == 128 else None)
    rows = []
    with (gzip.open(BASE["DATA"] / name, "rt") as original, gzip.open(LEGACY["DATA"] / name, "rt") as capped,
          gzip.open(complete_dir / name, "rt") as complete, partial.open("wb") as stream,
          gzip.GzipFile(filename="", fileobj=stream, mode="wb", mtime=0) as compressed,
          TextIOWrapper(compressed, encoding="ascii") as export,
          subprocess.Popen([binary, str(pairs)], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as engine):
        streams = (islice(source, kept) for source in (original, capped, complete))
        for sample, records in enumerate(zip(*streams, strict=True)):
            old, reserve, full = map(json.loads, records)
            if (old["side"], old["chain"], old["sample"]) != (side, chain, sample):
                raise ValueError(f"unexpected two-port replay row in {name}")
            rows.append(frame(engine, old, reserve, full, export, free_denominator))
        if len(rows) != kept:
            raise ValueError(f"incomplete complete-record prefix in {name}")
        engine.stdin.close()
        if engine.wait():
            raise ValueError(f"seam-fusion scoring subprocess exited with code {engine.returncode}")
    partial.replace(output)
    elapsed = perf_counter() - start
    memory = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(f"L={side} chain={chain}: {len(rows)} verified frames, {elapsed:.1f} s, Python peak RSS {memory / 1048576:.1f} MiB",
          flush=True)
    return rows, elapsed, memory


def summarize(side, chains, previous):
    estimate = REFERENCE["estimate"]
    norm = side**2.25
    ratio_base = [64 * REFERENCE["free_child"](side // 4, i) for i in range(4)] if side == 128 else None
    chain_means = {
        mode: [{key: statistics.mean(row[mode][key] for row in rows) for key in rows[0][mode]}
               for rows, _, _ in chains]
        for mode in MODES
    }
    result = {"chain_means": chain_means, "modes": {}, "paired": {}}
    for mode in MODES:
        result["modes"][mode] = {}
        for key in SCORES[:-1]:
            values = [chain[key] for chain in chain_means[mode]]
            stats = {"normalized": estimate([value / norm for value in values])}
            if ratio_base:
                stats["over_64_free_grandchildren"] = estimate(values, ratio_base, independent=True)
            result["modes"][mode][key] = stats
        for key in chain_means[mode][0]:
            if key not in SCORES[:-1]:
                result["modes"][mode][key] = estimate([chain[key] for chain in chain_means[mode]])
        widths = [row[mode]["min_fill_width"] for rows, _, _ in chains for row in rows]
        result["modes"][mode]["frame_width_range"] = [min(widths), max(widths)]
    for a, b in (("fused32", "no-fusion32"), ("fused-all", "fused32"), ("fused32", "previous32"),
                 ("fused-all", "previous32")):
        result["paired"][f"{a}_minus_{b}"] = {}
        for key in SCORES[:-1]:
            values_a = [chain[key] for chain in chain_means[a]]
            values_b = previous["chain_means"] if b == "previous32" else [chain[key] for chain in chain_means[b]]
            result["paired"][f"{a}_minus_{b}"][key] = estimate([(x - y) / norm for x, y in zip(values_a, values_b, strict=True)])
    result["old_top32"] = previous
    result["resources"] = [{"seconds": time, "python_peak_bytes": memory} for _, time, memory in chains]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=(64, 128), default=[64, 128])
    parser.add_argument("--complete", type=Path)
    parser.add_argument("--kept", type=int, choices=range(1, 33), default=32)
    parser.add_argument("--block-pairs", type=int, choices=range(29), default=28)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--output", type=Path, default=HERE / "seam-fusion-result.json")
    parser.add_argument("--graphs", type=Path, default=HERE / "seam-fusion-graphs")
    args = parser.parse_args()
    if args.complete is None:
        manifest = json.loads((HERE / "port-complete-record-manifest.json").read_text())
        args.complete = HERE / manifest["directory"]
    previous = json.loads((HERE / "port-reserve-transfer-result.json").read_text())["sizes"]
    args.graphs.mkdir(parents=True, exist_ok=True)
    start = perf_counter()
    payload = {"beta": BETA, "target": BASE["ROOT_TARGET"], "kept": args.kept,
               "max_exact_two_parent_blocks": args.block_pairs, "sizes": {}}
    with tempfile.TemporaryDirectory(prefix="seam-fusion-") as scratch:
        binary = Path(scratch) / "measure"
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        HERE / "seam-fusion.cpp", "-o", binary], check=True)
        chains = defaultdict(dict)
        with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
            pending = {pool.submit(run_chain, binary, args.complete, side, chain, args.kept, args.block_pairs,
                                   args.graphs): (side, chain)
                       for side in args.sides for chain in range(4)}
            for future in as_completed(pending):
                side, chain = pending[future]
                chains[side][chain] = future.result()
                if len(chains[side]) == 4:
                    as_ordered = [chains[side][i] for i in range(4)]
                    result = summarize(side, as_ordered, previous[str(side)]["32"])
                    if args.kept < 32:
                        result["paired"] = {key: stats for key, stats in result["paired"].items() if "previous32" not in key}
                    payload["sizes"][side] = result
                    payload["elapsed_seconds"] = perf_counter() - start
                    args.output.write_text(json.dumps(payload, indent=2) + "\n")
                    for mode in MODES:
                        print(f"L={side} {mode}: path={result['modes'][mode]['path']} block={result['modes'][mode]['block_exact']}",
                              flush=True)


if __name__ == "__main__":
    main()
