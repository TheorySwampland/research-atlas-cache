"""Expand the independent double-scaling formula in gas.md, then compare tails.

Arguments: the old unit's work directory and optionally a maximum loop (1..5).
All operations are rational. No input letters are used by amplitude().
"""

import sys
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, factorial

sys.dont_write_bytecode = True
from check_data import read_tail
from forest import shuffle, mul, clean, plus


def split(p):
    # Distinct labels on the differentiated factors retain binomial multiplicities.
    for mask in range(1 << len(p)):
        yield (
            tuple(a for i, a in enumerate(p) if (mask >> i) & 1),
            tuple(a for i, a in enumerate(p) if not (mask >> i) & 1),
        )


@cache
def seed(sequence):
    # P=(Q-X)/2, d_j P = P X^j P + (X^(j+1)P + P X^(j+1))/2.
    if not sequence:
        return {"Z": Q(1)}
    j, rest = sequence[0], sequence[1:]
    out = defaultdict(Q)
    for w, c in seed(rest).items():
        out["X" * (j + 1) + w] += c / 2
        out[w + "X" * (j + 1)] += c / 2
    for a, b in split(rest):
        for r, c in seed(a).items():
            for t, d in seed(b).items():
                out[r + "X" * j + t] += c * d
    return clean(out)


@cache
def complete(w):
    out = defaultdict(int)
    for j in range(len(w) + 1):
        plus(out, 1, shuffle(w[:j], w[j:][::-1]))
    return clean(out)


@cache
def factor(a, b, sequence):
    out = defaultdict(Q)
    for w, c in seed(sequence).items():
        plus(out, c, complete("X" * a + w + "X" * b))
    return clean(out)


@cache
def combined(n, ends, seq):
    if n == 1:
        return factor(*ends, seq)
    out = defaultdict(Q)
    for a, b in split(seq):
        plus(out, 1, mul(factor(ends[0], ends[2], a), factor(ends[1], ends[3], b)))
    return clean(out)


@cache
def mapped(w):
    # X=B-U and Z=U.
    if not w:
        return {(): 1}
    out = {}
    for v, c in mapped(w[:-1]).items():
        if w[-1] == "Z":
            out[v + (0,)] = c
        else:
            out[v + (0,)] = -c
            out[v + (1,)] = c
    return out


# Key = (q order, h degree, L_v degree, X degree, endpoint powers, common derivatives).
def unit(n):
    return (0, 0, 0, 0, (0,) * (2 * n), ())


def mon(n, q=0, h=0, L=0, X=0, ends=(), seq=()):
    v = [0] * (2 * n)
    for i, p in ends:
        v[i] += p
    return (q, h, L, X, tuple(v), tuple(sorted(seq)))


def times(P, R, bound):
    out = defaultdict(Q)
    for (d, h, L, X, e, g), c in P.items():
        for (j, b, k, x, f, z), v in R.items():
            if d + j > bound:
                continue
            out[
                d + j,
                h + b,
                L + k,
                X + x,
                tuple(i + r for i, r in zip(e, f)),
                tuple(sorted(g + z)),
            ] += c * v
    return clean(out)


def exponential(n, expr, bound):
    out = defaultdict(Q, {unit(n): Q(1)})
    term = dict(out)
    for m in range(1, bound + 1):
        term = times(term, expr, bound)
        if not term:
            break
        plus(out, Q(1, factorial(m)), term)
    return clean(out)


def cat(i, j):
    # [x^(i+2j)] z(x)^i / g^(i+2j) by Lagrange inversion.
    return Q((-1) ** j * i * comb(i + 2 * j, j), i + 2 * j)


