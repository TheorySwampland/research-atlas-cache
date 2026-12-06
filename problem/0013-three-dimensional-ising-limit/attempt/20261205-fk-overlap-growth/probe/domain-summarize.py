"""Estimate the domain-deletion share with paired, chainwise batch errors."""

from collections import defaultdict
import csv
from math import sqrt
from pathlib import Path
from statistics import fmean, stdev
import sys
from typing import NamedTuple


class Block(NamedTuple):
    first: float
    second: float
    product: float
    two_v: float
    cross: float
    total_2: float
    total_4: float
    deleted: float
    hit: float
    mirror: float
    hit_colors: float
    free_v: float
    endpoint: float


def read_chains(paths):
    data = defaultdict(dict)
    for path in paths:
        with path.open(newline="") as stream:
            for row in csv.DictReader(stream):
                side, window, burn, base, repeats, seed, index = (
                    int(row[key]) for key in ("L", "window", "burn", "batch", "repeats", "seed", "index")
                )
                values = tuple(int(row[key]) for key in (
                    "x1", "x2", "x1x2", "two_v", "cross", "total_2", "total_4", "deleted", "hit", "mirror",
                    "hit_colors", "free_v", "endpoint",
                ))
                if values[5] != values[3] + 2 * values[4] or window != side**3 // 16:
                    raise ValueError(f"bad mother moment or window for L={side}, seed={seed}")
                denominators = (
                    base * repeats * window, base * repeats * window, base * repeats * window**2,
                    base * window, base * window, base * window, base * window**2,
                    base * window, base, base * window, 2 * base * repeats * window,
                    base * window, base * window,
                )
                block = Block(*(value / scale for value, scale in zip(values, denominators, strict=True)))
                chain = data[side].setdefault(seed, (burn, base, repeats, row["start"], {}))
                if chain[:4] != (burn, base, repeats, row["start"]) or index in chain[4]:
                    raise ValueError(f"inconsistent data for L={side}, seed={seed}, index={index}")
                chain[4][index] = block
    return data


def block_mean(blocks):
    return Block(*(fmean(column) for column in zip(*blocks, strict=True)))


def chain_blocks(chains, length):
    by_chain = {}
    for seed, (_, base, _, start, values) in chains.items():
        if sorted(values) != list(range(len(values))) or length % base:
            raise ValueError(f"invalid batch indices or requested batch length for seed={seed}")
        step = length // base
        if len(values) % (2 * step):
            raise ValueError(f"each half-chain must divide into full batches for seed={seed}")
        batches = [
            block_mean([values[index] for index in range(first, first + step)])
            for first in range(0, len(values), step)
        ]
        by_chain[seed] = (start, batches)
    return by_chain


