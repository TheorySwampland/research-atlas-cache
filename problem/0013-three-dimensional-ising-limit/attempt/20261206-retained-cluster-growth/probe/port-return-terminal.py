"""Evaluate complete last-star graphs from the existing 32-reserve return construction."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import gzip
from hashlib import sha256
from itertools import product
import json
import math
import multiprocessing
from pathlib import Path
import resource
import runpy
from statistics import mean
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import perf_counter


HERE = Path(__file__).resolve().parent
RETURN = runpy.run_path(str(HERE / "port-return.py"))
CHOICE = RETURN["CHOICE"]
LEGACY = RETURN["LEGACY"]
BASE = RETURN["BASE"]
BETA = RETURN["BETA"]
CAPS = RETURN["CAPS"]
Edge = BASE["Edge"]
Components = BASE["Components"]


def expose_last(mass, graph, active, uniform):
    """Use the old terminal passive background and keep every remaining incidence."""
    indices = {site: i for i, site in enumerate(active)}
    components = Components(len(mass))
    opened = []
    for (a, b), edge in sorted(graph.items()):
        if a not in indices and b not in indices and uniform() < math.tanh(edge.strength / 2):
            components.join(a, b)
            opened.append((a, edge.bonus))
    passive_mass = defaultdict(float)
    for site, size in enumerate(mass):
        if site not in indices:
            passive_mass[components.root(site)] += size
    for site, bonus in opened:
        passive_mass[components.root(site)] += bonus
    direct, residual = {}, defaultdict(dict)
    for (a, b), edge in graph.items():
        if a in indices and b in indices:
            direct[indices[a], indices[b]] = edge
        elif a in indices or b in indices:
            terminal, passive = (a, b) if a in indices else (b, a)
            contacts = residual[components.root(passive)]
            i = indices[terminal]
            contacts[i] = BASE["parallel"](contacts.get(i), edge)
    stars = [(passive_mass[group], contacts) for group, contacts in sorted(residual.items())]
    return [mass[site] for site in active], direct, stars


def write_graph(out, seed, graph):
    mass, direct, stars = graph
    print(seed, len(direct), len(stars), *mass, file=out)
    for (a, b), edge in direct.items():
        print(a, b, edge.strength, edge.bonus, file=out)
    for size, contacts in stars:
        values = [value for i, edge in contacts.items() for value in (i, edge.strength, edge.bonus)]
        print(size, len(contacts), *values, file=out)


def two_terminal_view(graph):
    mass, direct, stars = graph
    restricted = []
    for m, ports in stars:
        top = sorted(ports, key=lambda i: (-ports[i].strength, -mass[i], i))[:2]
        restricted.append((m, {i: ports[i] for i in top}))
    return mass, direct, restricted


def write_frame(out, row, previous, complete, caps):
    ident = tuple(row[key] for key in ("side", "chain", "sample"))
    if any(ident != tuple(record[key] for key in ("side", "chain", "sample")) for record in (previous, complete)):
        raise ValueError(f"three-way input mismatch at {ident}")
    meta = []
    for inner, (old, full) in enumerate(zip(previous["shadows"], complete["shadows"], strict=True)):
        gates, _, outer = CHOICE["unpack_geometry"](full, old)
        active, full_parents = [], []
        for j, parent in enumerate(row["parents"]):
            reduced = BASE["reduce_parent"](parent, parent["independent"][inner])
            anchor = BASE["anchor_scores"](*reduced)
            full_parents.append(reduced)
            active.append(8 * j + max(range(8), key=anchor.__getitem__))
        baseline, _, _ = CHOICE["prepare"](row, inner, full_parents, [set() for _ in gates], gates, outer, active)
        downstream = [LEGACY["shared_uniforms"](baseline, f"two-port-transfer/1/{ident}/{inner}/{draw}")
                      for draw in range(2)]
        openings = {n: math.tanh(BETA * n) for n in {n for _, _, n in outer}}
        for cap in caps:
            base, omitted = RETURN["prepare"](row, inner, gates, outer, cap)
            _, _, labels = base
            for draw in range(2):
                seed = f"port-return/1/background/{ident}/{inner}/{draw}"
                returns = RETURN["background"](omitted, openings, seed)
                mass, graph = RETURN["fold_returns"](base, returns, 2)
                pairs = LEGACY["passive_pairs"](graph, active)
                for last, uniform in enumerate(downstream):
                    rng_label = f"port-return-terminal/1/{ident}/{inner}/{draw}/{last}/{cap}"
                    seed = int.from_bytes(sha256(rng_label.encode()).digest()[:8], "big")

                    def uniforms():
                        return (uniform((labels[a], labels[b])) for a, b in pairs)

                    exposed = expose_last(mass, graph, active, uniforms().__next__)
                    write_graph(out, seed, exposed)
                    meta.append((cap, None, sum(len(s) > 2 for _, s in exposed[2])))
                    if row["sample"] == 0:
                        legacy = max(BASE["anchor_scores"](*BASE["reduce_root"](mass, graph, active, uniforms().__next__)))
                        write_graph(out, seed, two_terminal_view(exposed))
                        meta.append((cap, legacy, 0))
    return meta


def synthetic_expectations(graph):
    mass, direct, stars = graph
    masses = list(mass) + [m for m, _ in stars]
    links = [(a, b, edge) for (a, b), edge in direct.items()]
    links.extend((8 + z, i, edge) for z, (_, arms) in enumerate(stars) for i, edge in arms.items())
    sum_anchor, sum_winner, norm = [0.0] * 8, 0.0, 0.0
    for states in product((False, True), repeat=len(links)):
        components = Components(len(masses))
        weight = 1.0
        for is_open, (a, b, edge) in zip(states, links, strict=True):
            p = -math.expm1(-edge.strength)
            weight *= p if is_open else math.exp(-edge.strength)
            if is_open:
                components.join(a, b)
        totals = defaultdict(float)
        for i, m in enumerate(masses):
            totals[components.root(i)] += m
        for is_open, (a, _, edge) in zip(states, links, strict=True):
            if is_open:
                totals[components.root(a)] += edge.bonus
        weight *= 2**len(totals)
        anchored = [totals[components.root(i)] for i in range(8)]
        for i, m in enumerate(anchored):
            sum_anchor[i] += weight * m
        sum_winner += weight * max(anchored)
        norm += weight
    return max(sum_anchor) / norm, sum_winner / norm


def check_solver(binary, scratch):
    direct = {(0, 1): Edge(0.4, 2.5), (2, 3): Edge(0.7, 1.5)}
    stars = [(4.0, {0: Edge(0.6, 1.2), 2: Edge(1.1, 2.1), 3: Edge(0.8, 3.0)}),
             (9.0, {3: Edge(0.7, 3.2)})]
    graph = ([2., 7., 3., 1., 8., 1., 1., 1.], direct, stars)
    example = scratch / "example.txt"
    with example.open("w") as out:
        write_graph(out, 663646, graph)
    with example.open() as source:
        result = subprocess.run([binary, "8192"], stdin=source, capture_output=True, text=True, check=True)
    exact, winner = synthetic_expectations(graph)
    observed_anchor, observed_winner, variance = map(float, result.stdout.split())
    if (not math.isclose(exact, observed_anchor, rel_tol=2e-13)
            or abs(winner - observed_winner) > 6 * math.sqrt(variance)):
        raise ValueError(f"C++ conditional graph law disagrees with exhaustive marked FK: {result.stdout}")
    print("checked fixed and prospective marked masses against exhaustive FK on a synthetic graph", flush=True)


def run_chain(side, chain, data, scratch, binary, draws, caps):
    start = perf_counter()
    name = f"free-{side}-{chain}.jsonl.gz"
    graphs = scratch / f"terminal-{side}-{chain}.txt"
    results = scratch / f"scores-{side}-{chain}.txt"
    meta = []
    n = 0
    with (gzip.open(BASE["DATA"] / name, "rt") as original,
          gzip.open(LEGACY["DATA"] / name, "rt") as previous,
          gzip.open(data / name, "rt") as complete,
          graphs.open("w") as target):
        for sample, records in enumerate(zip(original, previous, complete, strict=True)):
            row, older, full = map(json.loads, records)
            if (row["side"], row["chain"], row["sample"]) != (side, chain, sample):
                raise ValueError(f"unexpected input row in {name}")
            meta.extend(write_frame(target, row, older, full, caps))
            n += 1
    if n != 32:
        raise ValueError(f"unexpected sample count in {name}")
    graph_time = perf_counter() - start
    with graphs.open() as source, results.open("w") as target:
        subprocess.run([binary, str(draws)], stdin=source, stdout=target, check=True)
    scores = {cap: [] for cap in caps}
    with results.open() as source:
        for (cap, baseline, mul), line in zip(meta, source, strict=True):
            exact, winner, variance = map(float, line.split())
            if baseline is not None:
                if not math.isclose(exact, baseline, rel_tol=5e-12):
                    raise ValueError(f"old two-arm score changed at {side=} {chain=} {cap=}: {exact}, {baseline}")
            else:
                scores[cap].append((exact, winner, variance, mul))
    output = {}
    for cap, rows in scores.items():
        if len(rows) != 8 * n:
            raise ValueError(f"missing exposed graph results for {side=} {chain=} {cap=}")
        output[cap] = {"anchor": mean(r[0] for r in rows), "winner": mean(r[1] for r in rows),
                       "mc_variance": math.fsum(r[2] for r in rows) / len(rows)**2,
                       "multi_stars": mean(r[3] for r in rows)}
    rss_unit = 1024**2 if sys.platform == "darwin" else 1024
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / rss_unit
    print(f"L={side}, chain {chain}: {graph_time:.1f}s expose, {perf_counter()-start-graph_time:.1f}s score, "
          f"{peak:.0f} MiB Python peak RSS", flush=True)
    return output


def summarize(side, chains, old, caps):
    reference = BASE["REFERENCE"]
    estimate = reference["estimate"]
    denom = [64 * reference["free_child"](side // 4, i) for i in range(4)] if side == 128 else None
    norm = side**2.25
    summary = {}
    for cap in caps:
        current = [row[cap] for row in chains]
        prior = old["caps"][str(cap)]
        old_scores = prior["two"]["chain_means"]
        fields = {
            "old_forward": prior["forward"], "old_two": prior["two"], "all_forward": old["all_forward"],
            "multi_stars_per_graph": estimate([r["multi_stars"] for r in current]),
            "winner_minus_anchor": estimate([(r["winner"] - r["anchor"]) / norm for r in current]),
        }
        for mode in ("anchor", "winner"):
            values = [r[mode] for r in current]
            result = {"normalized": estimate([v / norm for v in values]),
                      "minus_old_two": estimate([(v - previous) / norm for v, previous in zip(values, old_scores, strict=True)]),
                      "chain_means": values}
            if denom:
                result["over_64_free_grandchildren"] = estimate(values, denom, independent=True)
            if mode == "winner":
                mc = math.sqrt(sum(r["mc_variance"] for r in current)) / len(current)
                result["mc_se_normalized"] = mc / norm
                if denom:
                    result["mc_se_ratio"] = mc / mean(denom)
            fields[mode] = result
        summary[cap] = fields
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=(64, 128), default=[64, 128])
    parser.add_argument("--caps", nargs="+", type=int, choices=CAPS, default=CAPS)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--draws", type=int, default=256)
    parser.add_argument("--data", type=Path)
    parser.add_argument("--output", type=Path, default=HERE / "port-return-terminal-result.json")
    args = parser.parse_args()
    if args.draws < 256:
        parser.error("at least 256 iid draws per graph are needed")
    if args.data is None:
        manifest = HERE / "port-complete-record-manifest.json"
        args.data = HERE / json.loads(manifest.read_text())["directory"] if manifest.is_file() else CHOICE["DATA"]
    old = json.loads((HERE / "port-return-result.json").read_text())["sizes"]
    result = {"beta": BETA, "target_rate": BASE["ROOT_TARGET"], "iid_draws": args.draws, "sizes": {}}
    with TemporaryDirectory(prefix="port-return-terminal-") as temporary:
        scratch = Path(temporary)
        binary = scratch / "terminal"
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        HERE / "port-return-terminal.cpp", "-o", binary], check=True)
        check_solver(binary, scratch)
        for side in args.sides:
            start = perf_counter()
            if args.workers == 1:
                chains = [run_chain(side, i, args.data, scratch, binary, args.draws, args.caps) for i in range(4)]
            else:
                tasks = [(side, i, args.data, scratch, binary, args.draws, args.caps) for i in range(4)]
                with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
                    chains = list(pool.map(run_chain, *zip(*tasks, strict=True)))
            result["sizes"][side] = summarize(side, chains, old[str(side)], args.caps)
            print(f"L={side}: {perf_counter()-start:.1f}s total", flush=True)
            for cap, stats in result["sizes"][side].items():
                for mode in ("anchor", "winner"):
                    item = stats[mode]
                    print(cap, mode, item["normalized"], item.get("over_64_free_grandchildren"),
                          item.get("mc_se_normalized"), flush=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
