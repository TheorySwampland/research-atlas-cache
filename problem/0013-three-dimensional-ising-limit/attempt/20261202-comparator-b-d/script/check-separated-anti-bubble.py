"""Exact spin-sum check of (1) with denominator relaxed by Cauchy--Schwarz."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random

rng = Random(183)
for trial in range(40):
    n = 6
    es = [(i, (i + 1) % n, rng.randint(2, 5)) for i in range(n)]
    es.append((1, 4, rng.randint(2, 5)))
    law = [(s, prod(k for i, j, k in es if s[i] == s[j]))
           for s in product((-1, 1), repeat=n)]
    z = sum(v for _, v in law)
    def ave(fn):
        return Q(sum(v * fn(s) for s, v in law), z)
    if trial % 2:
        f = [[rng.randint(1, 4) if x == i else 0 for x in range(n)]
             for i in range(4)]
    else:
        f = [[rng.randint(0, 4) + (x == i) for x in range(n)]
             for i in range(4)]
    w = [rng.randint(0, 4) for _ in range(n)]
    def m(i, s):
        return sum(t * v for t, v in zip(f[i], s))
    g = [[ave(lambda s: s[x] * s[y]) for y in range(n)] for x in range(n)]
    legs = [[ave(lambda s: s[x] * m(i, s)) for x in range(n)] for i in range(4)]
    def v(i, j):
        return ave(lambda s: m(i, s) * m(j, s))
    def p(i, j, x, y):
        return legs[i][x] * legs[j][y] + legs[i][y] * legs[j][x]
    d = -ave(lambda s: prod(m(i, s) for i in range(4)))
    denom = Q(0)
    for i, j, k, l in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        d += v(i, j) * v(k, l)
        denom += sum(w[x] * w[y] * g[x][y]**2 * p(i, j, x, y) * p(k, l, x, y)
                     for x in range(n) for y in range(n))
    num = 4 * sum(w[x] * prod(legs[i][x] for i in range(4)) for x in range(n))**2
    assert 3 * denom * d >= num
print("40 exact mixed-source anti-bubble tests passed.")
