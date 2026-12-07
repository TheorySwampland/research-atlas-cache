"""Compare mass and encounter rankings against the complete outgoing geometry."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import gzip
import json
import math
import multiprocessing
import resource
from pathlib import Path
import runpy
from statistics import mean
import sys
from time import perf_counter


HERE = Path(__file__).resolve().parent
LEGACY = runpy.run_path(str(HERE / "port-reserve-transfer.py"))
BASE = LEGACY["BASE"]
DATA = HERE / "data" / "port-complete"
BETA = BASE["BETA"]
PARENTS = 8
SEEDS = 64
LEGACY_CAP = 32
MODES = ("zero", "mass32", "active32", "mass128", "all")
Edge = BASE["Edge"]
anchor_scores = BASE["anchor_scores"]
reduce_parent = BASE["reduce_parent"]
reduce_root = BASE["reduce_root"]
passive_pairs = LEGACY["passive_pairs"]


def stable_gate(parent, rank):
    if rank < LEGACY_CAP:
        return SEEDS + LEGACY_CAP * parent + rank
    return SEEDS + LEGACY_CAP * PARENTS + PARENTS * (rank - LEGACY_CAP) + parent


def unpack_geometry(record, old):
    by_parent, parent_of, labels = [], {i: i // PARENTS for i in range(SEEDS)}, list(range(SEEDS))
    if len(record["gates"]) != PARENTS:
        raise ValueError("complete record lacks parent gate lists")
    for j, groups in enumerate(record["gates"]):
        if groups[:LEGACY_CAP] != old["gates"][j]:
            raise ValueError("complete gate ranking disagrees with earlier mass reserve")
        gates = {}
        for rank, group in enumerate(groups):
            label = stable_gate(j, rank)
            gates[label] = group
            parent_of[label] = j
            labels.append(label)
        by_parent.append(gates)
    outer = []
    for a, b, n in record["outer"]:
        a, b = sorted((labels[a], labels[b]))
        if parent_of[a] == parent_of[b] or n <= 0:
            raise ValueError("complete outer seam contains a non-outer bundle")
        outer.append((a, b, n))
    outer.sort()
    if [list(edge) for edge in outer if edge[1] < SEEDS + LEGACY_CAP * PARENTS] != old["outer"]:
        raise ValueError("complete outgoing graph projects differently to the old reserve")
    return by_parent, parent_of, outer


def local_routes(parent, anchor, gates):
    mass = parent["masses"]
    direct = [[float(i == j) for j in range(PARENTS)] for i in range(PARENTS)]
    for (i, j), n in zip(BASE["PAIRS"], parent["direct"], strict=True):
        direct[i][j] = direct[j][i] = math.tanh(BETA * n)
    for k in range(PARENTS):
        for i in range(PARENTS):
            for j in range(PARENTS):
                direct[i][j] = max(direct[i][j], direct[i][k] * direct[k][j])
    reliabilities, payloads = {}, {}
    for gate, (size, contacts) in gates.items():
        if not any(contacts):
            reliabilities[gate], payloads[gate] = 0.0, size
            continue
        reach, local_mass, _ = max(
            (math.tanh(BETA * n) * direct[anchor][i], mass[i], -i)
            for i, n in enumerate(contacts) if n
        )
        reliabilities[gate], payloads[gate] = reach, size + local_mass
    return direct[anchor], reliabilities, payloads


def encounter_reserve(parents, anchor, gates_by_parent, parent_of, outer):
    reliability, payload = {}, {}
    for j, (parent, gates) in enumerate(zip(parents, gates_by_parent, strict=True)):
        offset = PARENTS * j
        seed_reach, gate_reach, gate_mass = local_routes(parent, anchor[j] - offset, gates)
        reliability.update((offset + i, r) for i, r in enumerate(seed_reach))
        payload.update((offset + i, m) for i, m in enumerate(parent["masses"]))
        reliability.update(gate_reach)
        payload.update(gate_mass)

    ranked = []
    for a, b, n in outer:
        if b < SEEDS:
            continue
        ra, rb = reliability[a], reliability[b]
        weight = math.tanh(BETA * n) * (ra + rb - ra * rb) * (payload[a] + payload[b])
        if weight > 0:
            ranked.append((-weight, a, b))
    ranked.sort()
    selected = [set() for _ in parents]
    for _, a, b in ranked:
        new = [s for s in (a, b) if s >= SEEDS and s not in selected[parent_of[s]]]
        if all(len(selected[parent_of[s]]) < LEGACY_CAP for s in new):
            for s in new:
                selected[parent_of[s]].add(s)
    for keep, gates in zip(selected, gates_by_parent, strict=True):
        for gate in gates:
            if len(keep) == LEGACY_CAP:
                break
            keep.add(gate)
    return selected


def prepare(row, inner, full_parents, selected, gates_by_parent, outer, active):
    mass, graph = {}, {}
    for j, (parent, gates, keep) in enumerate(zip(row["parents"], gates_by_parent, selected, strict=True)):
        chosen = [(label, group) for label, group in gates.items() if label in keep]
        if chosen:
            profile = parent["independent"][inner]
            local_mass, local_graph, edges = LEGACY["reserved_parent"](parent, profile, [group for _, group in chosen])
        else:
            local_mass, local_graph = full_parents[j]
            edges = []
        offset = PARENTS * j
        mass.update((offset + i, m) for i, m in enumerate(local_mass))
        for (a, b), edge in local_graph.items():
            graph[offset + a, offset + b] = edge
        for (label, _), (size, links) in zip(chosen, edges, strict=True):
            mass[label] = size
            for i, edge in links:
                graph[offset + i, label] = edge
    for a, b, n in outer:
        if a in mass and b in mass:
            LEGACY["add_edge"](graph, a, b, Edge(2 * BETA * n))
    labels = sorted(mass)
    pack = {a: i for i, a in enumerate(labels)}
    packed_graph = {(pack[a], pack[b]): edge for (a, b), edge in graph.items()}
    setup = [mass[a] for a in labels], packed_graph, active
    return setup, labels, passive_pairs(packed_graph, active)


def run_frame(row, previous, complete):
    ident = tuple(row[k] for k in ("side", "chain", "sample"))
    for record in (previous, complete):
        if ident != tuple(record[k] for k in ("side", "chain", "sample")):
            raise ValueError("the three geometry records do not align")
        if len(record["shadows"]) != 2:
            raise ValueError("expected two inner shadows")
    scores = {tag: [] for tag in MODES}
    gate_counts, edge_counts, shared_mass32 = [], [], []
    for inner, (old, full) in enumerate(zip(previous["shadows"], complete["shadows"], strict=True)):
        gates_by_parent, parent_of, outer = unpack_geometry(full, old)
        gate_counts.append(sum(map(len, gates_by_parent)))
        edge_counts.append(len(outer))
        full_parents, active = [], []
        for j, parent in enumerate(row["parents"]):
            base = reduce_parent(parent, parent["independent"][inner])
            anchors = anchor_scores(*base)
            full_parents.append(base)
            active.append(PARENTS * j + max(range(PARENTS), key=anchors.__getitem__))
        mass32 = [set(list(gates)[:LEGACY_CAP]) for gates in gates_by_parent]
        active32 = encounter_reserve(row["parents"], active, gates_by_parent, parent_of, outer)
        shared_mass32.append(sum(len(a & b) for a, b in zip(mass32, active32, strict=True)))
        selections = {
            "zero": [set() for _ in gates_by_parent],
            "mass32": mass32,
            "active32": active32,
            "mass128": [set(list(gates)[:128]) for gates in gates_by_parent],
            "all": [set(gates) for gates in gates_by_parent],
        }
        prepared = {mode: prepare(row, inner, full_parents, selected, gates_by_parent, outer, active)
                    for mode, selected in selections.items()}
        for shadow in range(2):
            seed = f"two-port-transfer/1/{ident}/{inner}/{shadow}"
            uniform = LEGACY["shared_uniforms"](prepared["zero"][0], seed)
            for mode, ((mass, graph, active), labels, pairs) in prepared.items():
                draws = (uniform((labels[a], labels[b])) for a, b in pairs)
                final = reduce_root(mass, graph, active, draws.__next__)
                scores[mode].append(max(anchor_scores(*final)))
    means = {mode: mean(values) for mode, values in scores.items()}
    legacy, _ = LEGACY["frame_scores"](row, previous)
    if not all(math.isclose(means[mode], legacy[cap], rel_tol=1e-13) for mode, cap in (("zero", 0), ("mass32", 32))):
        raise ValueError(f"legacy baseline mismatch at {ident}: {means}, {legacy}")
    return means, {"gates_all": mean(gate_counts), "outer_bundles_all": mean(edge_counts),
                   "active32_mass32_overlap": mean(shared_mass32)}


def run_chain(side, chain, data):
    start = perf_counter()
    name = f"free-{side}-{chain}.jsonl.gz"
    with (gzip.open(BASE["DATA"] / name, "rt") as original,
          gzip.open(LEGACY["DATA"] / name, "rt") as previous,
          gzip.open(data / name, "rt") as full):
        frames = [run_frame(json.loads(a), json.loads(b), json.loads(c))
                  for a, b, c in zip(original, previous, full, strict=True)]
    if len(frames) != 32:
        raise ValueError(f"wrong prefix length in {name}")
    scores = {mode: mean(score[mode] for score, _ in frames) for mode in MODES}
    geometry = {field: mean(profile[field] for _, profile in frames) for field in frames[0][1]}
    rss_unit = 1024**2 if sys.platform == "darwin" else 1024
    peak_mebibytes = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / rss_unit
    print(f"L={side}, chain {chain}: {perf_counter() - start:.1f} s, {peak_mebibytes:.0f} MiB peak RSS, "
          f"{geometry['gates_all']:.1f} outgoing groups, {geometry['outer_bundles_all']:.1f} outer bundles", flush=True)
    return scores, geometry


def summarize(side, chains, previous):
    ref = BASE["REFERENCE"]
    estimate = ref["estimate"]
    norm = side**2.25
    for index, (scores, _) in enumerate(chains):
        for mode, cap in (("zero", "0"), ("mass32", "32")):
            if not math.isclose(scores[mode], previous[cap]["chain_means"][index], rel_tol=1e-13):
                raise ValueError(f"L={side} chain {index}: legacy {mode} mean changed")
    ratio_base = [64 * ref["free_child"](side // 4, i) for i in range(4)] if side == 128 else None
    results = {}
    for mode in MODES:
        values = [scores[mode] for scores, _ in chains]
        result = {"score_normalized": estimate([v / norm for v in values]), "chain_means": values}
        if ratio_base:
            result["score_over_64_free_grandchildren"] = estimate(values, ratio_base, independent=True)
        if mode not in ("zero", "mass32"):
            result["change_vs_mass32_normalized"] = estimate(
                [(v - scores["mass32"]) / norm for v, (scores, _) in zip(values, chains, strict=True)],
            )
        results[mode] = result
    geometry = {field: estimate([g[field] for _, g in chains]) for field in chains[0][1]}
    return {"modes": results, "geometry": geometry}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=(64, 128), default=[64, 128])
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--data", type=Path, help="override the collector's data directory")
    parser.add_argument("--output", type=Path, default=HERE / "port-choice-result.json")
    args = parser.parse_args()
    if args.data is None:
        manifest = HERE / "port-complete-record-manifest.json"
        args.data = HERE / json.loads(manifest.read_text())["directory"] if manifest.is_file() else DATA
    previous = json.loads((HERE / "port-reserve-transfer-result.json").read_text())["sizes"]
    result = {"beta": BETA, "target_rate": BASE["ROOT_TARGET"], "sizes": {}}
    for side in args.sides:
        start = perf_counter()
        if args.workers == 1:
            chains = [run_chain(side, i, args.data) for i in range(4)]
        else:
            with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
                chains = list(pool.map(run_chain, [side] * 4, range(4), [args.data] * 4))
        result["sizes"][side] = summarize(side, chains, previous[str(side)])
        print(f"L={side}: {perf_counter() - start:.1f} s total, both baseline modes match", flush=True)
        for mode, stats in result["sizes"][side]["modes"].items():
            print(mode, stats["score_normalized"], stats.get("score_over_64_free_grandchildren"), flush=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
