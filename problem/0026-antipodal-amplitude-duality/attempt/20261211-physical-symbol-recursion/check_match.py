"""Exact checks of the third-layer sewing. Pass the old work directory."""

import sys
from collections import defaultdict
from fractions import Fraction as F
from math import factorial
import sympy as s

sys.dont_write_bytecode = True
from check_third import check as suffix_constraints
from check_primitive import (
    xp,
    shuffle,
    upper,
    add,
    cut_flow,
    two_loop,
    three_loop,
    operators,
)


def linear():
    # In the order of (5), a fixed projected prefix is understood.
    wedge, pairs = suffix_constraints()
    i = s.eye(6)
    kron = s.kronecker_product
    pre = kron(i, pairs)
    columns = pre * s.Matrix.hstack(*(kron(wedge, i) * pre).nullspace())
    assert columns.cols == 15
    ell = i[0, :] + i[2, :] + i[4, :]
    t = i[0, :] - i[2, :]
    c = -i[4, :]
    r = i[0, :] + i[1, :] + i[3, :] + i[4, :]
    y = i[1, :]

    def read(a, b, d):
        return kron(d, b, a) * columns

    dual = (pairs.T * pairs).inv() * pairs.T

    def suffix(a, coeffs):
        return kron(a, s.Matrix([coeffs]) * dual) * columns

    four = (
        -4 * read(y, y, y)
        + 4 * read(ell, ell, r)
        + read(ell, ell, y)
        + suffix(ell, [-2, 4, 0, -4, 0, 4])
        + suffix(t, [2, 0, 0, -2, 0, 2])
        + suffix(c, [0, 0, 0, 2, 0, 2])
    )
    assert four == 4 * read(r, ell, r)
    print("identity (5) on 15 independent integrable suffixes")


def algebra():
    # D commutes with T,C. At depth two on Y, TC=CT and C*C=-D*C.
    d, t, c, y, b, q, yyy, iw = s.symbols("D T C Y b q dyyy IW")
    fx, fy = (c + d) * y, c * y
    gz, gx = (c + d - t) * y / 4, (c + d + t) * y / 4
    dlly = -(d**2) * y - d * c * y
    dllr = d**2 * y - b
    drlr = (
        -yyy
        + dllr
        + dlly / 4
        + d * (-fx / 2 + fy - gx + gz)
        + t * (fx - gx + gz) / 2
        + c * (gx + gz) / 2
    )
    left = -(d**2) * y / 8 - 3 * d * gz + dllr / 8 + drlr / 2
    e = t - c
    right = -5 * b / 8 + (-5 * d**2 / 8 + 3 * e * d / 4 - e**2 / 8) * y - yyy / 2
    assert s.expand(left - right).subs(c**2, -d * c).expand() == 0
    spectrum = (
        4 * (-5 * b / 32 - d**2 * y / 16)
        + 4 * e * 3 * d * y / 16
        - (e**2 + 2 * q) * y / 8
        + iw / 8
    )
    answer = -3 * d**2 * y / 4 + q * y / 2 - iw / 4
    assert s.expand(right.subs(yyy, answer) - spectrum) == 0
    print("elimination (7) and (10)-(12)")


# Keys give the coupling order, log(v) power and a word in U,B.


def filt(t):
    return {k: v for k, v in t.items() if v and 0 < k[0] <= 3}


def Y0():
    return {
        (l, k, w): c
        for l in (1, 2, 3)
        for (p, k, w), c in upper(l).items()
        if p == 1 and len(w) + k == 2 * l - 1
    }


def D(y):
    out = defaultdict(F)
    for (l, k, w), c in y.items():
        out[l + 1, k + 1, w] -= 2 * c
        if k:
            out[l, k - 1, w] += k * c
    return filt(out)


def T(y):
    out = defaultdict(F)
    for (l, k, w), c in y.items():
        if w:
            out[l, k, w[:-1]] += c * F(2 * w[-1] - 1, 2)
        for x, sign in xp(1).items():
            for key, n in shuffle(w, x).items():
                out[l + 1, k, key] -= 2 * c * sign * n
    return filt(out)


def C(y):
    out = defaultdict(F)
    for (l, k, w), c in y.items():
        if w:
            out[l, k, w[:-1]] += c / 2
    return filt(out)


y = Y0()


def shift(y, h=1):
    return filt({(l + h, k, w): c for (l, k, w), c in y.items()})


def logs(y, n=1):
    out = defaultdict(F)
    for (l, k, w), c in y.items():
        for x, sign in xp(n).items():
            for key, m in shuffle(w, x).items():
                out[l, k, key] += m * c * sign * factorial(n)
    return filt(out)


def insert(r, s):
    out = defaultdict(F)
    pref, heat = operators()
    for loop in (1, 2, 3):
        for i in range(loop):
            for (seq, k), a in heat[loop - i - 1].items():
                for (left, right, phase), b in pref[i].items():
                    for w, c in cut_flow(seq, left + r, right + s, 1).items():
                        if k + phase + len(w) != 2 * loop - 1 + r + s:
                            continue
                        for x, sign in xp(phase).items():
                            for key, m in shuffle(w, x).items():
                                out[loop, k, key] += (
                                    m * c * sign * factorial(phase) * a * b
                                )
    return filt(out)


def W():
    o = shift(add((1, insert(2, 0)), (1, insert(0, 2)), (-2, insert(1, 1))), 2)
    p = shift(logs(add((1, insert(1, 0)), (1, insert(0, 1)))), 2)
    return add((1, o), (4, p), (-4, shift(logs(y, 2), 2)), (-4, shift(y)))


