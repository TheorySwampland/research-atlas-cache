"""Exact 4-site ferromagnetic Ising quadratic comparison.

Run with uv run --with sympy --with numpy python -B four.py.
All arithmetic uses arbitrary precision integers.
"""

from collections import Counter
from functools import reduce
from itertools import combinations, permutations, product
from math import comb
from operator import mul

import numpy as np
from sympy.polys.domains import ZZ
from sympy.polys.rings import ring

EDGES = tuple(combinations(range(4), 2))
WIDTH = 10
RING, *X = ring("x0:6", ZZ)


def determinant(m):
    if len(m) == 1:
        return m[0, 0]
    return sum(
        (-1)**j * m[0, j] * determinant(np.delete(m[1:], j, axis=1))
        for j in range(len(m))
    )


def gram(features, weight):
    m = features.T @ (weight[:, None] * features)
    adj = np.empty_like(m)
    for i in range(len(m)):
        for j in range(i + 1):
            d = determinant(np.delete(np.delete(m, j, axis=0), i, axis=1))
            adj[i, j] = adj[j, i] = (-1)**(i + j) * d
    return m[0] @ adj[:, 0], adj


def product_ring(items):
    return reduce(mul, items, RING.one)


def translate(polynomial):
    a = np.zeros((WIDTH,) * 6, dtype=object)
    for key, value in polynomial.items():
        a[key] = int(value)
    shift = np.array([[comb(j, i) for j in range(WIDTH)] for i in range(WIDTH)], dtype=object)
    for _ in range(6):
        a = np.tensordot(shift, a, axes=(1, 5))
    return a


def coefficients():
    spin = np.array([(1,) + s for s in product((-1, 1), repeat=3)], dtype=object)
    pair = np.array([[s[i] * s[j] for i, j in EDGES] for s in spin], dtype=object)
    weight = np.array([product_ring(x for x, val in zip(X, row) if val == 1) for row in pair], dtype=object)
    z = sum(weight)
    dg, g = gram(spin, weight)
    dm, m = gram(np.column_stack((np.ones(len(spin), dtype=object), pair)), weight)
    # By symmetry it suffices to use a diagonal entry and pairs
    # sharing one or no vertices. Clear all denominators exactly.
    t = []
    for index in (0, 1, 5):
        i, j = EDGES[0]
        k, l = EDGES[index]
        p = z**2 * dm * (g[i, k] * g[j, l] + g[i, l] * g[j, k])
        p -= z * dg**2 * m[1, index + 1]
        if index == 0:
            p -= (dg**2 * dm * (X[0]**2 - 1)**2).exquo(8 * X[0]**2)
        p = p.exquo(product_ring(X)**3 * 2**16)
        t.append(translate(p))
    return t


def edge_permutations():
    for p in permutations(range(4)):
        yield tuple(EDGES.index(tuple(sorted((p[i], p[j])))) for i, j in EDGES)


def rank_if_psd(m):
    # Each positive pivot gives the Schur complement times the pivot.
    if not m:
        return 0
    a, *row = m[0]
    assert a >= 0
    if a == 0:
        assert not any(row)
        return rank_if_psd([r[1:] for r in m[1:]])
    return 1 + rank_if_psd([
        [a * y - r[0] * z for y, z in zip(r[1:], row)] for r in m[1:]
    ])


def main():
    if not __debug__:
        raise RuntimeError("Run without Python optimization to enable certificate checks.")
    p = coefficients()
    group = list(edge_permutations())
    values = {}
    for i in range(6):
        for j in range(i + 1):
            e = 0 if i == j else (2 if i + j == 5 else 1)
            col = (0, 1, 5)[e]
            perm = next(s for s in group if s[0] == i and s[col] == j)
            values[i, j] = values[j, i] = p[e].transpose(np.argsort(perm))
    seen = np.zeros((WIDTH,) * 6, dtype=bool)
    counts = Counter()
    for k in np.ndindex(seen.shape):
        if seen[k]:
            continue
        rank = rank_if_psd([[values[i, j][k] for j in range(6)] for i in range(6)])
        for perm in group:
            out = tuple(k[i] for i in perm)
            if not seen[out]:
                seen[out] = True
                counts[rank] += 1
    assert sum(counts.values()) == WIDTH**6
    assert [counts[i] for i in range(7)] == [
        334720, 223683, 36747, 181328, 3612, 22986, 196924
    ]
    print(sorted(counts.items()))


if __name__ == "__main__":
    main()
