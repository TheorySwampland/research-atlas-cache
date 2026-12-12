"""Exact fifth-layer comparison with pre-duality symbols.

The spectral side uses only the Mellin endpoint rules and the four-leg sum.
No measured terminal words are used until the final comparison.
"""

import sys
from collections import defaultdict
from functools import cache
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

sys.dont_write_bytecode = True
from forest import clean, plus, shuffle, mul
from check_tower import (
    seed,
    split,
    combined,
    log_prefactor,
    times,
    mon,
    unit,
    exponential,
    cat,
)
from check_data import read_tail


def total(*terms):
    d = defaultdict(Q)
    for scale, part in terms:
        plus(d, scale, part)
    return clean(d)


@cache
def dualE(m, seq, word):
    # E_m=exp(Theta((m-a)^(-1))), with a(X)=-1, a(Z)=1.
    t = sum(j + 1 for j in seq)
    k = len(word)
    if not t:
        return Q(k == 0)
    return Q((-1) ** word.count("X") * comb(t + k - 1, k), m ** (t + k))


@cache
def plus_marker(word):
    j = word.find("Z")
    if j < 0:
        return 0
    return (-1) ** word[j + 1 :].count("X") * comb(len(word) - 1, j)


@cache
def marker(name, seq, w):
    if name == "Y":
        return Q(not seq and not w)
    if name == "b":
        return dualE(1, seq, w)
    if name == "r":
        return (
            -sum(
                dualE(1, a, w[:j]) * dualE(2, b, w[j:])
                for a, b in split(seq)
                for j in range(len(w) + 1)
            )
            / 8
        )
    if name == "s":
        other = sum(
            plus_marker(v[:j]) * dualE(2, seq, v[j:])
            for v in (w, w[::-1])
            for j in range(len(w) + 1)
        )
        return -dualE(1, seq, w) / 2 - other / 8
    raise ValueError(name)


@cache
def onepair(name, depth, ends, seq):
    # d=depth-1 accounts for ordinary times consumed by the marker + cut length.
    d = depth - 1
    out = defaultdict(Q)
    for a, b in split(seq):
        k = d - sum(j + 1 for j in b)
        if k < 0:
            continue
        for w, v in seed(a).items():
            src = "X" * ends[0] + w + "X" * ends[1]
            for i in range(len(src) - k + 1):
                f = marker(name, b, src[i : i + k])
                if f:
                    plus(out, f * v, shuffle(src[:i], src[i + k :][::-1]))
    return clean(out)


def common(n, bound):
    return exponential(
        n, {w: v for w, v in log_prefactor(n, bound).items() if not w[1]}, bound
    )


def operators(bound):
    q = {mon(1, q=1): Q(1)}
    lam = {mon(1, q=1, X=1): Q(2)}
    L, R = (
        {
            mon(1, q=m, ends=((i, 2 * m - 1),)): cat(1, m - 1)
            for m in range(1, bound + 1)
        }
        for i in range(2)
    )
    add = total((1, L), (1, R))
    p = total((1, add), (-1, lam))

    def prod(*args):
        res = {unit(1): Q(1)}
        for a in args:
            res = times(res, a, bound)
        return res

    W = total((2, prod(L, L)), (2, prod(R, R)), (-1, prod(p, p)), (-4, q))

    def divided(k):
        return {m: c / factorial(k) for m, c in prod(*([lam] * k)).items()}

    def nu(j):
        return total(
            (1, divided(3 + j)),
            (-1, prod(add, divided(2 + j))),
            (1, prod(L, R, divided(1 + j))),
        )

    return {
        "N": nu(0),
        "J": total((1, prod(p, nu(0))), (4, prod(q, nu(-1))), (-2, nu(1))),
        "W": W,
    }