def diffP(f):
    out = defaultdict(F, f)
    for (l, k, w), c in f.items():
        if 0 in w:
            continue
        for x, sign in xp(len(w)).items():
            out[l, k, x] -= sign * c
    return filt(out)


def val3():
    return add((-F(3, 4), D(D(y))), (F(1, 2), shift(y)), (-F(1, 4), W()))


def readcut(data, fun):
    normal = {0: 0, 2: 1, 3: 1, 5: 0}
    out = defaultdict(F)
    for w, c in data.items():
        if len(w) < len(fun):
            continue
        r = c
        obs = w[-len(fun) :][::-1]
        for i, a in zip(obs, fun):
            r *= a[i]
        if not r:
            continue
        g = w[: -len(fun)]
        k = 0
        while g and g[-1] == 1:
            g, k = g[:-1], k + 1
        if 1 in g or 4 in g:
            continue
        key = tuple(normal[i] for i in g)
        out[len(w) // 2, k, key] += r / factorial(k)
    return filt(out)


def mul(y, z):
    out = defaultdict(F)
    for (l, k, w), c in y.items():
        for (l2, k2, w2), v in z.items():
            if l + l2 > 3:
                continue
            for key, m in shuffle(w, w2).items():
                out[l + l2, k + k2, key] += c * v * m
    return filt(out)


F1 = {(i, j): F(2) * (1 if j == i + 3 else -1) for i in range(3) for j in (i, i + 3)}
# Li2(1-1/u) symbol log u * d_u
ydual = [F(i, 2) for i in [1, 0, 1, 0, 1, 0]]
rdual = [0, 0, 0, 0, 0, -1]
ldual = [0, 1, 0, 0, 0, 0]


sources = (F1, two_loop(), three_loop())


def red(*chars):
    return add(*[(1, readcut(g, chars)) for g in sources])


def cut2(a, b):
    return add((1, red(a, b)), (1, mul(red(a), red(b))))


def cut3(a, b, c):

    return add(
        (1, red(a, b, c)),
        (1, mul(red(a), red(b, c))),
        (1, mul(red(b), red(a, c))),
        (1, mul(red(c), red(a, b))),
        (1, mul(mul(red(a), red(b)), red(c))),
    )


def derivative(y):
    return {(l, k - 1, w): k * c for (l, k, w), c in y.items() if k}


def ordinary(y, d=1):
    return {(l, k + d, w): c for (l, k, w), c in y.items()}


def beta(y):
    return shift(add((1, ordinary(y)), (-1, logs(y))))


def full_formula():
    marked = add((1, insert(2, 0)), (1, insert(0, 2)), (-2, insert(1, 1)))
    linear = logs(add((1, insert(1, 0)), (1, insert(0, 1))))
    extra = diffP(shift(add((F(1, 4), marked), (1, linear)), 2))
    S = diffP(y)
    S1 = derivative(S)
    d1 = add((-1, S))
    d2 = add((1, S1), (-2, shift(logs(S))))
    d3 = add(
        (-F(3, 4), derivative(S1)),
        (3, shift(logs(S1))),
        (-2, shift(logs(S, 2), 2)),
        (-1, extra),
    )
    first = {(1, 1, ()): F(1), (1, 0, (1,)): -F(1), (1, 0, (0,)): F(1)}
    return add(
        (1, d3),
        (3, beta(d2)),
        (3, beta(beta(d1))),
        (-3, shift(d1)),
        (1, beta(beta(first))),
        (-3, shift(first)),
    )


def check_second_power():
    # Direct normalized last slots, independently of the heat and marker formulas.
    r, l = rdual, ldual
    b = {
        (loop, k, w): c
        for loop in (2, 3)
        for (i, k, w), c in upper(loop).items()
        if i == 1 and len(w) + k == 2 * loop - 3
    }
    b_direct = add((-1, D(D(red(r)))), (2, D(cut2(l, r))), (-1, cut3(l, l, r)))
    assert diffP(b_direct) == diffP(b)
    direct = add(
        (F(1, 8), D(D(red(r)))),
        (-F(1, 4), D(cut2(l, r))),
        (-F(3, 4), D(cut2(r, r))),
        (F(1, 8), cut3(l, l, r)),
        (F(1, 4), cut3(l, r, r)),
        (F(1, 2), cut3(r, l, r)),
    )

    def e(series):
        return add((1, T(series)), (-1, C(series)))

    spectrum = add(
        (-F(5, 8), b),
        (-F(1, 4), D(D(y))),
        (F(3, 4), e(D(y))),
        (-F(1, 8), e(e(y))),
        (-F(1, 4), shift(y)),
        (F(1, 8), W()),
    )
    assert diffP(direct) == diffP(spectrum), diffP(add((1, direct), (-1, spectrum)))
    print("form factor A^2 at length 2L-3 modulo log polynomials, residual = 0")


if __name__ == "__main__":
    linear()
    algebra()
    check_second_power()
    assert not add((1, C(C(y))), (1, D(C(y))))
    assert T(C(y)) == C(T(y))
    actual = cut3(ydual, ydual, ydual)
    answer = full_formula()
    assert actual == answer, add((1, actual), (-1, answer))
    assert diffP(val3()) == diffP(actual)
    print(
        "normalized y,y,y including all ordinary logs, two and three loops",
        [sum(l == loop for l, k, w in answer) for loop in (2, 3)],
    )
