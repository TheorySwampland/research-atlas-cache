"""Exact bounded checks of the implications, independently of floating point search."""

from fractions import Fraction as Q
from itertools import combinations
from math import prod
from random import Random


def inverse(matrix):
    n = len(matrix)
    a = [r[:] + [Q(i == j) for j in range(n)] for i, r in enumerate(matrix)]
    for j in range(n):
        a[j] = [x / a[j][j] for x in a[j]]
        for i in range(n):
            if i != j:
                c = a[i][j]
                a[i] = [x - c * y for x, y in zip(a[i], a[j])]
    return [r[n:] for r in a]


def character(s, subset):
    return (-1) ** ((s & subset).bit_count())


def moments(n, bonds):
    w = [
        prod(a + b * character(s, (1 << i) | (1 << j)) for i, j, a, b in bonds)
        for s in range(1 << n)
    ]
    return [Q(sum(x * character(s, k) for s, x in enumerate(w)), sum(w)) for k in range(1 << n)]


def check(n, bonds):
    m = moments(n, bonds)
    idx = [1 << i for i in range(n)]
    marginal_count = 0
    rho_count = 0
    triple_count = 0
    for order in range(2, n + 1):
        for group in combinations(idx, order):
            d = inverse([[m[a ^ b] for a in group] for b in group])
            assert all(d[i][j] <= 0 for i in range(order) for j in range(i))
            marginal_count += 1
            if order < 3:
                continue
            coefs = {}
            for a, b, c in combinations(group, 3):
                key = a ^ b ^ c
                coef = [sum(r[j] * m[x ^ key] for j, x in enumerate(group)) for r in d]
                coefs[key] = coef
                for i, site in enumerate(group):
                    assert coef[i] <= (m[site ^ key] if site & key else 0)
                    rho_count += 1
            for a, b in combinations(coefs, 2):
                assert m[a ^ b] >= sum(v * m[b ^ x] for v, x in zip(coefs[a], group))
                triple_count += 1
    return marginal_count, rho_count, triple_count


def parallel_paths():
    for k in range(1, 6):
        n = k + 2
        edges = []
        g = Q(0)
        pieces = []
        for i in range(2, n):
            edges.extend([(0, i, 4, 1), (1, i, 2 * i, 1)])
            r = Q(1, 8 * i)
            pieces.append(r)
            g = (g + r) / (1 + g * r)
        m = moments(n, edges)
        assert m[3] == g
        f = sum(r / (1 + r**2 - 2 * g * r) for r in pieces)
        d = inverse([[m[(1 << i) ^ (1 << j)] for i in range(n)] for j in range(n)])
        assert -d[0][1] == g / (1 - g**2) - f
        assert (d[0][1] < 0) == (k >= 3)


if __name__ == '__main__':
    parallel_paths()
    rng = Random(1326)
    counter = [0, 0, 0]
    for size in (4, 5, 6, 7):
        for _ in range(3):
            edges = [(i, j, 6, rng.randrange(5)) for i, j in combinations(range(size), 2)]
            counter = [a + b for a, b in zip(counter, check(size, edges))]
    print("5 parallel tests, other counts", counter)
