"""Independent layer transfer and batch statistics for the opposite-wall surface arm."""
import argparse
import csv
import itertools
import math
import statistics
from collections import defaultdict
from pathlib import Path

import numpy as np


def exact_arm(width, beta, total_planes=None):
    """Propagate from fixed positive last plane to free first plane."""
    if total_planes is None:
        total_planes = width
    area = width**2
    states = np.arange(2**area)
    signs = (1 - 2 * ((states[:, None] >> np.arange(area)) & 1)).reshape(-1, width, width)
    pair_sum = (signs[:, 1:, :] * signs[:, :-1, :]).sum((1, 2))
    pair_sum += (signs[:, :, 1:] * signs[:, :, :-1]).sum((1, 2))
    internal = np.exp(beta * pair_sum)
    parallel, antiparallel = math.exp(beta), math.exp(-beta)
    measure = np.zeros(len(states))
    measure[0] = 1.0
    for _ in range(total_planes - 1):
        for bit in range(area):
            pair = measure.reshape(-1, 2, 2**bit)
            plus, minus = pair[:, 0].copy(), pair[:, 1].copy()
            pair[:, 0] = parallel * plus + antiparallel * minus
            pair[:, 1] = antiparallel * plus + parallel * minus
        measure *= internal
        measure /= measure.sum()
    return float(measure @ signs.mean((1, 2)))


def enumerate_width_two(beta):
    """At W=2 only the four bottom spins fluctuate."""
    partition, weighted = 0.0, 0.0
    for a, b, c, d in itertools.product((-1, 1), repeat=4):
        total = a + b + c + d
        weight = math.exp(beta * (a*b + a*c + b*d + c*d + total))
        partition += weight
        weighted += weight * total / 4
    return weighted / partition


def enumerate_single_live_plane(width, beta):
    """Scalar enumeration at height two, independent of the tensor transfer."""
    area = width * width
    total_weight = 0.0
    magnetized_weight = 0.0
    for spins in itertools.product((-1, 1), repeat=area):
        magnetization = sum(spins)
        bond_sum = 0
        for site in range(area):
            row, column = divmod(site, width)
            if column:
                bond_sum += spins[site] * spins[site - 1]
            if row:
                bond_sum += spins[site] * spins[site - width]
        weight = math.exp(beta * (bond_sum + magnetization))
        total_weight += weight
        magnetized_weight += magnetization * weight
    return magnetized_weight / (area * total_weight)


def summarize(path):
    groups = defaultdict(lambda: defaultdict(list))
    with path.open() as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            w, chain = int(row["width"]), int(row["chain"])
            groups[w][chain].append({k: int(v) for k, v in row.items()})
    for width, chains in sorted(groups.items()):
        assert set(chains) == {0, 1, 2, 3}
        assert len({len(rows) for rows in chains.values()}) == 1
        assert len({r["sweeps"] for rows in chains.values() for r in rows}) == 1
        assert all(sorted(r["batch"] for r in rows) == list(range(len(rows)))
                   for rows in chains.values())
        heights = {r.get("total_planes", width) for rows in chains.values() for r in rows}
        assert len(heights) == 1
        samples = sum(r["sweeps"] for rows in chains.values() for r in rows)
        chain_values = []
        batch_values = []
        for rows in chains.values():
            means = [r["contacts"] / (width**2 * r["sweeps"]) for r in rows]
            chain_values.append(statistics.mean(means))
            batch_values.extend(means)
        mean = statistics.mean(chain_values)
        chain_se = statistics.stdev(chain_values) / 2
        batch_se = statistics.stdev(batch_values) / math.sqrt(len(batch_values))
        error = max(chain_se, batch_se)
        geometry_factor = width**1.25
        spin = sum(r["spin_sum"] for rows in chains.values() for r in rows) / (width**2 * samples)
        hits = sum(r["hits"] for rows in chains.values() for r in rows) / samples
        result = dict(width=width, total_planes=heights.pop(), sweeps=samples, arm=mean, se=error,
                      scaled=geometry_factor * mean, scaled_se=geometry_factor * error,
                      hits=hits, spin=spin, chain_se=chain_se, batch_se=batch_se)
        yield result


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--sample", type=Path)
    opts = args.parse_args()
    beta = 0.221654626
    exacts = {w: exact_arm(w, beta) for w in (2, 3, 4)}
    assert math.isclose(exacts[2], enumerate_width_two(beta), rel_tol=1e-13)
    for w, value in exacts.items():
        print(f"transfer {w} {value:.12f} scaled={w**1.25 * value:.9f}")
    short_exact = exact_arm(4, beta, 2)
    assert math.isclose(short_exact, enumerate_single_live_plane(4, beta), rel_tol=5e-13)
    print(f"transfer width=4 total_planes=2 arm={short_exact:.12f}")
    if opts.sample:
        for result in summarize(opts.sample):
            print(" ".join(f"{k}={v:.9g}" for k,v in result.items()))
