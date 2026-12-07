"""Return the unopened outer contacts of omitted gates by one- or two-terminal reduction."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
import gzip
import json
import math
import multiprocessing
from pathlib import Path
import resource
import runpy
from statistics import mean
import sys
from time import perf_counter


HERE = Path(__file__).resolve().parent
CHOICE = runpy.run_path(str(HERE / "port-choice.py"))
LEGACY = CHOICE["LEGACY"]
BASE = CHOICE["BASE"]
BETA = CHOICE["BETA"]
SEEDS = CHOICE["SEEDS"]
PARENTS = CHOICE["PARENTS"]
CAPS = (0, 32)
MODES = ("leaf", "two")
Edge = BASE["Edge"]
Components = BASE["Components"]
reduce_root = BASE["reduce_root"]
anchor_scores = BASE["anchor_scores"]
passive_pairs = LEGACY["passive_pairs"]


def background_uniform(seed, a, b):
    digest = sha256(f"{seed}/{a}/{b}".encode()).digest()
    return (int.from_bytes(digest[:8], "big") >> 11) * 2**(-53)


def prepare(row, inner, gates, outer, cap):
    """Build only the live graph; record the omitted contacts with dense local labels."""
    mass, graph = {}, {}
    omitted = {}
    for j, (parent, groups) in enumerate(zip(row["parents"], gates, strict=True)):
        raw = parent["independent"][inner]
        residual = LEGACY["residual_profile"](raw, groups.values())
        local_mass, links = BASE["reduce_parent"](parent, residual)
        offset = PARENTS * j
        mass.update((offset + i, m) for i, m in enumerate(local_mass))
        for (a, b), edge in links.items():
            graph[offset + a, offset + b] = edge
        for rank, (label, (size, counts)) in enumerate(groups.items()):
            if rank < cap:
                mass[label] = size
                kept = sorted((i for i, n in enumerate(counts) if n),
                              key=lambda i: (-counts[i], -parent["masses"][i], i))[:2]
                for i in kept:
                    graph[offset + i, label] = Edge(2 * BETA * counts[i])
            else:
                omitted[label] = size, [(offset + i, n) for i, n in enumerate(counts) if n]

    labels = sorted(mass)
    live = {label: i for i, label in enumerate(labels)}
    drop = {label: i for i, label in enumerate(omitted)}
    mass = [mass[label] for label in labels]
    graph = {(live[a], live[b]): edge for (a, b), edge in graph.items()}
    omitted_mass = [size for size, _ in omitted.values()]
    incident = [(drop[gate], live[seed], n) for gate, (_, legs) in omitted.items() for seed, n in legs]
    boundary = []
    for a, b, n in outer:
        if a in live and b in live:
            LEGACY["add_edge"](graph, live[a], live[b], Edge(2 * BETA * n))
        elif a in drop and b in drop:
            boundary.append((drop[a], drop[b], a, b, n))
        else:
            passive, terminal = (a, b) if a in drop else (b, a)
            incident.append((drop[passive], live[terminal], n))
    return (mass, graph, labels), (omitted_mass, incident, boundary)


def background(dropped, t, seed):
    omitted_mass, incident, boundary = dropped
    components = Components(len(omitted_mass))
    for a, b, label_a, label_b, n in boundary:
        if background_uniform(seed, label_a, label_b) < t[n]:
            components.join(a, b)
    masses = defaultdict(int)
    for i, mass in enumerate(omitted_mass):
        masses[components.root(i)] += mass
    contacts = defaultdict(dict)
    for i, endpoint, n in incident:
        ports = contacts[components.root(i)]
        ports[endpoint] = ports.get(endpoint, 0) + n
    return [(masses[group], ports) for group, ports in sorted(contacts.items())]


def fold_returns(base, returns, limit):
    mass, graph, labels = base
    carried_mass, carried_graph = list(mass), graph.copy()
    for size, ports in returns:
        # Parallel raw contacts have already been added before the attachment cap.
        strongest = sorted(ports, key=lambda i: (-ports[i], -mass[i], labels[i]))[:limit]
        links = [(i, Edge(2 * BETA * ports[i])) for i in strongest]
        BASE["reduce_group"](size, links, mass, carried_mass, carried_graph)
    return carried_mass, carried_graph


def frame(row, previous, complete):
    ident = tuple(row[key] for key in ("side", "chain", "sample"))
    for record in (previous, complete):
        if ident != tuple(record[key] for key in ("side", "chain", "sample")) or len(record["shadows"]) != 2:
            raise ValueError(f"unmatched geometry at {ident}")
    scores = {(cap, arm): [] for cap in CAPS for arm in MODES}
    contacts, relays = {cap: [] for cap in CAPS}, {cap: [] for cap in CAPS}
    for inner, (old, full) in enumerate(zip(previous["shadows"], complete["shadows"], strict=True)):
        gates, _, outer = CHOICE["unpack_geometry"](full, old)
        full_parents, active = [], []
        for j, parent in enumerate(row["parents"]):
            reduced = BASE["reduce_parent"](parent, parent["independent"][inner])
            anchor = anchor_scores(*reduced)
            full_parents.append(reduced)
            active.append(PARENTS * j + max(range(PARENTS), key=anchor.__getitem__))
        baseline, _, _ = CHOICE["prepare"](row, inner, full_parents, [set() for _ in gates], gates, outer, active)
        downstream = [LEGACY["shared_uniforms"](baseline, f"two-port-transfer/1/{ident}/{inner}/{draw}")
                      for draw in range(2)]
        openings = {n: math.tanh(BETA * n) for n in {n for _, _, n in outer}}
        for cap in CAPS:
            base, omitted = prepare(row, inner, gates, outer, cap)
            _, _, labels = base
            for draw in range(2):
                seed = f"port-return/1/background/{ident}/{inner}/{draw}"
                returns = background(omitted, openings, seed)
                contacts[cap].append(len(returns))
                relays[cap].append(sum(len(ports) >= 2 for _, ports in returns))
                for limit, arm in enumerate(MODES, start=1):
                    mass, graph = fold_returns(base, returns, limit)
                    pairs = passive_pairs(graph, active)
                    for uniform in downstream:
                        draws = (uniform((labels[a], labels[b])) for a, b in pairs)
                        final = reduce_root(mass, graph, active, draws.__next__)
                        scores[cap, arm].append(max(anchor_scores(*final)))
    return ({tag: mean(v) for tag, v in scores.items()},
            {cap: {"attaching_groups": mean(contacts[cap]), "multi_terminal_groups": mean(relays[cap])} for cap in CAPS})


def run_chain(side, chain, data):
    start = perf_counter()
    name = f"free-{side}-{chain}.jsonl.gz"
    rows = []
    with (gzip.open(BASE["DATA"] / name, "rt") as original,
          gzip.open(LEGACY["DATA"] / name, "rt") as previous,
          gzip.open(data / name, "rt") as real):
        for sample, (a, b, c) in enumerate(zip(original, previous, real, strict=True)):
            row = json.loads(a)
            if (row["side"], row["chain"], row["sample"]) != (side, chain, sample):
                raise ValueError(f"unexpected row in {name}")
            rows.append(frame(row, json.loads(b), json.loads(c)))
    if len(rows) != 32:
        raise ValueError(f"wrong sample count for {name}")
    measures = {tag: mean(result[tag] for result, _ in rows) for tag in rows[0][0]}
    profile = {cap: {key: mean(p[cap][key] for _, p in rows) for key in rows[0][1][cap]} for cap in CAPS}
    rss_unit = 1024**2 if sys.platform == "darwin" else 1024
    memory = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / rss_unit
    print(f"L={side}, chain {chain}: {perf_counter() - start:.1f} s, {memory:.0f} MiB peak RSS", flush=True)
    return measures, profile


def summarize(side, rows, prior):
    ref = BASE["REFERENCE"]
    estimate = ref["estimate"]
    norm = side**2.25
    denominator = [64 * ref["free_child"](side // 4, i) for i in range(4)] if side == 128 else None
    all_forward = prior["all"]["chain_means"]
    result = {}
    for cap in CAPS:
        forward = prior["zero" if cap == 0 else "mass32"]["chain_means"]
        info = {"forward": prior["zero" if cap == 0 else "mass32"]}
        for arm in MODES:
            values = [row[cap, arm] for row, _ in rows]
            raw_leaf = [row[cap, "leaf"] for row, _ in rows]
            outcome = {
                "score_normalized": estimate([v / norm for v in values]),
                "change_vs_forward_normalized": estimate([(a - b) / norm for a, b in zip(values, forward, strict=True)]),
                "change_vs_all_forward_normalized": estimate([(a - b) / norm for a, b in zip(values, all_forward, strict=True)]),
                "chain_means": values,
            }
            if denominator:
                outcome["score_over_64_free_grandchildren"] = estimate(values, denominator, independent=True)
            if arm == "two":
                outcome["change_vs_leaf_normalized"] = estimate(
                    [(a - b) / norm for a, b in zip(values, raw_leaf, strict=True)],
                )
            info[arm] = outcome
        info["geometry"] = {key: estimate([geometry[cap][key] for _, geometry in rows])
                            for key in rows[0][1][cap]}
        result[cap] = info
    return {"caps": result, "all_forward": prior["all"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=(64, 128), default=[64, 128])
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--data", type=Path)
    parser.add_argument("--output", type=Path, default=HERE / "port-return-result.json")
    args = parser.parse_args()
    if args.data is None:
        manifest = HERE / "port-complete-record-manifest.json"
        args.data = HERE / json.loads(manifest.read_text())["directory"] if manifest.is_file() else CHOICE["DATA"]
    prior = json.loads((HERE / "port-choice-result.json").read_text())["sizes"]
    result = {"beta": BETA, "target_rate": BASE["ROOT_TARGET"], "sizes": {}}
    for side in args.sides:
        start = perf_counter()
        if args.workers == 1:
            rows = [run_chain(side, i, args.data) for i in range(4)]
        else:
            with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
                rows = list(pool.map(run_chain, [side] * 4, range(4), [args.data] * 4))
        result["sizes"][side] = summarize(side, rows, prior[str(side)]["modes"])
        print(f"L={side}: {perf_counter() - start:.1f} s total", flush=True)
        for cap, arms in result["sizes"][side]["caps"].items():
            for arm in MODES:
                values = arms[arm]
                print(cap, arm, values["score_normalized"], values.get("score_over_64_free_grandchildren"), flush=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
