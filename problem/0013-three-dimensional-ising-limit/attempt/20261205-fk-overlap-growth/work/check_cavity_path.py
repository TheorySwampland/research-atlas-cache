"""Exact path weights and their deletion change on a two-by-three Ising ladder."""

from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import prod


FULL = frozenset(range(6))
EDGES = {(0, 1): Q(3, 2), (1, 2): Q(2), (3, 4): Q(2), (4, 5): Q(4, 3),
         (0, 3): Q(2), (1, 4): Q(3, 2), (2, 5): Q(2)}  # exp(J)
WINDOW = (1, 0, 2, 1, 0, 3)
ZERO = (Q(1),) * 6  # exp(h)


@cache
def spin_rows(sites, field):
    rows = []
    for signs in product((-1, 1), repeat=len(sites)):
        spin = dict(zip(sorted(sites), signs))
        weight = prod(t**(spin[i]*spin[j]) for (i, j), t in EDGES.items() if i in sites and j in sites)
        weight *= prod(field[i]**spin[i] for i in sites)
        rows.append((spin, weight))
    return rows


def magnetization_ratio(sites, field, v):
    rows = spin_rows(sites, field)
    return Q(sum(w for s, w in rows if s[v] == 1), sum(w for s, w in rows if s[v] == -1))


def path_weights(sites):
    weights = {}

    def walk(path, remaining, field, weight):
        v = path[-1]
        weights[path] = weight * WINDOW[v]
        rest = remaining - {v}
        neighbors = sorted((j, EDGES[tuple(sorted((v, j)))]) for j in rest if tuple(sorted((v, j))) in EDGES)
        for index, (y, t) in enumerate(neighbors):
            next_field = list(field)
            for k, (z, coupling) in enumerate(neighbors):
                if k != index:
                    next_field[z] *= coupling if k < index else 1/coupling
            h = tuple(next_field)
            odds = magnetization_ratio(rest, h, y)
            transmission = (t*t - 1/(t*t)) / (t*t + 1/(t*t) + odds + 1/odds)
            walk(path + (y,), rest, h, weight * transmission)

    for start in sites:
        if WINDOW[start]:
            walk((start,), sites, ZERO, Q(WINDOW[start]))
    return weights


def variance(sites):
    rows = spin_rows(sites, ZERO)
    return Q(sum(w * sum(WINDOW[i]*s[i] for i in sites)**2 for s, w in rows), sum(w for _, w in rows))


if __name__ == "__main__":
    intact = path_weights(FULL)
    original = variance(FULL)
    assert original == sum(intact.values())
    strict_gain = False
    for mask in range(1 << len(FULL)):
        sites = frozenset(i for i in FULL if mask & (1 << i))
        residual = path_weights(sites)
        remaining = variance(sites)
        assert remaining == sum(residual.values())
        hit = sum(w for path, w in intact.items() if any(v not in sites for v in path))
        gain = sum(w * (1 - intact[path]/w) for path, w in residual.items() if w)
        positive_gain = sum(max(0, w - intact[path]) for path, w in residual.items())
        assert original - remaining == hit - gain
        assert original - remaining >= hit - positive_gain
        strict_gain |= positive_gain > 0
    assert strict_gain
    print("Verified exact path sums and residual-law compensation on all 64 subdomains; a surviving path gains weight.")
