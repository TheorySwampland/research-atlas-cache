"""Highest rational coefficient at v^2, checked against data through five loops.

X=log Y, Z=-log(1+Y) with Y=1/A. The two-angle lift of diagonal.md
is an extra proposal; the test compares every word, including mixed angles.
"""

import sys
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial
from functools import cache

sys.dont_write_bytecode = True
from check_tower import seed, split, cat, read_tail, times, mon, unit
from check_fifth_pair import common, total, xz
from forest import plus, mul, clean, shuffle


def binom(n, k):
    if n < 0:
        return (-1) ** k * comb(k - n - 1, k)
    return comb(n, k) if k <= n else 0


@cache
def marked(word, m):
    # Real completion with m copies of the B-dual at the cut of a word.
    # In X,Z this dual pairs only with X.
    out = defaultdict(Q)
    for i in range(len(word) + 1 - m):
        if word[i : i + m] == "X" * m:
            plus(out, 1, shuffle(word[:i], word[i + m :][::-1]))
    return clean(out)


@cache
def single(seq_mult, twospins, exponent, k):
    # [b^k] (1-b)^exponent times the marked time derivatives.
    sign = (-1) ** sum(seq_mult)
    d = sum(a + 1 for a in seq_mult)
    if not twospins:
        return Q(sign * (-1) ** k * binom(exponent - d, k))
    out = Q(0)
    for a, b in split(seq_mult):
        u = sum(j + 1 for j in a)
        v = d - u
        for i in range(k + 1):
            j = k - i
            out += Q(
                sign * (-1) ** k * binom(exponent - u, i) * binom(-v, j), 2 ** (v + j)
            )
    return out


@cache
def wordgroup(seq, l, r, twospins, exponent, extra):
    out = defaultdict(Q)
    for a, b in split(seq):
        for w, c in seed(a).items():
            src = "X" * l + w + "X" * r
            for k in range(extra, len(src)):
                v = single(b, twospins, exponent, k - extra)
                if v:
                    plus(out, v * c, marked(src, k))
    return clean(out)


@cache
def double(seq, ends):
    n = sum(ends) + sum(j + 1 for j in seq)
    out = defaultdict(Q)
    for a, b in split(seq):
        for d in range(0, n + 1, 2):
            for i in range(d + 1):
                v = wordgroup(a, ends[0], ends[2], False, 0, i)
                w = wordgroup(b, ends[1], ends[3], False, 0, d - i)
                plus(out, (-1) ** i * comb(d, i), mul(v, w))
    return clean(out)


def multiplier(order):
    # Polynomial in (1-b)^exponent. The Jacobian 1/(1+q/w^2) is dw/dc,
    # with c=1-b.  [c^(d-2j)] w^d w'=binom(d-j,j) q^j.
    result = defaultdict(lambda: defaultdict(Q))
    for i, j in product((0, 1), repeat=2):
        for a in range(1, order + 1) if i else [0]:
            for b in range(1, order + 1 - a) if j else [0]:
                ends = [(0, 2 * a - 1)] if a else []
                if b:
                    ends.append((1, 2 * b - 1))
                base = (
                    (-1) ** (i + j)
                    * (cat(1, a - 1) if a else 1)
                    * (cat(1, b - 1) if b else 1)
                )
                for k in range(order + 1 - a - b):
                    d = 2 - i - j - k
                    for h in range(order + 1 - a - b - k):
                        e = d - 2 * h
                        result[e][mon(1, q=a + b + k + h, X=k, ends=ends)] += (
                            base * binom(d - h, h) * Q(2**k, factorial(k))
                        )
    return {e: clean(poly) for e, poly in result.items()}


def spectral(bound):
    out = defaultdict(Q)

    def accumulate(l, L, x, coef, words):
        for w, c in mul(words, {"X" * x: Q(1)}).items():
            out[l, L, w] += coef * factorial(x) * c

    base = common(1, bound - 1)
    for e, poly in multiplier(bound - 1).items():
        for (order, _, L, x, ends, seq), coeff in times(base, poly, bound - 1).items():
            accumulate(order + 1, L, x, -coeff / 2, wordgroup(seq, *ends, True, e, 0))
    if bound >= 4:
        delta = {
            mon(2, ends=[(i, 1), (j + 2, 1)]): (-1) ** (i + j)
            for i, j in product((0, 1), repeat=2)
        }
        for (order, _, L, x, ends, seq), coeff in times(
            common(2, bound - 4), delta, bound - 4
        ).items():
            accumulate(order + 4, L, x, -coeff / 2, double(seq, ends))
    return clean(out)


def data(path, bound):
    @cache
    def row(s):
        out = defaultdict(Q)
        for (l, k, w), v in read_tail(path, s).items():
            if l > bound:
                continue
            for z, c in xz(tuple(1 - i for i in w)).items():
                out[l, k, z] += c * v
        return clean(out)

    @cache
    def lift(s, n):
        if n == 0:
            return row(s)
        out = defaultdict(Q)
        for (l, k, w), c in lift(s, n - 1).items():
            if k:
                out[l, k - 1, w] += c * k
            if l < bound:
                out[l + 1, k + 1, w] -= 2 * c
        return clean(out)

    result = defaultdict(Q)
    for depth in range(1, 2 * bound + 1):
        for i in range(depth):
            n = depth - 1 - i
            plus(
                result, Q((-1) ** n * comb(n + i, i), 2**depth), lift("l" * i + "R", n)
            )
            for j in range(depth - 1 - i):
                n = depth - 2 - i - j
                coeff = sum(
                    Q((-1) ** n * comb(i + m, i) * comb(j + n - m, j), 2 ** (1 + i + m))
                    for m in range(n + 1)
                )
                plus(result, coeff, lift("l" * i + "R" + "l" * j + "R", n))
    return clean(result)


def check(path, bound=5):
    ref = data(path, bound)
    print("projected", len(ref), flush=True)
    val = spectral(bound)
    print("predicted", len(val), flush=True)
    diff = total((1, ref), (-1, val))
    for depth in range(1, 2 * bound + 1):
        rows = [
            sum(k + len(w) + depth == 2 * l and i == l for l, k, w in ref)
            for i in range(1, bound + 1)
        ]
        bad = {
            key: v
            for key, v in diff.items()
            if 2 * key[0] - key[1] - len(key[2]) == depth
        }
        print(depth, rows, "residual", len(bad), list(bad.items())[:3], flush=True)
    print("single Z", sum(w.count("Z") == 1 for l, k, w in ref))
    assert not diff


if __name__ == "__main__":
    check(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 5)
