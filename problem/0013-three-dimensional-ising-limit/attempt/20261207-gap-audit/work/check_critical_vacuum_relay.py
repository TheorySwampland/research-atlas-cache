"""Exact finite-graph checks for free-core and wired-core source connections."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product

from check_vacuum_relay import corridor_probability, parity_weights, root


@lru_cache(None)
def vacuum(edges):
    states = parity_weights(edges, (3, 2))
    return states[0], sum(states[0].values())


def vertices(mask):
    return [i for i in range(mask.bit_length()) if (mask >> i) & 1]


def measure(edges, u_mask, v_mask):
    if not (u_mask and v_mask):
        return Fraction(0)
    if u_mask & v_mask:
        return Fraction(1)
    weights, partition = vacuum(edges)
    starts = vertices(u_mask)
    joined = sum(
        w1 * w2 for s1, w1 in weights.items() for s2, w2 in weights.items()
        if any(root(edges, u, s1 | s2) & v_mask for u in starts)
    )
    return Fraction(joined, partition**2)


def wired(edges, u_mask, v_mask):
    if not (u_mask and v_mask) or u_mask & v_mask:
        return Fraction(bool(u_mask & v_mask))
    def identify(i):
        if (u_mask >> i) & 1:
            return 0
        if (v_mask >> i) & 1:
            return 1
        return i + 2
    image = [(identify(i), identify(j)) for i, j in edges]
    reduced = tuple((i, j) for i, j in image if i != j)
    return measure(reduced, 1, 2)


def conditional_prices(edges, a_mask, b_mask, rho):
    ports = []
    common = []
    for i, j in edges:
        ij = (1 << i) | (1 << j)
        outside = ij & ~(a_mask | b_mask)
        if outside == ij:
            common.append((i, j))
        elif outside:
            ports.append((int(bool(ij & b_mask)), outside))
    common = tuple(common)
    full = [0, 0]
    for side, port in ports:
        full[side] |= port
    thinned = Fraction(0)
    for state in product((0, 1), repeat=len(ports)):
        selected = [0, 0]
        for bit, (side, port) in zip(state, ports):
            if bit:
                selected[side] |= port
        n = sum(state)
        thinned += rho**n * (1-rho)**(len(ports)-n) * measure(common, *selected)
    return rho**2 * measure(common, *full), thinned, wired(common, *full)


def run(edges):
    source = parity_weights(edges, (3, 2))
    reports = defaultdict(lambda: [0, 0])
    for red, red_weight in source[3].items():
        a_mask = root(edges, 0, red)
        for blue, blue_weight in source[12].items():
            b_mask = root(edges, 2, blue)
            if a_mask & b_mask:
                continue
            weights = reports[a_mask, b_mask]
            mass = red_weight * blue_weight
            weights[0] += mass
            if root(edges, 0, red | blue) & b_mask:
                weights[1] += mass
    rho = Fraction(1, 13)  # 1 - sech(log(3/2))
    stronger = 0
    for (a_mask, b_mask), (total, connected) in reports.items():
        price = Fraction(connected, total)
        free, thinned, upper = conditional_prices(edges, a_mask, b_mask, rho)
        assert free <= thinned <= price <= upper
        bernoulli = corridor_probability(edges, a_mask, b_mask, rho)
        stronger += thinned > bernoulli
        if (a_mask, b_mask) == (3, 12):
            dimer = (bernoulli, free, thinned, price, upper)
    print(len(edges), len(reports), stronger, *(str(p) for p in dimer), sep='\t')


if __name__ == '__main__':
    print("edges\tdisjoint_reports\tstrict_improvements\tdimer_bernoulli"
          "\tdimer_free\tdimer_thinned\tdimer_actual\tdimer_wired")
    dimers = [(0, 1), (2, 3)]
    run(dimers + [(1, 4), (2, 5), (4, 6), (6, 5), (4, 5)])
    run(dimers + [(0, 4), (1, 6), (2, 5), (3, 7),
                  (4, 5), (5, 7), (7, 6), (6, 4)])