def spectrum(bound=5, depth=5):
    """Return the v^2 rational A^2, A coefficients modulo pure logarithms."""

    def grade(data, d):
        return {
            key: c for key, c in data.items() if 2 * key[0] - key[1] - len(key[2]) == d
        }

    def diff(name, v):
        out = defaultdict(Q)
        for (l, L, w), c in v.items():
            if name == "D":
                if L:
                    out[l, L - 1, w] += L * c
                if l < bound:
                    out[l + 1, L + 1, w] -= 2 * c
            elif name == "E":
                if w:
                    out[l, L, w[:-1]] += c * (1 if w[-1] == "X" else -1)
                if l < bound:
                    plus2(out, l + 1, L, -2 * c, shuffle(w, "X"))
            elif name == "C":
                if w.endswith("Z"):
                    out[l, L, w[:-1]] += c / 2
            elif name == "q":
                if l < bound:
                    out[l + 1, L, w] += c
            else:
                raise ValueError(name)
        return clean(out)

    def plus2(target, d, k, c, words):
        for w, b in words.items():
            target[d, k, w] += c * b

    core = common(1, bound - 1)
    insert = operators(bound - 1)

    def single(name, levels, extra=None):
        kernels = core if extra is None else times(core, insert[extra], bound - 1)
        out = defaultdict(Q)
        for (d, h, k, x, e, seq), v in kernels.items():
            for j in levels:
                words = onepair(name, j, e, seq)
                plus2(out, d + 1, k, v * factorial(x), mul(words, {"X" * x: Q(1)}))
        return clean(out)

    def two():
        if bound < 4:
            return {}
        b = bound - 4
        delta = {
            mon(2, ends=[(i, 1), (j + 2, 1)]): (-1) ** (i + j)
            for i, j in product((0, 1), repeat=2)
        }
        out = defaultdict(Q)
        for (d, h, k, x, e, seq), v in times(common(2, b), delta, b).items():
            words = combined(2, e, seq)
            plus2(out, d + 4, k, v * factorial(x), mul(words, {"X" * x: Q(1)}))
        return clean(out)

    def square(r, s):
        # (A*d_A-lambda)^2 evaluated in the two highest Laurent powers.
        def once(u, v):
            return (
                total((2, u), (1, diff("E", u))),
                total((1, v), (1, diff("E", v)), (2, diff("C", u))),
            )

        return once(*once(r, s))

    R = single("r", range(max(1, depth - 2), depth + 1))
    S = single("s", range(max(1, depth - 2), depth + 1))
    b = single("b", range(max(1, depth - 1), depth + 1))
    r, s = square(R, S)
    for name, src in (("r", R), ("s", S)):
        corr = total((2, diff("q", src)), (-1, single(name, [depth - 2], "W")))
        if name == "r":
            r = total((1, r), (1, corr))
        else:
            s = total((1, s), (1, corr))
    s = total((1, s), (Q(1, 2), b), (1, diff("D", b)))
    M = two()
    N = single("Y", [1], "N")
    J = single("Y", [1], "J")
    V = total((1, M), (1, N))
    if depth == 5:
        S2 = total(
            (1, diff("D", M)),
            (Q(5, 4), diff("D", N)),
            (-Q(1, 4), diff("E", N)),
            (Q(1, 4), J),
        )
        S1 = total((4, S2), (-1, diff("D", V)), (-1, diff("C", V)))
    elif depth == 4:
        S2 = total((-Q(1, 2), V))
        S1 = total((-2, V))
    else:
        assert depth == 3
        S2 = S1 = {}
    return (grade(total((1, r), (1, S2)), depth), grade(total((1, s), (1, S1)), depth))


@cache
def xz(w):
    if not w:
        return {"": 1}
    return {v + t: c for v, c in xz(w[:-1]).items() for t in ("ZX" if w[-1] else "Z")}


def projected(path, depth):
    @cache
    def row(s):
        out = defaultdict(Q)
        for (l, k, w), v in read_tail(path, s).items():
            for z, c in xz(w).items():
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
            if l < 5:
                out[l + 1, k + 1, w] -= 2 * c
        return clean(out)

    r, s = defaultdict(Q), defaultdict(Q)
    for i in range(depth):
        n = depth - 1 - i
        plus(r, Q((-1) ** n * comb(n + i, i), 2**depth), lift("l" * i + "R", n))
        for j in range(depth - 1 - i):
            n = depth - 2 - i - j
            coeff = sum(
                Q((-1) ** n * comb(i + m, i) * comb(j + n - m, j), 2 ** (1 + i + m))
                for m in range(n + 1)
            )
            for a, b, t, f in (("R", "R", r, 1), ("R", "y", s, 2), ("y", "R", s, 2)):
                plus(t, coeff * f, lift("l" * i + a + "l" * j + b, n))
    return clean(r), clean(s)


def check(path):
    for depth in (3, 4, 5):
        ref = projected(path, depth)
        val = spectrum(5, depth)
        for power, (measured, prediction) in zip((2, 1), zip(ref, val)):
            diff = total((1, measured), (-1, prediction))
            residual = {w: c for w, c in diff.items() if "Z" in w[2]}
            print(
                depth,
                power,
                [sum(l == i and "Z" in w for l, k, w in measured) for i in range(1, 6)],
                "residual",
                len(residual),
                flush=True,
            )
            assert not residual, (depth, power, list(residual.items())[:12])


if __name__ == "__main__":
    check(sys.argv[1])
