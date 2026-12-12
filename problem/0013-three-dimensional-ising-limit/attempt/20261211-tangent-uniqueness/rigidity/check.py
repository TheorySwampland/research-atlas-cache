"""Exact spin and FK checks for pair.md, quadratic.md, polynomial.md.

An edge (i,j,v) has v=exp(2J).  Its spin weight is v for agreement
and one for disagreement.  A common normalization cancels in the tests.
The finite enumerations do not check the uniform or infinite-volume bounds.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial, prod


def components(n, edges):
    groups = [1 << i for i in range(n)]
    for i, j, _ in edges:
        merged = groups[i] | groups[j]
        for k in range(n):
            if merged & (1 << k):
                groups[k] = merged
    return tuple(sorted(set(groups)))


def fk(n, edges, labels=None):
    # With two replica domains, an inter-domain edge contributes v.
    internal = []
    factor = 1
    for i, j, v in edges:
        if labels is not None and labels[i] != labels[j]:
            factor *= v
        else:
            internal.append((i, j, v if labels is None else v * v))
    for bits in product((0, 1), repeat=len(internal)):
        open_edges = [e for e, yes in zip(internal, bits) if yes]
        blocks = components(n, open_edges)
        weight = factor * (1 << len(blocks)) * prod(v - 1 for _, _, v in open_edges)
        yield blocks, weight


def inside(block, i):
    return bool(block & (1 << i))


def quadratic(B, x):
    return sum(v * x[i] * x[j] for (i, j), v in B.items())


def check(n, edges):
    sites = tuple(range(n))
    configs = list(product((-1, 1), repeat=n))
    spin = {
        x: prod(v for i, j, v in edges if x[i] == x[j]) for x in configs
    }
    total = sum(spin.values())

    def moment(*idx):
        return Fraction(sum(w * prod(x[i] for i in idx) for x, w in spin.items()), total)

    def variance(values):
        mean = Fraction(sum(spin[x] * values[x] for x in configs), total)
        return Fraction(sum(spin[x] * values[x] ** 2 for x in configs), total) - mean**2

    # Exact probabilities of specified, mutually disjoint, complete clusters.
    one = list(fk(n, edges))
    assert sum(w for _, w in one) == total
    joint = defaultdict(int)
    for blocks, weight in one:
        for size in range(1, len(blocks) + 1):
            for sub in combinations(blocks, size):
                joint[sub] += weight
    for sub, weight in joint.items():
        assert weight * total ** (len(sub) - 1) >= prod(joint[b,] for b in sub)

    # Direct Walsh coefficients of each homogeneous polynomial, including
    # lower-degree spin terms which cannot contribute to the top level.
    for degree in range(2, min(n, 4) + 1):
        coeff = {
            idx: sum((i + 1) ** 3 for i in idx) % 11 - 5
            for idx in combinations(sites, degree)
        }
        values = {
            x: sum(w * prod(x[i] for i in idx) for idx, w in coeff.items())
            + 3 * prod(x[: degree - 1])
            for x in configs
        }
        captured = 0
        for blocks, weight in one:
            for subset in combinations(blocks, degree):
                direct = 0
                for signs in product((-1, 1), repeat=len(blocks)):
                    x = tuple(
                        next(s for c, s in zip(blocks, signs) if inside(c, i))
                        for i in sites
                    )
                    direct += values[x] * prod(s for c, s in zip(blocks, signs) if c in subset)
                direct = Fraction(direct, 2 ** len(blocks))
                # The symmetric kernel on ordered sites has entry coeff/m!.
                summed = sum(
                    Fraction(coeff[idx], factorial(degree))
                    for labels in permutations(sites, degree)
                    if all(inside(c, i) for c, i in zip(subset, labels))
                    for idx in [tuple(sorted(labels))]
                )
                assert direct == factorial(degree) * summed
                captured += weight * direct**2
        assert variance(values) >= captured / total

    # Mixed Y,Z FK records.  An ordered pair of sites may be coincident.
    B = {(i, j): (i + j + 3 * i * j) % 7 - 3 for i in sites for j in sites}
    qv = {x: quadratic(B, x) for x in configs}
    record_total = bilinear = 0
    record = defaultdict(int)
    for labels in product((0, 1), repeat=n):
        for blocks, weight in fk(n, edges, labels):
            record_total += weight
            Y = [c for c in blocks if labels[(c & -c).bit_length() - 1]]
            Z = [c for c in blocks if c not in Y]
            for C in Y:
                for D in Z:
                    ys = [i for i in sites if inside(C, i)]
                    zs = [i for i in sites if inside(D, i)]
                    bilinear += weight * sum(B[i, j] for i in ys for j in zs) ** 2
                    for idx in product(ys, ys, zs, zs):
                        record[idx] += weight
    assert record_total == total**2
    assert variance(qv) == Fraction(8 * bilinear, record_total)
    G = {(i, j): moment(i, j) for i in sites for j in sites}
    for a, b, x, y in product(sites, repeat=4):
        gap = (
            moment(a, b, x, y) + G[a, b] * G[x, y]
            - G[a, x] * G[b, y] - G[a, y] * G[b, x]
        )
        assert gap == Fraction(8 * record[a, b, x, y], record_total)
    print(f"Passed {n} sites, {len(edges)} edges, {len(joint)} cluster families")


if __name__ == "__main__":
    check(3, [(0, 1, 2), (1, 2, 3), (2, 0, 4)])
    check(4, [(0, 1, 2), (1, 2, 3), (2, 3, 2), (3, 0, 5), (0, 2, 4)])
    check(5, [(0, 1, 3), (1, 2, 2), (2, 3, 4), (3, 4, 2), (4, 0, 3), (2, 4, 5)])