def log_prefactor(n, bound):
    expr = defaultdict(Q)
    for m in range(1, bound + 1):
        for i in range(2 * n):
            for j in range(bound - m + 1):
                expr[mon(n, m + j, ends=[(i, 2 * m + 2 * j)])] -= Q(n, m) * cat(
                    2 * m, j
                )
        for i, j in product(range(2 * n), repeat=2):
            sign = (Q(-3, 4) if i // n == j // n else Q(1, 4)) * Q((-1) ** (m + 1), m)
            for a in range(bound - m + 1):
                for b in range(bound - m - a + 1):
                    degree = m + a + b
                    c = cat(m, a) * cat(m, b)
                    expr[mon(n, degree, ends=[(i, m + 2 * a), (j, m + 2 * b)])] += (
                        sign * c
                    )
        for a in range(bound - m + 1):
            for b in range(bound - m - a + 1):
                c = cat(m, a) * cat(m, b)
                expr[mon(n, m + a + b, seq=(m + 2 * a - 1, m + 2 * b - 1))] += (
                    Q((-1) ** m, m) * c
                )
        # Trajectory, phase and vacuum normalization.
        c = cat(1, m - 1)
        expr[mon(n, m, L=1, seq=(2 * m - 2,))] += 2 * c
        expr[mon(n, m, h=1, seq=(2 * m - 2,))] -= c
        for i in range(2 * n):
            expr[mon(n, m, X=1, ends=[(i, 2 * m - 1)])] += c
            expr[mon(n, m, h=1, ends=[(i, 2 * m - 1)])] += c / 2
    expr[mon(n, 1, h=1, L=1)] += 1
    expr[mon(n, 1, h=1, X=1)] -= 1
    expr[mon(n, 1, h=2)] -= Q(1, 2)
    return clean(expr)


def moment(n, bound):
    if n == 0:
        return {unit(0): Q(1)}
    out = defaultdict(Q)
    if n == 1:
        for i, j, k in product(range(bound + 1), repeat=3):
            if i + j + k > bound:
                continue
            h = i + j + k + 1
            coef = Q((-1) ** h * (-2) ** k, factorial(h) * factorial(k))
            for a in range(bound - (h - 1) + 1) if i else [0]:
                for b in range(bound - (h - 1) - a + 1) if j else [0]:
                    val = coef * (cat(i, a) if i else 1) * (cat(j, b) if j else 1)
                    out[
                        mon(
                            n,
                            h - 1 + a + b,
                            h,
                            X=k,
                            ends=[(0, i + 2 * a), (1, j + 2 * b)],
                        )
                    ] += val
    else:
        assert n == 2 and bound <= 1
        # Signed Hankel determinant of the h moments to relative q^1.
        out[mon(2, h=4)] = -Q(1, 12)
        for i in range(4):
            out[mon(2, 1, h=5, ends=[(i, 1)])] += Q(1, 24)
        out[mon(2, 1, h=5, X=1)] -= Q(1, 12)
        delta = {
            mon(2, ends=[(i, 1), (j + 2, 1)]): (-1) ** (i + j)
            for i, j in product((0, 1), repeat=2)
        }
        out = times(out, delta, bound)
    return clean(out)


def amplitude(bound):
    out = defaultdict(lambda: defaultdict(Q))
    for n in range(3):
        b = bound - n * n
        if b < 0:
            continue
        kernel = times(moment(n, b), exponential(n, log_prefactor(n, b), b), b)
        for (d, h, L, X, ends, seq), val in kernel.items():
            loop = d + n * n
            if not h or loop > bound or (not n and seq):
                continue
            words = combined(n, ends, seq) if n else {"": Q(1)}
            coeff = Q(val * factorial(X) * factorial(h), factorial(n))
            for word, c in mul(words, {"X" * X: Q(1)}).items():
                assert len(word) + L + h == 2 * loop, (n, loop,h,L,X,word,seq,ends)
                plus(out[h, loop, L], coeff * c, mapped(word))
    return {
        h: {
            (loop, L, w): v
            for (r, loop, L), block in out.items()
            if r == h
            for w, v in block.items()
            if v
        }
        for h in range(1, 2 * bound + 1)
    }


def verify(path, bound):
    assert 1 <= bound <= 5
    values = amplitude(bound)
    for depth, projected in values.items():
        ref = {k: v for k, v in read_tail(path, "y" * depth).items() if k[0] <= bound}
        diff = defaultdict(Q, projected)
        plus(diff, -1, ref)
        bad = clean(diff)
        print(
            depth,
            [sum(l == loop for (l, _, _) in projected) for loop in range(1, bound + 1)],
            "residual",
            len(bad),
            flush=True,
        )
        assert not bad, (depth, len(bad), list(bad.items())[:6])


if __name__ == "__main__":
    verify(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 5)
