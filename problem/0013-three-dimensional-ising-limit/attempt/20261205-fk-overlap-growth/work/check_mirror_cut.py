"""Verify the two-physical-current cut formula with rational Ising weights."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import prod


LEFT = frozenset({0, 1})
EDGES = ((0, 1), (2, 3), (0, 2), (1, 3))


def source(a, b):
    return (1 << a) ^ (1 << b)


def current_table(couplings):
    table = defaultdict(list)
    for state in product(range(3), repeat=4):
        weight, boundary, support = Q(1), 0, 0
        for i, ((a, b), t, count) in enumerate(zip(EDGES, couplings, state)):
            weight *= (1, (t + 1/t)/2 - 1, (t - 1/t)/2)[count]
            if count == 2:
                boundary ^= source(a, b)
            if count:
                support |= 1 << i
        if weight:
            table[boundary].append((support, weight))
    return table


def physical(sites, couplings, marks=()):
    allowed = sites | {i+2 for i in sites}
    if any(i not in allowed for i in marks):
        return Q(0)
    total = Q(0)
    for signs in product((-1, 1), repeat=len(allowed)):
        spin = dict(zip(sorted(allowed), signs))
        weight = prod(t**(spin[a]*spin[b]) for (a, b), t in zip(EDGES, couplings)
                      if a in allowed and b in allowed)
        total += weight * prod(spin[i] for i in marks)
    return total / 2**len(allowed)


def connected(sites, mask, a, b):
    allowed = sites | {x+2 for x in sites}
    if a not in allowed or b not in allowed:
        return False
    reached = {a}
    for _ in allowed:
        for i, (x, y) in enumerate(EDGES):
            if (mask >> i) & 1 and x in allowed and y in allowed and (x in reached or y in reached):
                reached.update((x, y))
    return b in reached


def check(seam):
    couplings = (Q(2), Q(2), *seam)  # exp(J) on the two inner edges and the two seams
    native = current_table(couplings)
    z = physical(LEFT, couplings)
    assert z == sum(w for _, w in native[0])
    nontrivial_cut = False
    for a, b in combinations_with_replacement(sorted(LEFT), 2):
        roots = {LEFT: Q(9, 16) if a == b else Q(15, 16)}
        if a == b:
            roots[frozenset({a})] = Q(1)
        for c, d in product(sorted(LEFT), repeat=2):
            base = physical(LEFT, couplings, (c, d+2)) / z
            predicted = Q(0)
            for root, weight in roots.items():
                inside = LEFT - root
                zi = physical(inside, couplings)
                residual = physical(inside, couplings, (c, d+2)) / zi
                predicted += weight * zi / (z * prod(seam[u] for u in root)) * (base - residual)
            received = Q(0)
            for first, w in native[source(a, b)]:
                root = LEFT if first & 3 else frozenset({a})
                if any(first & (1 << (u+2)) for u in root):
                    continue
                for second, v in native[source(c, d+2)]:
                    if not connected(LEFT - root, first | second, c, d+2):
                        received += w*v / prod(seam[u] for u in root)
                        nontrivial_cut |= c not in root and d not in root
            assert predicted == received / z**2
    assert nontrivial_cut


if __name__ == "__main__":
    check((Q(3, 2), Q(4, 3)))
    check((Q(3, 2), Q(1)))
    print("Verified the native two-current root-cut weight for 24 source choices, including surviving endpoints.")
