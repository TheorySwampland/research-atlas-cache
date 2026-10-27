#!/usr/bin/env python3
"""Exact batch-3 contact, circle and complete low-Casimir source checks.

Standard library only. Reuses the already checked rational polynomial engine.
Dimension vectors below are algebraic fixtures, not asserted VOA characters.
The checks complement the proofs and do not establish universal divisibility.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import importlib.util
import json
from math import comb, gcd
from pathlib import Path
import sys

spec = importlib.util.spec_from_file_location(
    "source_identity", Path(__file__).with_name("check-source-identity.py"))
old = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = old
spec.loader.exec_module(old)


def valuation(x, p):
    x = F(x)
    if not x:
        return float("inf")
    a, b, v = abs(x.numerator), x.denominator, 0
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def plus(out, vector, scalar=1):
    for key, value in vector.items():
        out[key] = out.get(key, F(0)) + scalar * value
        if not out[key]:
            del out[key]
    return out


def circle(label, weight, s):
    return {(label, s + 1 - r): F(comb(weight, r))
            for r in range(min(weight, s + 1) + 1)}


def check_circle():
    count = 0
    for p in range(1, 5):
        for q in range(1, 5):
            N = p + q - 2
            for j in range(2, 8):
                difference, witness = {}, {}
                for i in range(N + 1):
                    d = p + q - i - 1
                    plus(difference, {(i, j + i): (-1) ** i * (i + 1)})
                    plus(difference, {(i, 0): (-1) ** j * (i + 1) *
                                      comb(N + j, j + i)}, -1)
                    for s in range(j + i):
                        k = j + i - s - 1
                        coefficient = (-1) ** (i + k) * (i + 1) * comb(d + k - 1, k)
                        plus(witness, circle(i, d, s), coefficient)
                assert difference == witness
                count += 1
    inverse_rows = 0
    for N in range(9):
        matrix = [[F(comb(N + j, k)) for k in range(N + 1)]
                  for j in range(2, N + 3)]
        assert old.determinant(matrix) == 1
        for r in range(N + 1):
            recovered = [F(0)] * (N + 1)
            for s in range(r, N + 1):
                factor = old.choose(-N - 2, s - r)
                for t in range(s + 1):
                    coefficient = factor * (-1) ** (s - t) * comb(s, t)
                    for k in range(N + 1):
                        recovered[k] += coefficient * matrix[t][k]
            assert recovered == [F(k == r) for k in range(N + 1)]
            inverse_rows += 1
    # Independent exact weight-two star-commutator source.
    Hminus = {("u", 1): F(1), ("u", 0): F(3), ("v", 2): F(-1),
              ("v", 1): F(-2), ("v", 0): F(-1), ("w", 3): F(1),
              ("w", 2): F(2), ("w", 1): F(1)}
    W = {}
    for label, wt, s, coefficient in (("u", 3, 0, 1), ("v", 2, 1, -1),
                                     ("w", 1, 1, 1), ("w", 1, 2, 1)):
        plus(W, circle(label, wt, s), coefficient)
    assert W == Hminus
    stress = []
    for q in range(1, 13):
        coefficients = [(-1) ** (j + 1) * (j + 1 - 2 * q) * comb(q + j, j + 1)
                        for j in range(2, q + 3)]
        g = 0
        for value in coefficients:
            g = gcd(g, abs(value))
        assert g == q
        assert sum(comb(q, r) * coefficients[r] for r in range(q + 1)) == \
            (-1) ** (q + 1) * q
        stress.append({"weight": q, "coefficient_ideal_generator": g})
    assert -2 - (-3) == 1  # Original symmetric-pair endpoints, without division.
    return {"literal_tail_circle_checks": count, "unimodular_inverse_rows": inverse_rows,
            "weight_two_star_witness": True, "stress_endpoint_ideal": stress,
            "symmetric_pair_endpoint": [2, 0, -3]}


def check_contact():
    ring = old.Kummer(5, -1)
    f = old.B((1, F(-1, 5)))
    y = ring.monomial(old.ONE, 1)
    S = ring.scalar(old.ZERO)
    for i in range(5):
        S = ring.plus(S, ring.monomial(f ** i, 4 - i))
    r = old.B((F(3, 5), F(-8, 25), F(9, 125), F(-24, 3125), F(1, 3125)), 1)
    u = ring.monomial(old.PLUS, 2)
    delta = ring.plus(y, ring.scalar(-f))
    x2 = ring.scalar(old.X ** 2)
    assert ring.equal(ring.times(S, delta), ring.times(x2, ring.scalar(r)))
    g = ring.times(u, S)
    assert ring.origin(g) == 5
    regular = old.series_divide(r.series(5), ring.series(g, 5), 5)
    assert regular[:2] == (F(3, 25), F(-4, 25))
    cases = []
    for p in (2, 3):
        for b in range(3):
            scale = ring.scalar(old.B((p ** (b + 1),)))
            B = ring.times(scale, u)
            N = ring.plus(B, delta)
            H, W = ring.times(S, N), ring.scalar(r)
            first = ring.times(B, H)
            expected = ring.times(ring.times(g, scale), N)
            assert ring.equal(first, expected)
            second = ring.plus(H, ring.negative(ring.times(x2, W)))
            assert ring.equal(second, ring.times(g, scale))
            assert not ring.equal(second, ring.scalar(old.ZERO))
            # C=(p); original source is p^-b times the displayed regular series.
            unit_index = next(i for i, value in enumerate(regular) if valuation(value, p) == 0)
            assert unit_index == (0 if p == 2 else 1)
            cases.append({"prime": p, "original_source_clearing": b,
                          "exact_extra_exponent": b + 1, "unit_coefficient_index": unit_index,
                          "zero_contact_rejected": True})
    # Monomial compact presentations, exponents (power of p, power of x).
    def annihilator(generators, target):
        return [(max(a - target[0], 0), max(b - target[1], 0)) for a, b in generators]

    def conductor(generators):
        candidates = [a for a, b in generators if b == 0]
        return min(candidates) if candidates else "infinite"

    bad_pole = annihilator([(1, 1)], (1, 0))
    changed_contact = annihilator([(0, 2)], (0, 1))
    with_modulus = annihilator([(0, 2), (1, 1)], (0, 1))
    assert bad_pole == changed_contact == [(0, 1)]
    assert conductor(bad_pole) == conductor(changed_contact) == "infinite"
    assert conductor(with_modulus) == 1
    return {"phase": {"m": 5, "d": -1, "K": 2}, "cases": cases,
            "regular_series": [str(x) for x in regular],
            "compact_annihilator": {"zero_contact_pole": bad_pole,
                                    "changed_contact": changed_contact,
                                    "original_modulus_retained": with_modulus}}


class Cyclic:
    """Q[z]/(1+z+...+z^(m-1)); exact, no floating root evaluation."""
    def __init__(self, m):
        self.m = m
        self.zero = (F(0),) * m

    def reduce(self, v):
        last = v[-1]
        return tuple(x - last for x in v)

    def number(self, value):
        return (F(value),) + (F(0),) * (self.m - 1)

    def monomial(self, k, value=1):
        v = [F(0)] * self.m
        v[k % self.m] = F(value)
        return self.reduce(v)

    def add(self, a, b):
        return tuple(x + y for x, y in zip(a, b))

    def scale(self, a, value):
        return tuple(value * x for x in a)

    def mul(self, a, b):
        out = [F(0)] * self.m
        for i, x in enumerate(a):
            if not x:
                continue
            for j, y in enumerate(b):
                if y:
                    out[(i + j) % self.m] += x * y
        return self.reduce(out)

    def q(self, r):
        inverse = self.zero
        for k in range(self.m - 1):
            inverse = self.add(inverse, self.monomial(r * k, F(self.m - 1 - k, self.m)))
        assert self.mul(self.add(self.number(1), self.monomial(r, -1)), inverse) == self.number(1)
        return self.mul(self.monomial(r), self.mul(inverse, inverse))

    def rational(self, value):
        assert all(x == 0 for x in value[1:]), "root sum did not descend to Q"
        return value[0]


def rational_moment(m, D, b):
    """Closed moments X1,X2,X3 and finite rational DFT for Xconv."""
    S = sum(b.values())
    u = {ell: ell * (m - ell) for ell in b}
    T = sum(u[ell] * value for ell, value in b.items())
    X1 = F(D * (m * m - 1) * (m * m + 6), 1440) + F(T, 2)
    X2 = F(D * D * (m ** 4 + 5 * m - 6), 1440) + D * (T - F(m * S, 6)) + \
        m * (2 * S * S + sum(value * value for value in b.values()))
    X3 = -F(D * D * (m * m - 1) * (2 * m ** 4 + 9 * m * m + 72), 120960) - \
        F(D, 12) * sum(value * u[ell] * (u[ell] + 1) for ell, value in b.items()) - \
        m * sum(min(ell, k) * value * other for ell, value in b.items() for k, other in b.items())
    Xconv = F(0)
    for s in range(m):
        Q = -F(m * m - 1, 12) + F(s * (m - s), 2)
        P = D * (-F(m * m, 12) + F(s * (m - s), 2))
        if s == 0:
            P += m * (F(D, 12) - 2 * S)
        P += m * (b.get(s, 0) + b.get(m - s, 0))
        Xconv += Q * P * P / (2 * m)
    return X1, X2, X3, Xconv


def check_root_moment():
    output = []
    for m in (5, 7, 11, 13, 17):
        ring = Cyclic(m)
        q = [ring.zero] + [ring.q(r) for r in range(1, m)]
        half = range(1, (m + 1) // 2)
        def halfsum(values):
            out = ring.zero
            for r in half:
                out = ring.add(out, values[r])
            return ring.rational(out)
        assert halfsum(q) == -F(m * m - 1, 24)
        assert halfsum([ring.mul(v, v) for v in q]) == F((m * m - 1) * (m * m + 11), 1440)
        for ell in range(1, (m + 1) // 2):
            values = [ring.zero]
            for r in range(1, m):
                chi = ring.add(ring.add(ring.monomial(r * ell), ring.monomial(-r * ell)), ring.number(-2))
                values.append(ring.mul(q[r], chi))
            assert halfsum(values) == F(ell * (m - ell), 2)
        # Sparse/dense dimension-shaped fixtures; no VOA realization assertion.
        n = min(3, (m - 1) // 2)
        dims = [1] + [4 * s + 1 for s in range(1, n)] + [12 * n + 1]
        D = dims[n]
        b = {ell: ell * sum(dims[n - k * ell] for k in range(1, n // ell + 1))
             for ell in range(1, n + 1)}
        psi = [ring.zero]
        for r in range(1, m):
            value = ring.scale(ring.add(ring.number(F(1, 12)), q[r]), D)
            for ell, coefficient in b.items():
                chi = ring.add(ring.add(ring.monomial(r * ell), ring.monomial(-r * ell)), ring.number(-2))
                value = ring.add(value, ring.scale(chi, coefficient))
            psi.append(value)
        psi2 = [ring.mul(v, v) for v in psi]
        direct = [halfsum([ring.mul(q[r], psi[r]) for r in range(m)]),
                  halfsum(psi2), halfsum([ring.mul(q[r], psi2[r]) for r in range(m)])]
        convolution = []
        for r in range(m):
            value = ring.zero
            for s in range(m):
                value = ring.add(value, ring.mul(psi[s], psi[(r - s) % m]))
            convolution.append(value)
        direct.append(halfsum([ring.mul(q[r], convolution[r]) for r in range(m)]))
        expected = rational_moment(m, D, b)
        assert tuple(direct) == expected
        assert rational_moment(m, D, {ell: 0 for ell in b}) != expected
        output.append({"m": m, "n": n, "dimensions": dims,
                       "moments_X1_X2_X3_Xconv": [str(value) for value in direct],
                       "dropping_regular_current_sum_rejected": True})
    return output


def check_arithmetic():
    count = 0
    congruence = []
    for m in (5, 7, 11, 13, 17, 19, 431, 433):
        for n in (1, 2, 3):
            if m <= 2 * n:
                continue
            for D in (1, 2, 3, 4, 12):
                for d1 in ((D,) if n == 1 else (0, 1, 2, 5)):
                    dims = [1] + [d1] + [7] * max(0, n - 2) + ([D] if n > 1 else [])
                    b = {ell: ell * sum(dims[n - k * ell] for k in range(1, n // ell + 1))
                         for ell in range(1, n + 1)}
                    X1, _, _, _ = rational_moment(m, D, b)
                    for p in (2, 3):
                        for c in (1, p):
                            value = c * (F(n * D * (m * m - 1), 12 * m) + F(d1, m ** 3) * X1)
                            criterion = valuation(c * d1 * D * (m * m - 1), p) >= valuation(288, p)
                            assert (valuation(value, p) >= 0) == criterion
                            if m in (431, 433):
                                assert criterion
                            count += 1
        if m in (431, 433):
            congruence.append({"m": m, "v2_m2_minus_1": valuation(m * m - 1, 2),
                               "v3_m2_minus_1": valuation(m * m - 1, 3)})
    for m in (5, 7, 431, 433):
        assert min(valuation(ell * (m * m * ell * ell - 1), 2) for ell in range(1, 13)) == 1
        assert min(valuation(ell * (m * m * ell * ell - 1), 3) for ell in range(1, 13)) == 1
        # The whole stress family agrees with the two-scalar compression.
        for n, D, c in ((1, 1, 1), (2, 3, 1), (3, 4, 2)):
            A = F(n * (c * D) ** 2 * (m * m - 1), 72 * m)
            B = F(n * m * (c * D) ** 2, 12)
            for ell in range(1, 13):
                direct = F(n * (c * D) ** 2 * ell * (m * m * ell * ell - 1), 72 * m)
                assert direct == ell * A + comb(ell + 1, 3) * B
    return {"scalar_integrality_comparisons": count, "auxiliary_prime": congruence,
            "stress_excursion_minimum_and_two_scalar_formula": "passed"}


def current_normal(word):
    """Negative tensor-loop PBW, independent of the edge multiplication rule."""
    word = tuple(word)
    for i in range(len(word) - 1):
        left, right = word[i:i + 2]
        if left > right:
            result = current_normal(word[:i] + (right, left) + word[i + 2:])
            if left[0] == right[0]:
                for a, coefficient in old.BRACKET.get((left[2], right[2]), {}).items():
                    shorter = word[:i] + ((left[0], left[1] + right[1], a),) + word[i + 2:]
                    plus(result, current_normal(shorter), coefficient)
            return result
    return {word: F(1)}


def check_current_fusion():
    """Apply original current modes -1,0,1 in tensor sl_2, then contract."""
    cases = []
    for m in (5, 7):
        ring = Cyclic(m)
        qroot = [ring.zero] + [ring.q(r) for r in range(1, m)]
        for level in (1, 2, 3):
            metric = {(0, 2): F(level), (2, 0): F(level), (1, 1): F(2 * level)}
            inverse = {(0, 2): F(1, level), (2, 0): F(1, level), (1, 1): F(1, 2 * level)}

            def edge(i, j):
                out = {}
                for (a, b), coefficient in inverse.items():
                    plus(out, current_normal(((i, 1, a), (j, 1, b))), coefficient)
                return out

            def quadratic(i):
                out = {}
                for (a, b), coefficient in inverse.items():
                    plus(out, current_normal(((i, 1, a), (i, 1, b))), coefficient)
                return out

            def local_action(a, mode, existing):
                if existing is None:
                    return {((1, a),): F(1)} if mode == -1 else {}
                if mode == 1:
                    value = metric.get((a, existing), F(0))
                    return {(): value} if value else {}
                if mode == 0:
                    return {((1, b),): F(value)
                            for b, value in old.BRACKET.get((a, existing), {}).items()}
                return {((1, a), (1, existing)): F(1)}

            def edge_fusion(i, j, k, ell):
                out = {}
                for (a, b), ab in inverse.items():
                    for (c, d), cd in inverse.items():
                        existing = {k: c, ell: d}
                        untouched = tuple((s, 1, v) for s, v in existing.items() if s not in (i, j))
                        # For the mode-one product the two current indices sum to zero.
                        for mode in (-1, 0, 1):
                            left = local_action(a, mode, existing.get(i))
                            right = local_action(b, -mode, existing.get(j))
                            for lw, lc in left.items():
                                for rw, rc in right.items():
                                    word = tuple((i, r, v) for r, v in lw) + \
                                        tuple((j, r, v) for r, v in rw) + untouched
                                    plus(out, current_normal(word), ab * cd * lc * rc)
                return out

            assert edge_fusion(0, 1, 0, 2) == edge(1, 2)
            assert not edge_fusion(0, 1, 2, 3)
            expected = quadratic(0)
            plus(expected, quadratic(1))
            plus(expected, edge(0, 1), -F(4, level))
            assert edge_fusion(0, 1, 0, 1) == expected
            # Derive the Killing contraction from actual structure constants.
            killing = {}
            for a in range(3):
                for b in range(3):
                    value = F(0)
                    for c in range(3):
                        for d, bc in old.BRACKET.get((b, c), {}).items():
                            value += bc * old.BRACKET.get((a, d), {}).get(c, 0)
                    killing[a, b] = value
            Xi = sum(coefficient * killing[a, b] for (a, b), coefficient in inverse.items())
            assert Xi == F(12, level)
            # Independent alternating-tensor formula and original-metric costs.
            t012 = sum(value * metric.get((v, 2), F(0))
                       for v, value in old.BRACKET.get((0, 1), {}).items())
            metric_bounds = []
            for p in (2, 3):
                delta = max(0, max(-valuation(value, p) for value in inverse.values()))
                cleared = [[p ** delta * inverse.get((a, b), F(0))
                            for b in range(3)] for a in range(3)]
                assert all(valuation(value, p) >= 0 for row in cleared for value in row)
                assert valuation(p ** delta * Xi, p) >= valuation(2, p)
                alternating = -6 * t012 ** 2 * old.determinant(cleared)
                assert p ** (3 * delta) * Xi == alternating
                assert valuation(alternating, p) >= valuation(6, p)
                metric_bounds.append({"prime": p, "original_inverse_metric_cost": delta,
                                      "factor_two_and_alternating_minor_bound": "passed"})
            coefficients = [0] + [min(r, m - r) + 1 for r in range(1, m)]
            edges = [(i, j, coefficients[(j - i) % m]) for i in range(m) for j in range(i + 1, m)]
            full = {}
            for i, j, a in edges:
                for k, ell, b in edges:
                    plus(full, edge_fusion(i, j, k, ell), a * b)
            observed = ring.zero
            for word, coefficient in full.items():
                if len(word) == 1:  # A derivative current has zero vacuum return.
                    continue
                assert len(word) == 2 and word[0][1] == word[1][1] == 1
                i, _, a = word[0]
                j, _, b = word[1]
                value = metric.get((a, b), F(0))
                if i == j:
                    scalar = F(m * m - 1, 12 * m * m) * value * coefficient
                    observed = ring.add(observed, ring.number(scalar))
                else:
                    observed = ring.add(observed, ring.scale(qroot[(j - i) % m],
                                                            F(value * coefficient, m * m)))
            expected = ring.number(F(3 * (m * m - 1), 12 * m) *
                                   sum(value * value for value in coefficients))
            for r in range(1, (m + 1) // 2):
                convolution = sum(coefficients[s] * coefficients[(r - s) % m] for s in range(m))
                factor = -Xi * coefficients[r] ** 2 / m + F(6 * convolution, m)
                expected = ring.add(expected, ring.scale(qroot[r], factor))
            assert observed == expected
            cases.append({"cycle_length": m, "affine_sl2_level": level, "Killing_contraction": str(Xi),
                          "original_metric_bounds": metric_bounds,
                          "complete_edge_fusion_and_vacuum_return": "passed"})
    return cases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = {"status": "passed", "scope": "exact source algebra; not a VOA-family scan",
              "circle": check_circle(), "contact": check_contact(),
              "root_moment": check_root_moment(), "arithmetic": check_arithmetic(),
              "current_fusion": check_current_fusion()}
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "passed", "literal_circle_checks": report["circle"]["literal_tail_circle_checks"],
                      "contact_cases": len(report["contact"]["cases"]),
                      "root_moment_cases": len(report["root_moment"]),
                      "integrality_comparisons": report["arithmetic"]["scalar_integrality_comparisons"],
                      "nonabelian_edge_fusion_cases": len(report["current_fusion"])}))


if __name__ == "__main__":
    main()
