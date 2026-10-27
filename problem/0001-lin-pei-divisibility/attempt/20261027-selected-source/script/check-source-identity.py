#!/usr/bin/env python3
"""Exact checks of the batch-2 Kummer and integral-source identities.

The Kummer inputs have the actual scalar phase and degree envelope, but their
numerator coefficients are algebraic fixtures, not asserted VOA data. Checks
use rational polynomial identities, independent formal-series expansion and
matrix determinants. The current check uses a PBW rewrite in the negative
loop algebra of sl_2. None is a VOA-family divisibility scan.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
import json
from itertools import combinations
from math import gcd
from pathlib import Path


def trim(p):
    p = tuple(map(F, p))
    while len(p) > 1 and p[-1] == 0:
        p = p[:-1]
    return p or (F(0),)


def add(p, q):
    return trim([(p[i] if i < len(p) else 0) +
                 (q[i] if i < len(q) else 0)
                 for i in range(max(len(p), len(q)))])


def mul(p, q):
    v = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            v[i + j] += a * b
    return trim(v)


def power(p, k):
    v = (F(1),)
    while k:
        if k & 1:
            v = mul(v, p)
        p = mul(p, p)
        k //= 2
    return v


def ev(p, z):
    v = F(0)
    for a in reversed(p):
        v = v * z + a
    return v


def choose(a, k):
    v = F(1)
    for j in range(k):
        v *= F(a - j, j + 1)
    return v


def divide_x(p, k):
    assert all(v == 0 for v in p[:k]), "unremoved negative Laurent term"
    return trim(p[k:])


@dataclass(frozen=True)
class B:
    """Element num/(1+x)^den of Q[x,(1+x)^-1]."""
    num: tuple = (F(0),)
    den: int = 0

    def __post_init__(self):
        object.__setattr__(self, "num", trim(self.num))
        assert self.den >= 0

    def __add__(self, q):
        d = max(self.den, q.den)
        return B(add(mul(self.num, power((1, 1), d - self.den)),
                     mul(q.num, power((1, 1), d - q.den))), d)

    def __neg__(self):
        return B(tuple(-a for a in self.num), self.den)

    def __sub__(self, q):
        return self + (-q)

    def __mul__(self, q):
        return B(mul(self.num, q.num), self.den + q.den)

    def __pow__(self, k):
        assert k >= 0
        return B(power(self.num, k), self.den * k)

    def same(self, q):
        return mul(self.num, power((1, 1), q.den)) == \
            mul(q.num, power((1, 1), self.den))

    def at(self, z):
        return ev(self.num, z) / (1 + z) ** self.den

    def series(self, length):
        return trim(mul(self.num, tuple(choose(-self.den, i)
                                       for i in range(length)))[:length])


ZERO, ONE = B(), B((1,))
X, PLUS = B((0, 1)), B((1, 1))


class Kummer:
    """Exact multiplication in E=B[y]/(y^m-(1+x)^d), d<0."""
    def __init__(self, m, d):
        assert m > 3 and d < 0 and gcd(m, d) == 1
        self.m, self.d = m, d
        self.a = B((1,), -d)

    def scalar(self, b):
        return (b,) + (ZERO,) * (self.m - 1)

    def monomial(self, b, k):
        v = [ZERO] * self.m
        v[k % self.m] = b * self.a ** (k // self.m)
        return tuple(v)

    def plus(self, u, v):
        return tuple(a + b for a, b in zip(u, v))

    def negative(self, u):
        return tuple(-a for a in u)

    def times(self, u, v):
        result = [ZERO] * self.m
        for i, a in enumerate(u):
            if not any(a.num):
                continue
            for j, b in enumerate(v):
                if not any(b.num):
                    continue
                k = i + j
                result[k % self.m] = result[k % self.m] + \
                    a * b * self.a ** (k // self.m)
        return tuple(result)

    def equal(self, u, v):
        return all(a.same(b) for a, b in zip(u, v))

    def origin(self, u):
        return sum(a.at(F(0)) for a in u)

    def series(self, u, length):
        result = (F(0),)
        for i, a in enumerate(u):
            fi = tuple(choose(F(self.d * i, self.m), j)
                       for j in range(length))
            result = add(result, mul(a.series(length), fi)[:length])
        return trim(result[:length])

    def multiplication_matrix_at(self, u, z):
        columns = [self.times(u, self.monomial(ONE, j))
                   for j in range(self.m)]
        return [[columns[j][i].at(z) for j in range(self.m)]
                for i in range(self.m)]


def determinant(a):
    a = [row[:] for row in a]
    answer = F(1)
    for i in range(len(a)):
        pivot = next((j for j in range(i, len(a)) if a[j][i]), None)
        if pivot is None:
            return F(0)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            answer = -answer
        value = a[i][i]
        answer *= value
        for j in range(i + 1, len(a)):
            ratio = a[j][i] / value
            for k in range(i + 1, len(a)):
                a[j][k] -= ratio * a[i][k]
    return answer


def series_divide(numerator, denominator, length):
    assert denominator[0]
    answer = []
    for k in range(length):
        r = numerator[k] if k < len(numerator) else F(0)
        r -= sum(denominator[i] * answer[k - i]
                 for i in range(1, min(k + 1, len(denominator))))
        answer.append(r / denominator[0])
    return trim(answer)


def check_kummer(n, s, m, k):
    d = -(n - s)
    ring = Kummer(m, d)
    f = B(tuple(choose(F(d, m), j) for j in range(k)))
    assert all(c.denominator % 2 and c.denominator % 3 for c in f.num)
    y = ring.monomial(ONE, 1)
    S = ring.scalar(ZERO)
    for i in range(m):
        S = ring.plus(S, ring.monomial(f ** i, m - 1 - i))
    r = B(divide_x(add((1,), tuple(-c for c in
                        mul(power((1, 1), -d), power(f.num, m)))), k), -d)
    xk = X ** k
    delta = ring.plus(y, ring.scalar(-f))
    assert ring.equal(ring.times(S, delta), ring.scalar(xk * r))
    D = ring.times(ring.monomial(PLUS, 2), S)
    assert ring.origin(D) == m
    fixtures = []
    # First input is y-f_K. The second is cubic and exercises N_0 != 0.
    for label, C in (
        ("linear", (-f, ONE, ZERO, ZERO)),
        ("cubic", (-B((2,)) * f, B((2,)) - B((3,)) * f,
                   B((3,)) - B((5,)) * f + xk, B((5,)))),
    ):
        N = ring.scalar(ZERO)
        Nf = ZERO
        H = ring.scalar(ZERO)
        for j, c in enumerate(C):
            N = ring.plus(N, ring.monomial(c, j))
            Nf = Nf + c * f ** j
            for i in range(j):
                H = ring.plus(H, ring.monomial(c * f ** i, j - 1 - i))
        assert Nf.den == 0
        N0 = B(divide_x(Nf.num, k))
        V = ring.plus(ring.times(S, ring.scalar(N0)),
                      ring.times(ring.scalar(r), H))
        assert ring.equal(ring.times(S, N), ring.times(ring.scalar(xk), V))
        # Independent formal substitution of the actual binomial branch.
        length = 16
        Ns = ring.series(N, k + length)
        lhs = series_divide(divide_x(Ns, k),
                            ring.series(ring.monomial(PLUS, 2), length), length)
        rhs = series_divide(ring.series(V, length), ring.series(D, length), length)
        assert lhs == rhs
        wrong = ring.plus(V, ring.scalar(ONE))
        assert not ring.equal(ring.times(S, N), ring.times(ring.scalar(xk), wrong))
        fixtures.append({"type": label, "formal_coefficients": length,
                         "constant": str(lhs[0]), "wrong_numerator_rejected": True})
    # Preserve the actual appended constant source, not just its evaluation.
    N0 = PLUS * f ** 2
    H = ring.plus(ring.monomial(xk * PLUS, 1), ring.scalar(xk * PLUS * f))
    VT = ring.plus(ring.times(S, ring.scalar(N0)),
                   ring.times(ring.scalar(r), H))
    assert ring.equal(VT, D)
    norm_checks = []
    for z in (F(0), F(1, 2), F(2)):
        actual = determinant(ring.multiplication_matrix_at(S, z))
        expected = (ring.a.at(z) - f.at(z) ** m) ** (m - 1)
        assert actual == expected
        norm_checks.append(str(z))
    # The branch-unit S may have zero norm at the origin.
    assert ring.origin(S) == m
    assert determinant(ring.multiplication_matrix_at(S, F(0))) == 0
    return {"n": n, "s": s, "m": m, "K": k, "fixtures": fixtures,
            "constant_source_preserved": True,
            "norm_check_points": norm_checks, "branch_unit_norm_nonunit": True}


# PBW rewrite for negative sl_2 loop modes. e=0, h=1, f=2.
BRACKET = {(0, 1): {0: -2}, (1, 0): {0: 2},
           (0, 2): {1: 1}, (2, 0): {1: -1},
           (1, 2): {2: -2}, (2, 1): {2: 2}}


def combine(target, source, coefficient=1):
    for word, value in source.items():
        target[word] = target.get(word, 0) + coefficient * value
        if not target[word]:
            del target[word]
    return target


@lru_cache(None)
def pbw(word):
    for i in range(len(word) - 1):
        left, right = word[i:i + 2]
        if left > right:
            result = dict(pbw(word[:i] + (right, left) + word[i + 2:]))
            for c, coefficient in BRACKET.get((left[1], right[1]), {}).items():
                shorter = word[:i] + ((left[0] + right[0], c),) + word[i + 2:]
                combine(result, dict(pbw(shorter)), coefficient)
            return tuple(result.items())
    return ((word, 1),)


def normalized(word):
    return dict(pbw(tuple(word)))


def derivative(word):
    answer = {}
    for i, (r, a) in enumerate(word):
        out = tuple(word[:i]) + ((r + 1, a),) + tuple(word[i + 1:])
        combine(answer, normalized(out), r)
    return answer


def check_current():
    checks, negative = 0, 0
    for j in range(2, 15):
        for a in range(3):
            for b in range(3):
                lhs = {((j + 1, c),): value
                       for c, value in BRACKET.get((a, b), {}).items()}
                rhs = normalized(((2, a), (j - 1, b)))
                combine(rhs, derivative(((j - 1, b), (1, a))), -1)
                combine(rhs, normalized(((j, b), (1, a))), j - 1)
                assert rhs == lhs
                checks += 1
                if a != b:
                    wrong = normalized(((2, a), (j - 1, b)))
                    combine(wrong, derivative(((j - 1, b), (1, a))), 1)
                    combine(wrong, normalized(((j, b), (1, a))), j - 1)
                    assert wrong != lhs
                    negative += 1
    return {"algebra": "negative loop sl_2, exact integral PBW",
            "identity_checks": checks, "wrong_sign_rejected": negative,
            "j_range": [2, 14]}


def shift_one(poly):
    result = (F(0),)
    for j, coefficient in enumerate(poly):
        result = add(result, tuple(coefficient * v for v in power((1, 1), j)))
    return result


def check_pair_reconstruction():
    """Compare infinity expansion with collision expansion, independently."""
    rows = []
    for n, m in ((1, 5), (1, 7), (2, 5)):
        h = n * m
        alpha = 1 - F(n, m)
        for kappa in (1, 2):
            for j, ell in ((0, 0), (0, 2), (1, 0)):
                L = 2 * h + j - kappa - 1
                degree = 3 * h + j + ell - kappa - 1
                P = tuple(F((-1) ** i * (i + 1)) for i in range(degree + 1))
                at_collision = shift_one(P)
                R = mul(at_collision, tuple(choose(-alpha - L, i)
                                            for i in range(degree + 1)))[:degree + 1]
                assert all(value.denominator % 2 and value.denominator % 3 for value in R)
                Bcoeff = mul(R, tuple(choose(alpha + L, i)
                                     for i in range(degree + 1)))[:degree + 1]
                assert trim(Bcoeff) == trim(at_collision)
                singular_only = mul(R[:2 * h], tuple(choose(alpha + L, i)
                                                for i in range(degree + 1)))[:degree + 1]
                singular_only += (F(0),) * (degree + 1 - len(singular_only))

                def reconstructed(k, coefficients):
                    answer = F(0)
                    for r, coefficient in enumerate(coefficients):
                        e = k + 1 - L + r - 2 * h
                        if e >= 0:
                            answer += (-1) ** e * choose(r - 2 * h, e) * coefficient
                    return answer

                checks, truncated_detected = 0, False
                bottom = h - ell - 1
                for k in range(bottom - 2, bottom + degree + 3):
                    direct = F(0)
                    for v, coefficient in enumerate(P):
                        e = k + 1 - L + v - 2 * h
                        if e >= 0:
                            direct += choose(2 * h + e - 1, e) * coefficient
                    assert reconstructed(k, Bcoeff) == direct
                    if k < bottom:
                        assert direct == 0
                    if reconstructed(k, singular_only) != direct:
                        truncated_detected = True
                    checks += 1
                assert truncated_detected, "fixture must detect deletion of regular OPE terms"
                rows.append({"n": n, "m": m, "kappa": kappa, "j": j, "ell": ell,
                             "degree_bound": degree, "mode_checks": checks,
                             "dropping_regular_tail_rejected": True})
    return rows


@lru_cache(None)
def vir_pbw(word):
    """Negative Virasoro PBW: descending indices and [L_-r,L_-s]."""
    for i in range(len(word) - 1):
        r, s = word[i:i + 2]
        if r < s:
            result = dict(vir_pbw(word[:i] + (s, r) + word[i + 2:]))
            combine(result, dict(vir_pbw(word[:i] + (r + s,) + word[i + 2:])), s - r)
            return tuple(result.items())
    return ((word, 1),)


def vir_derivative(state):
    result = {}
    for word, coefficient in state.items():
        for i, r in enumerate(word):
            changed = word[:i] + (r + 1,) + word[i + 1:]
            combine(result, dict(vir_pbw(changed)), coefficient * (r - 1))
    return result


def vir_hasse(state, k):
    for j in range(1, k + 1):
        state = {word: F(value, j) for word, value in vir_derivative(state).items()}
    return state


def smith_by_minors(matrix):
    """Only used for the small explicit source matrices, with full row rank."""
    previous, result = 1, []
    for k in range(1, len(matrix) + 1):
        divisor = 0
        for rows in combinations(range(len(matrix)), k):
            for cols in combinations(range(len(matrix[0])), k):
                minor = determinant([[F(matrix[r][c]) for c in cols] for r in rows])
                assert minor.denominator == 1
                divisor = gcd(divisor, abs(minor.numerator))
        assert divisor and divisor % previous == 0
        result.append(divisor // previous)
        previous = divisor
    return result


def check_virasoro_source():
    omega = {(2,): 1}
    for j in range(1, 6):
        assert vir_hasse(omega, j) == {(j + 2,): 1}
    basis5 = ((5,), (3, 2))
    source5 = [vir_hasse(omega, 3), vir_hasse({(3,): 1}, 2),
               vir_derivative({(4,): 1}), vir_derivative({(2, 2): 1})]
    matrix5 = [[row.get(word, 0) for row in source5] for word in basis5]
    assert matrix5 == [[1, 3, 3, 1], [0, 0, 0, 2]]
    assert smith_by_minors(matrix5) == [1, 2]
    # Exhaustive ordinary pairs at weight six: (5,0), (3,2), (2,3).
    source6 = [vir_derivative({(5,): 1}), vir_derivative({(3, 2): 1}),
               {(4, 2): 2}, {(3, 3): 1}]
    basis6negative = ((6,), (4, 2), (3, 3))
    matrix6 = [[row.get(word, 0) for row in source6] for word in basis6negative]
    assert matrix6 == [[4, 0, 0, 0], [0, 2, 2, 0], [0, 1, 0, 1]]
    assert smith_by_minors(matrix6) == [1, 2, 4]
    assert vir_hasse(omega, 4) == {(6,): 1}
    return {"source": "vacuum Virasoro PBW form, central charge 24n",
            "weight_5_derivative_matrix": [[int(v) for v in row] for row in matrix5],
            "weight_5_smith_invariant": [1, 2],
            "weight_6_ordinary_matrix": [[int(v) for v in row] for row in matrix6],
            "weight_6_smith_invariant": [1, 2, 4],
            "hasse_stress_normalization": "D^[j] omega = L_(-j-2) 1",
            "scope": "the displayed Virasoro source, not the full holomorphic extension"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cases = ((1, 0, 5, 1), (1, 0, 5, 2), (1, 0, 5, 4),
             (2, 0, 5, 3), (2, 1, 7, 2), (3, 0, 7, 3))
    report = {"status": "passed", "arithmetic": "exact rational / integer",
              "scope": "source identity checks; no VOA realizability or universal divisibility claim",
              "kummer": [check_kummer(*case) for case in cases],
              "current": check_current(), "pair_reconstruction": check_pair_reconstruction(),
              "virasoro_source": check_virasoro_source()}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": report["status"], "kummer_cases": len(cases),
                      "current": report["current"],
                      "pair_reconstruction_cases": len(report["pair_reconstruction"]),
                      "pair_mode_checks": sum(r["mode_checks"] for r in report["pair_reconstruction"])},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
