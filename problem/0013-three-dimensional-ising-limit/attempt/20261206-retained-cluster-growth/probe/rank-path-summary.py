"""Summarize rank-capped replay, with a free FK lower bound on the rank-one root graph."""

import argparse
from collections import defaultdict
import csv
from functools import cache
import gzip
import json
import math
from pathlib import Path
import runpy
from statistics import fmean


HERE = Path(__file__).resolve().parent
REPLAY = runpy.run_path(str(HERE / "rank-path.py"))
THRESHOLD = 2**(-3 / 4)
BETA = 0.221654626
EDGES = REPLAY["seam_pairs"]()
REPLICAS = REPLAY["REPLICAS"]
FIELDS = ("offered", "retained", "largest", "native_total", "native_largest")
ROOT_GRAPH_FIELDS = ("free_largest", "max_child")


def variance(deleted):
    center = fmean(deleted)
    return (len(deleted) - 1) / len(deleted) * math.fsum((value - center)**2 for value in deleted)


def estimate(chains, quantity):
    selected = list(chains)
    chain_values = [quantity(chains[i]) for i in selected]
    all_chains = [row for i in selected for row in chains[i]]
    deleted = [quantity([row for i in selected if i != omit for row in chains[i]]) for omit in selected]
    return {"mean": quantity(all_chains), "se": math.sqrt(variance(deleted)), "chain_values": chain_values}


def estimate_across_sizes(host, child, quantity):
    all_hosts = [row for chain in host.values() for row in chain]
    all_children = [row for chain in child.values() for row in chain]
    deleted_host = [
        quantity([row for i, chain in host.items() if i != omit for row in chain], all_children)
        for omit in host
    ]
    deleted_child = [
        quantity(all_hosts, [row for i, chain in child.items() if i != omit for row in chain])
        for omit in child
    ]
    return {"mean": quantity(all_hosts, all_children),
            "se": math.sqrt(variance(deleted_host) + variance(deleted_child))}


def mean(rows, field):
    return fmean(row[field] for row in rows)


@cache
def component_partitions():
    partitions = [(1, 2, 4, 8, 16, 32, 64, 128)]
    for mask in range(1, 1 << len(EDGES)):
        bit = mask & -mask
        a, b = EDGES[bit.bit_length() - 1]
        blocks = partitions[mask ^ bit]
        left = next(block for block in blocks if block & (1 << a))
        right = next(block for block in blocks if block & (1 << b))
        if left == right:
            partitions.append(blocks)
        else:
            partitions.append((*[block for block in blocks if block != left and block != right], left | right))
    return [(1 << len(blocks), blocks) for blocks in partitions]


def free_expected_largest(masses, contacts):
    weights = [(0, 1.0)]
    for j, n in enumerate(contacts):
        if not n:
            continue
        closed, opened = math.exp(-2 * BETA * n), -math.expm1(-2 * BETA * n)
        threshold = 1 << j
        preceding = weights
        weights = [(mask | threshold, w * opened) for mask, w in preceding if w * opened]
        if closed:
            weights.extend((mask, w * closed) for mask, w in preceding if w * closed)
    block_mass = [0]
    for mask in range(1, 256):
        bit = mask & -mask
        block_mass.append(block_mass[mask ^ bit] + masses[bit.bit_length() - 1])
    numerator, denominator = [], []
    partitions = component_partitions()
    for mask, weight in weights:
        q_factor, blocks = partitions[mask]
        weighted = weight * q_factor
        numerator.append(weighted * max(block_mass[block] for block in blocks))
        denominator.append(weighted)
    return math.fsum(numerator) / math.fsum(denominator)


def verify_exact():
    masses = [11, 7, 4, 3, 2, 1, 1, 1]
    for n in (0, 1, 8, 500):
        bound = free_expected_largest(masses, [n] + [0] * (len(EDGES) - 1))
        expected = 11 + 7 * math.tanh(BETA * n)
        if not math.isclose(bound, expected, abs_tol=1e-13):
            raise ValueError(f"one-bundle exact FK reduction differs: {bound=} {expected=}")
    if not math.isclose(free_expected_largest(masses, [500] * len(EDGES)), sum(masses)):
        raise ValueError("connected saturated cube did not return its entire mass")


