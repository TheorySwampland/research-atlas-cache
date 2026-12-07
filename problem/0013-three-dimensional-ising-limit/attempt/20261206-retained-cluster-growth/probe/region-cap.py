"""Replay the bounded return-rank weight on the stored full-thermal seed partitions."""

from collections import defaultdict
import gzip
import json
from itertools import product
from math import comb, sqrt
from pathlib import Path
from statistics import mean


HERE = Path(__file__).resolve().parent


def four_trial_bound(mass, h, guaranteed):
    # The score and each preceding rejection must use different draws.
    n = len(mass)
    degree = 3
    elementary = [1., 0., 0., 0.]
    for acceptance in h:
        for j in range(degree, 0, -1):
            elementary[j] += (1-acceptance) * elementary[j-1]
    restored = 0.
    for value, acceptance in zip(mass, h, strict=True):
        leave_one = 1.
        factor = 1.
        for j in range(1, degree+1):
            leave_one = elementary[j] - (1-acceptance)*leave_one
            factor += leave_one/comb(n-1, j)
        restored += acceptance*(value-guaranteed)*factor
    return mean(mass) - guaranteed - restored/n


def estimates(graphs, cap):
    # Only the last column needs a self-normalized estimate on each geometry.
    values = []
    for guaranteed, draws in graphs:
        mass = [m for _, m in draws]
        h = [2.0 ** -max(0, rank - cap) for rank, _ in draws]
        weighted = mean(w*m for w, m in zip(h, mass, strict=True))
        values.append((mean(rank > cap for rank, _ in draws), mean(mass), mean(mass) - weighted,
                       four_trial_bound(mass, h, guaranteed), mean(mass) - weighted / mean(h)))
    tail, full, budget, four, loss_estimate = map(mean, zip(*values))
    return tail, budget / full, four / full, loss_estimate / full


def read_graphs(observable):
    fields = json.loads((HERE / "region-rank-result.json").read_text())["draw_fields"]
    rank_index, mass_index = fields.index("rank"), fields.index("seed_largest")
    filename = "region-rank-rows.jsonl.gz" if observable == "seed" else "physical-rank-rows.jsonl.gz"
    data = defaultdict(list)
    seen = set()
    with gzip.open(HERE / filename, "rt") as source:
        for row in map(json.loads, source):
            side, chain, sample, inner = (row[k] for k in ("side", "chain", "sample", "inner"))
            if observable == "seed":
                draws = [(v[rank_index], v[mass_index]) for v, _, _ in row["draws"]]
                guaranteed = max(row["seed_mass"])
            else:
                draws = [(rank, mass) for rank, mass, _, _ in row["draws"]]
                guaranteed = row["m0"]
            key = side, chain, sample, inner
            if key in seen or len(draws) != 128 or any(r < 0 or m < guaranteed for r, m in draws):
                raise ValueError(f"invalid rank samples for {key}")
            seen.add(key)
            data[side, chain].append((guaranteed, draws))
    if seen != set(product((64, 128, 256), range(4), range(2), range(2))):
        raise ValueError("incomplete four-chain common prefix")
    return data


def print_table(observable):
    data = read_graphs(observable)
    print(observable)
    print("side  cap  P(rank>cap)  removed-mass bound/full  four-trial bound/full  estimated loss/full")
    for side, cap in product((64, 128, 256), (0, 2, 4, 6)):
        by_chain = [data[side, c] for c in range(4)]
        full = estimates([g for chain in by_chain for g in chain], cap)
        drops = [estimates([g for j, chain in enumerate(by_chain) if j != skip for g in chain], cap)
                 for skip in range(4)]
        errors = [sqrt(.75 * sum((v - mean(column)) ** 2 for v in column)) for column in zip(*drops)]
        print(side, cap, *(f"{x:.6f} +/- {se:.6f}" for x, se in zip(full, errors, strict=True)))


if __name__ == "__main__":
    for observable in ("seed", "physical"):
        print_table(observable)