def estimates(blocks):
    n_sqrt = sqrt(len(blocks))
    pooled = block_mean(blocks)
    remaining = pooled.two_v / 2 - pooled.cross
    var = pooled.product - pooled.first * pooled.second
    fourth = 3 * pooled.total_2**2 - pooled.total_4
    ratio = 6 * var / fourth
    hit = pooled.hit
    colors = (pooled.first + pooled.second) / 2
    hit_mean = pooled.hit_colors / hit
    miss_mean = (colors - pooled.hit_colors) / (1 - hit)
    loss = miss_mean - hit_mean
    diagonal_loss = pooled.deleted / hit
    projection = hit * (1 - hit) * loss**2
    projected_ratio = 6 * projection / fourth
    projected_binder = 6 * projection / pooled.total_2**2
    loss_over_v = 2 * loss / pooled.two_v
    endpoint_loss = pooled.endpoint / hit
    path_loss = loss - endpoint_loss
    free_v = pooled.free_v
    loss_over_free_v = loss / free_v
    endpoint_over_free_v = endpoint_loss / free_v
    path_over_free_v = path_loss / free_v

    def report(value, contributions):
        return value, stdev(contributions) / n_sqrt

    # These are the batchwise linearizations of covariance and cumulant.
    var_linear = [
        b.product - pooled.second * b.first - pooled.first * b.second for b in blocks
    ]
    fourth_linear = [6 * pooled.total_2 * b.total_2 - b.total_4 for b in blocks]
    remaining_all = [b.two_v / 2 - b.cross for b in blocks]
    hit_linear = [(b.hit_colors - hit_mean * b.hit) / hit for b in blocks]
    miss_linear = [
        ((b.first + b.second) / 2 - b.hit_colors + miss_mean * b.hit) / (1 - hit)
        for b in blocks
    ]
    loss_linear = [miss - yes for miss, yes in zip(miss_linear, hit_linear, strict=True)]
    endpoint_linear = [(b.endpoint - endpoint_loss * b.hit) / hit for b in blocks]
    path_linear = [d - e for d, e in zip(loss_linear, endpoint_linear, strict=True)]
    projected_linear = [
        (1 - 2 * hit) * loss**2 * b.hit + 2 * hit * (1 - hit) * loss * change
        for b, change in zip(blocks, loss_linear, strict=True)
    ]
    return {
        "X1": report(pooled.first, [b.first for b in blocks]),
        "X2": report(pooled.second, [b.second for b in blocks]),
        "V": report(pooled.two_v / 2, [b.two_v / 2 for b in blocks]),
        "C": report(pooled.cross, [b.cross for b in blocks]),
        "V-C": report(remaining, remaining_all),
        "X1-(V-C)": report(pooled.first - remaining, [
            b.first - d for b, d in zip(blocks, remaining_all, strict=True)
        ]),
        "X2-(V-C)": report(pooled.second - remaining, [
            b.second - d for b, d in zip(blocks, remaining_all, strict=True)
        ]),
        "Var": report(var, var_linear),
        "-k4": report(fourth, fourth_linear),
        "ratio": report(ratio, [
            (6 * v - ratio * k) / fourth for v, k in zip(var_linear, fourth_linear, strict=True)
        ]),
        "deleted": report(pooled.deleted, [b.deleted for b in blocks]),
        "hit": report(pooled.hit, [b.hit for b in blocks]),
        "mirror": report(pooled.mirror, [b.mirror for b in blocks]),
        "deleted-mirror": report(pooled.deleted - pooled.mirror, [
            b.deleted - b.mirror for b in blocks
        ]),
        "hit-mean": report(hit_mean, hit_linear),
        "miss-mean": report(miss_mean, miss_linear),
        "hit-loss": report(loss, loss_linear),
        "hit-diagonal-loss": report(diagonal_loss, [
            (b.deleted - diagonal_loss * b.hit) / hit for b in blocks
        ]),
        "projected-var": report(projection, projected_linear),
        "projected-ratio": report(projected_ratio, [
            (6 * v - projected_ratio * k) / fourth
            for v, k in zip(projected_linear, fourth_linear, strict=True)
        ]),
        "projected-binder": report(projected_binder, [
            6 * v / pooled.total_2**2 - 2 * projected_binder * b.total_2 / pooled.total_2
            for v, b in zip(projected_linear, blocks, strict=True)
        ]),
        "hit-loss-over-v": report(loss_over_v, [
            (2 * change - loss_over_v * b.two_v) / pooled.two_v
            for change, b in zip(loss_linear, blocks, strict=True)
        ]),
        "V_D": report(free_v, [b.free_v for b in blocks]),
        "endpoint-loss": report(endpoint_loss, endpoint_linear),
        "path-loss": report(path_loss, path_linear),
        "hit-loss-over-vd": report(loss_over_free_v, [
            (change - loss_over_free_v * b.free_v) / free_v
            for change, b in zip(loss_linear, blocks, strict=True)
        ]),
        "endpoint-over-vd": report(endpoint_over_free_v, [
            (change - endpoint_over_free_v * b.free_v) / free_v
            for change, b in zip(endpoint_linear, blocks, strict=True)
        ]),
        "path-over-vd": report(path_over_free_v, [
            (change - path_over_free_v * b.free_v) / free_v
            for change, b in zip(path_linear, blocks, strict=True)
        ]),
    }


def show(results, names):
    return "  ".join(f"{name}={results[name][0]:.8g} ± {results[name][1]:.4g}" for name in names)


def summarize(data):
    for side, chains in sorted(data.items()):
        print(f"L={side}")
        for length in (64, 128, 256):
            by_chain = chain_blocks(chains, length)
            blocks = [b for _, values in by_chain.values() for b in values]
            results = estimates(blocks)
            print(length, len(blocks), show(results, ("Var", "-k4", "ratio", "projected-ratio", "path-over-vd")))
            if length == 128:
                print(show(results, ("X1", "X2", "V", "C", "V-C")))
                print(show(results, ("X1-(V-C)", "X2-(V-C)", "deleted", "hit", "mirror", "deleted-mirror")))
                print(show(results, ("hit-mean", "miss-mean", "hit-loss", "hit-diagonal-loss", "projected-var")))
                print(show(results, ("projected-binder", "hit-loss-over-v")))
                print(show(results, ("V_D", "endpoint-loss", "path-loss")))
                print(show(results, ("hit-loss-over-vd", "endpoint-over-vd", "path-over-vd")))
                splits = {
                    "cold": [b for start, values in by_chain.values() if start == "cold" for b in values],
                    "hot": [b for start, values in by_chain.values() if start == "hot" for b in values],
                    "first half": [b for _, values in by_chain.values() for b in values[:len(values) // 2]],
                    "second half": [b for _, values in by_chain.values() for b in values[len(values) // 2:]],
                }
                for label, split in splits.items():
                    print(label, show(estimates(split), ("Var", "-k4", "ratio", "path-over-vd")))


if __name__ == "__main__":
    summarize(read_chains(map(Path, sys.argv[1:])))