def read_data(side, directory):
    layers, graphs = defaultdict(dict), defaultdict(dict)
    for i in REPLICAS:
        with gzip.open(directory / f"free-{side}-{i}.csv.gz", "rt", newline="") as source:
            for row in csv.DictReader(source):
                base, cap, width = (int(row[k]) for k in ("base", "cap", "width"))
                layers[base, cap, width].setdefault(i, []).append({k: int(row[k]) for k in FIELDS})
        with gzip.open(directory / f"graph-{side}-{i}.csv.gz", "rt", newline="") as source:
            for row in csv.DictReader(source):
                base = int(row["base"])
                masses = [int(row[f"m{j}"]) for j in range(8)]
                contacts = [int(row[f"n{a}{b}"]) for a, b in EDGES]
                largest = free_expected_largest(masses, contacts)
                if not max(masses) - 1e-10 <= largest <= sum(masses) + 1e-10:
                    raise ValueError(f"inconsistent conditional free maximum at {side=} {i=}: {row}")
                graphs[base].setdefault(i, []).append({"free_largest": largest, "max_child": max(masses)})
    for chains in layers.values():
        lengths = {len(chain) for chain in chains.values()}
        if len(lengths) != 1 or set(chains) != set(REPLICAS):
            raise ValueError(f"inconsistent replay lengths at {side=}")
    for base, chains in graphs.items():
        for i, frames in chains.items():
            root = layers[base, 1, side][i]
            for frame, row in zip(frames, root, strict=True):
                frame["offered"] = row["offered"]
                frame["actual_largest"] = row["largest"]
    return layers, graphs


def summarize(side, layers, graphs, smaller):
    paths = {}
    normalizer = side**(9 / 4)
    for (base, cap, width), chains in sorted(layers.items()):
        path = paths.setdefault(base, {}).setdefault(cap, {"layers": {}})
        layer = {field: estimate(chains, lambda rows: mean(rows, field)) for field in FIELDS[:3]}
        if width > base:
            layer["rho"] = estimate(chains, lambda rows: mean(rows, "retained") / mean(rows, "offered"))
        path["layers"][width] = layer
        if width == side:
            root = {
                field: estimate(chains, lambda rows: mean(rows, field) / normalizer)
                for field in FIELDS[1:]
            }
            root["retained_over_native"] = estimate(
                chains, lambda rows: mean(rows, "retained") / mean(rows, "native_total"),
            )
            root["largest_over_native"] = estimate(
                chains, lambda rows: mean(rows, "largest") / mean(rows, "native_largest"),
            )
            if base == side // 2 and smaller is not None:
                child = smaller[min(REPLAY["starting_widths"](side // 2)), cap, side // 2]
                root["native_child_enhancement"] = estimate_across_sizes(
                    chains, child, lambda host, octants: mean(host, "offered") / (8 * mean(octants, "native_total")),
                )
                root["retained_over_free_child_sum"] = estimate_across_sizes(
                    chains, child, lambda host, octants: mean(host, "retained") / (8 * mean(octants, "native_total")),
                )
            path["root_normalized"] = root
    for base, chains in sorted(graphs.items()):
        exact = {
            field: estimate(chains, lambda rows: mean(rows, field) / normalizer)
            for field in ROOT_GRAPH_FIELDS
        }
        exact["free_over_offered"] = estimate(
            chains, lambda rows: mean(rows, "free_largest") / mean(rows, "offered"),
        )
        exact["free_over_actual"] = estimate(
            chains, lambda rows: mean(rows, "free_largest") / mean(rows, "actual_largest"),
        )
        for frame_group in chains.values():
            if any(frame["actual_largest"] < frame["max_child"] for frame in frame_group):
                raise ValueError(f"actual rank one loses largest offered child at {base=} {side=}")
        paths[base][1]["root_conditional_free"] = exact
    return {"kept_per_chain": len(next(iter(layers.values()))[0]), "paths": paths}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=REPLAY["COLLECTOR"]["ALL_SIZES"])
    parser.add_argument("--data", type=Path, default=REPLAY["DATA"])
    parser.add_argument("--output", type=Path, default=HERE / "rank-path-result.json")
    args = parser.parse_args()
    sides = sorted(args.sides or [
        side for side in REPLAY["COLLECTOR"]["ALL_SIZES"]
        if all((args.data / f"free-{side}-{i}.csv.gz").exists() for i in REPLICAS)
    ])
    if not sides:
        parser.error("no complete four-chain ensemble found")
    verify_exact()
    data = {side: read_data(side, args.data) for side in sides}
    results = {
        "threshold": THRESHOLD,
        "sizes": {side: summarize(side, *data[side], data.get(side // 2, (None,))[0]) for side in sides},
    }
    args.output.write_text(json.dumps(results, indent=2) + "\n")
    print(f"checked one-bundle FK formula and summarized L={', '.join(map(str, sides))}", flush=True)


if __name__ == "__main__":
    main()
