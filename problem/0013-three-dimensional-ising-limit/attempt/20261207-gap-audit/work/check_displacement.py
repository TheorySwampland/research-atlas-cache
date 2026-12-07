"""Check three positive-cap partition functions and the transverse sewing test."""
import argparse
import csv
import math
from collections import defaultdict
from pathlib import Path
from statistics import stdev

import numpy as np


def slice_transfer(width, beta, transverse=None):
    """Return the slice magnetizations and a symmetric transfer operation."""
    horizontal = beta if transverse is None else transverse
    count = width * width
    states = np.arange(1 << count, dtype=np.int64)
    signs = 1 - 2 * ((states[:, None] >> np.arange(count)) & 1)
    grid = np.arange(count).reshape(width, width)
    pairs = list(zip(grid[:, :-1].flat, grid[:, 1:].flat))
    pairs.extend(zip(grid[:-1, :].flat, grid[1:, :].flat))
    within = sum((signs[:, i] * signs[:, j] for i, j in pairs), start=np.zeros(len(states)))
    half = np.exp(horizontal * within / 2)
    aligned, opposite = np.exp(beta), np.exp(-beta)

    def advance(current):
        out = half * current
        for bit in range(count):
            pair = out.reshape(-1, 2, 1 << bit)
            a, b = pair[:, 0, :].copy(), pair[:, 1, :].copy()
            pair[:, 0, :] = aligned * a + opposite * b
            pair[:, 1, :] = opposite * a + aligned * b
        return half * out

    return signs.sum(axis=1), advance


def transfer_curvature(width, n, m, beta, transverse=None):
    """Contract a complete free square slice. Common scalar factors cancel."""
    magnetization, advance = slice_transfer(width, beta, transverse)
    half_paths = {}
    current = np.zeros(len(magnetization))
    current[0] = 1.
    for layer in range(1, m + 1):
        current = advance(current)
        current /= np.linalg.norm(current)
        if layer in (n, m):
            half_paths[layer] = current.copy()
    affinity = np.dot(half_paths[n], half_paths[m])
    return -2 * math.log(affinity)


def surface_upper_bound(width, beta):
    """Sum the actual near-cap connected correlations with triangular weights."""
    magnetization, advance = slice_transfer(width, beta)
    pinned = np.zeros(len(magnetization))
    pinned[0] = 1.
    edge = advance(pinned)
    # A constant shift of either surface magnetization preserves covariance.
    shift = np.dot(edge, edge * magnetization) / np.dot(edge, edge)
    marked = (magnetization - shift) * edge
    plain, inserted = edge, marked
    total = 0.
    for gap in range(1, 4 * width - 1):
        plain, inserted = advance(plain), advance(inserted)
        factor = np.linalg.norm(plain)
        plain, inserted = plain / factor, inserted / factor
        index = gap - 2 * width
        if index < 0:
            continue
        z = np.dot(edge, plain)
        mean = np.dot(marked, plain) / z
        covariance = np.dot(marked, inserted) / z - mean**2
        multiplicity = min(index + 1, 2 * width - 1 - index)
        total += multiplicity * covariance
    return total / (1 + math.tanh(beta))**2


def summarize(path):
    groups = defaultdict(lambda: defaultdict(list))
    with path.open() as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            key = tuple(int(row[k]) for k in ("width", "n", "m"))
            hits, misses = int(row["cross"]), int(row["no_cross"])
            assert hits + misses == int(row["sweeps"])
            groups[key][int(row["chain"])].append((misses, hits + misses))
    for key, chains in sorted(groups.items()):
        counts = [sum(x[1] for x in batches) for batches in chains.values()]
        assert len(set(counts)) == 1 and len(counts) == 4
        means = [sum(x[0] for x in batches) / counts[0] for batches in chains.values()]
        batch_means = [a / b for batches in chains.values() for a, b in batches]
        estimate = sum(means) / len(means)
        chain_se = stdev(means) / math.sqrt(len(means))
        batch_se = stdev(batch_means) / math.sqrt(len(batch_means))
        print(*key, f"{estimate:.6f}", f"{max(chain_se, batch_se):.6f}",
              f"{-math.log(estimate):.6f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", type=Path)
    args = parser.parse_args()
    beta = .221654626
    for width, n, m in [(2, 1, 4), (4, 1, 8), (4, 2, 128), (4, 4, 8), (4, 4, 128)]:
        curvature = transfer_curvature(width, n, m, beta)
        print("transfer", width, n, m, f"no_cross={math.exp(-curvature):.9f}",
              f"curvature={curvature:.9f}")
    for width in (2, 3, 4):
        curvature = transfer_curvature(width, width, 2 * width, beta)
        upper = surface_upper_bound(width, beta)
        assert 0 < curvature <= upper
        print("surface", width, f"curvature={curvature:.9f}", f"upper={upper:.9f}")
    split = transfer_curvature(4, 4, 8, beta, transverse=0.)
    t = math.tanh(beta)
    chain_value = (math.log1p(t**8) + math.log1p(t**16) - 2*math.log1p(t**12))
    assert math.isclose(split, 16*chain_value, rel_tol=1e-8)
    print("separated", f"curvature={split:.9f}")
    if args.sample:
        summarize(args.sample)
