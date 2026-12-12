"""Exact rational checks for color.md and fifth.md. Use uv run --no-project python -B color.py."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import prod


def subsets(mask):
    sub = mask
    while True:
        yield sub
        if sub == 0:
            return
        sub = (sub - 1) & mask


def high_temperature(edges):
    coeff = {0: Q(1)}
    for i, j, t in edges:
        next_coeff = defaultdict(Q)
        for mask, weight in coeff.items():
            next_coeff[mask] += weight
            next_coeff[mask ^ (1 << i) ^ (1 << j)] += weight * t
        coeff = next_coeff
    return coeff


def support_graphs(n, edges):
    """Sum internal multiplicities with prescribed support and parity, in cosh(J)^2 units."""
    terms = defaultdict(Q)
    for states in product((0, 1, 2), repeat=len(edges)):
        blocks = [1 << i for i in range(n)]
        boundary = 0
        mass = Q(1)
        for state, (i, j, t) in zip(states, edges):
            mass *= (1 - t * t, 2 * t, 2 * t * t)[state]
            if state:
                left, right = blocks[i], blocks[j]
                blocks = [left | right if c in (left, right) else c for c in blocks]
            if state == 1:
                boundary ^= (1 << i) ^ (1 << j)
        terms[tuple(blocks), boundary] += mass / 2 ** (n - len(set(blocks)))
    return terms


def check(n, edges, v):
    """Vertex zero is o. A missing ghost coupling is outside B."""
    sites = sorted(v)
    support = sum(1 << i for i in sites)
    node = {i: 1 << i for i in sites}
    plain = high_temperature(edges)
    ghost = high_temperature(edges + [(i, n, v[i]) for i in sites])
    graph_mass = support_graphs(n, edges)
    transmission = {i: v[i] * Q(i + 1, i + 2) for i in sites}
    color_moment = defaultdict(Q)
    color_mark = defaultdict(Q)
    color_pairs = 0
    positivity_checks = 0
    weight = {i: Q(i + 3, 3 * i + 5) for i in sites}
    max_amp = max(weight[i] / v[i] for i in sites)
    epsilon = 1 / (Q(12288) * (1 + max_amp**2))
    fifth = defaultdict(Q)
    fifth_abs = defaultdict(Q)
    for signs in product((-1, 1), repeat=len(sites)):
        spin = dict(zip(sites, signs))
        x = sum(weight[i] * spin[i] for i in sites)
        polynomial = Q(0)
        majorant = Q(0)
        for u in (Q(2, 3), Q(-2, 3)):
            z = x + u
            polynomial += (z - epsilon * z**3 + 256 * epsilon**2 * z**5) / 2
            majorant += (z + epsilon * z**3 + 256 * epsilon**2 * z**5) / 2
        for a in subsets(support):
            factor = Q(prod(spin[i] for i in sites if a & node[i]), 2 ** len(sites))
            fifth[a] += polynomial * factor
            fifth_abs[a] += majorant * factor

    @cache
    def parity(blocks, mask):
        return not any((c & mask).bit_count() % 2 for c in set(blocks))

    @cache
    def multiplier(d, par):
        return prod(par[i] for i in sites if node[i] & d)

    v_tuple = tuple(v.get(i, Q(0)) for i in range(n))
    t_tuple = tuple(transmission.get(i, Q(0)) for i in range(n))
    signed_total = defaultdict(Q)
    hit = defaultdict(Q)
    for (blocks, boundary), mass in graph_mass.items():
        d = boundary ^ 1
        if d & ~support:
            continue
        assert blocks[0] & support
        for a in subsets(support):
            tested = a ^ (a.bit_count() % 2)
            if parity(blocks, tested):
                factor = mass * multiplier(d ^ a, v_tuple) * multiplier(a, t_tuple)
                if a.bit_count() % 2:
                    color_mark[a] += factor
                else:
                    color_moment[a] += factor
            color_pairs += 1
        for y in [0] + sites:
            response = Q(0)
            major = Q(0)
            for a in subsets(support):
                if not parity(blocks, a ^ (1 << y)):
                    continue
                term = mass * multiplier(d ^ a, v_tuple)
                response += fifth[a] * term
                major += fifth_abs[a] * term
            assert 0 <= major <= 3 * response and response <= major
            positivity_checks += 1
            signed_total[y] += response
            for i in sites:
                if blocks[0] == blocks[i]:
                    hit[y, i] += response

    for a in subsets(support):
        scale = multiplier(a, t_tuple)
        if a.bit_count() % 2:
            assert color_mark[a] == scale * plain[a ^ 1] * ghost[0]
        else:
            assert color_moment[a] == scale * plain[a] * ghost[1 | (1 << n)]
    for y in [0] + sites:
        numerator = sum(fifth[a] * plain[a ^ (1 << y)] for a in subsets(support))
        assert signed_total[y] == numerator * ghost[1 ^ (1 << y)]
        if y:
            assert hit[0, y] == hit[y, y]
            assert hit[0, y] <= signed_total[y]
            assert hit[0, y] >= numerator * (3 * plain[1 | (1 << y)] - 2 * ghost[1 | (1 << y)])
    return color_pairs, positivity_checks


if __name__ == "__main__":
    checks = []
    for size, pairs in (
        (2, [(0, 1)]),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (1, 4), (0, 3)]),
    ):
        couplings = [(i, j, Q(index + 1, index + 4)) for index, (i, j) in enumerate(pairs)]
        for soft in (False, True):
            for cutoff in range(1, size):
                profile = {i: Q(i, i + 3) if soft else Q(1) for i in range(cutoff, size)}
                checks.append(check(size, couplings, profile))
    print("Exact color and fifth-degree checks", *(sum(v) for v in zip(*checks)))
