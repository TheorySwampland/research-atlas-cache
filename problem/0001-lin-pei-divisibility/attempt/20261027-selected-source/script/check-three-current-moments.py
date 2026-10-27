#!/usr/bin/env python3
"""Closed current kernels vs original mode traces and exact cyclotomic sums."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import importlib.util
import json
import sys

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location(
    "neutral_moment_support", Path(__file__).with_name("check-neutral-return.py"))
neutral = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = neutral
spec.loader.exec_module(neutral)
Cyclic = neutral.engine.Cyclic


def divisors(n):
    return [a for a in range(1, n + 1) if n % a == 0]


def orbits(m):
    result = set()
    for a in range(1, m):
        for b in range(a + 1, m):
            result.add(min(tuple(sorted((x + j) % m for x in (0, a, b)))
                           for j in range(m)))
    assert len(result) * 6 == (m - 1) * (m - 2)
    return sorted(result)


def inverses(ring):
    result = {}
    m = ring.m
    for r in range(1, m):
        v = ring.zero
        for k in range(m - 1):
            v = ring.add(v, ring.monomial(r * k, F(m - 1 - k, m)))
        assert ring.mul(ring.add(ring.number(1), ring.monomial(r, -1)), v) == ring.number(1)
        result[r] = v
    return result


def direct_moments(n, m):
    """Original six-term polynomial extraction; no new kernel formula here."""
    ring = Cyclic(m)
    inv = inverses(ring)
    polynomial = {(i, j): neutral.pcoeff(n, i, j)
                  for i in range(2 * n + 3) for j in range(2 * n + 3)}
    result = {}
    for i, j, k in orbits(m):
        x, y = (i - k) % m, (j - k) % m
        phi = ring.scale(ring.mul(ring.monomial(x), ring.mul(
            inv[(x - y) % m], ring.mul(inv[x], inv[y]))), -1)
        prefactor = ring.mul(ring.mul(phi, phi), ring.monomial(-(n + 1) * (x + y)))
        for (a, b), values in polynomial.items():
            monomial = ring.mul(prefactor, ring.monomial(a * x + b * y))
            for key, value in values.items():
                result[key] = ring.add(result.get(key, ring.zero), ring.scale(monomial, value))
    return {key: ring.rational(value) for key, value in result.items() if any(value)}


def fourier(m, s):
    a = abs(s)
    v = a * (m - a)
    Q = -F(m * m - 1, 12) + F(v, 2)
    R = F((m * m - 1) * (m * m + 11), 720) - F(v * (v + 2), 24)
    W = F(s * (m - a) * (m - 2 * a), 6)
    T = -W * F(3 * v + m * m + 5, 60)
    return Q, R, W, T


def closed(m, r):
    if not r:
        return (-F((m * m - 1) * (m * m - 4) * (m * m + 47), 181440),
                F((m * m - 1) * (m * m - 4), 360))
    _, R0, _, _ = fourier(m, 0)
    H = G = F(0)
    for a in divisors(r):
        Q, R, W, T = fourier(m, a)
        G += 2 * W
        H += ((m - 2 * a) * (R - R0) - T
              - a * (F(m * m + 5, 6) * Q + 6 * R) - r * W) / 3
    for j in range(1, r):
        for a in divisors(j):
            for b in divisors(r - j):
                Qp, _, Wp, _ = fourier(m, a + b)
                Qm, _, Wm, _ = fourier(m, a - b)
                Qb, _, _, _ = fourier(m, b)
                H += F(b, 3) * ((m - 2 * a) * (Qp + Qm - 2 * Qb) - Wp - Wm)
    return H, G


def L(z, r):
    return z / (1 - z) if not r else sum(z ** a - z ** (-a) for a in divisors(r))


def B(z, r):
    return z / (1 - z) ** 2 if not r else sum(a * (z ** a + z ** (-a)) for a in divisors(r))


def check_kernel():
    checks = 0
    for n in range(7):
        for X, Y in [(F(2), F(3)), (F(3), F(5)), (F(-2), F(5, 2))]:
            actual = {}
            denominator = X ** n * Y ** n * (X - Y) * (X - 1) * (Y - 1)
            for i in range(2 * n + 3):
                for j in range(2 * n + 3):
                    neutral.add(actual, neutral.pcoeff(n, i, j), X ** i * Y ** j / denominator)
            expected = {}
            for r in range(n + 1):
                g = (1 if not r else 0) + 2 * (L(1 / Y, r) + L(Y / X, r) - L(1 / X, r))
                h = sum((L(Y / X, j) - L(1 / X, j)) * B(1 / Y, r - j)
                        for j in range(r + 1)) - r * L(1 / Y, r)
                if h:
                    expected['d', n - r] = h
                if g and n - r > 0:
                    expected['tau', n - r] = g
            assert actual == expected, (n, X, Y, actual, expected)
            checks += 1
    return checks


def check_fourier():
    checks = 0
    for m in (5, 7, 11, 13, 17):
        ring = Cyclic(m)
        inv = inverses(ring)
        values = []
        for r in range(1, m):
            z = ring.monomial(r)
            q = ring.mul(z, ring.mul(inv[r], inv[r]))
            w = ring.mul(ring.mul(z, ring.add(ring.number(1), z)),
                         ring.mul(inv[r], ring.mul(inv[r], inv[r])))
            values.append((q, ring.mul(q, q), w, ring.mul(q, w)))
        for s in range(-(m - 1) // 2, (m - 1) // 2 + 1):
            actual = []
            for j in range(4):
                total = ring.zero
                for r, row in enumerate(values, 1):
                    total = ring.add(total, ring.mul(row[j], ring.monomial(r * s)))
                actual.append(ring.rational(total))
            assert tuple(actual) == fourier(m, s), (m, s, actual, fourier(m, s))
            checks += 4
    return checks


def check_root_moments():
    cases = []
    for n, m in [(1, 5), (1, 7), (1, 11), (2, 5), (2, 7),
                 (2, 11), (3, 7), (3, 11), (4, 11), (4, 13), (5, 13), (6, 17)]:
        actual = direct_moments(n, m)
        expected = {}
        for r in range(n + 1):
            H, G = closed(m, r)
            if H:
                expected['d', n - r] = H
            if G and n - r > 0:
                expected['tau', n - r] = G
        assert actual == expected, (n, m, actual, expected)
        cases.append({'seed_grade': n, 'cycle_length': m,
                      'original_three_slot_orbits': len(orbits(m)),
                      'dimension_moments': [str(closed(m, r)[0]) for r in range(n + 1)],
                      'triple_trace_moments': [str(closed(m, r)[1]) for r in range(n)]})
    return cases


def check_arithmetic():
    checks = 0
    for m in (5, 7, 11, 13, 17, 23, 31, 73, 127, 433):
        for r in range(min((m - 1) // 2, 12) + 1):
            h, g = closed(m, r)
            for value in (h, g):
                denominator = value.denominator
                while denominator % m == 0:
                    denominator //= m
                assert denominator == 1
            if r:
                assert g.denominator == 1 and g.numerator % 2 == 0
            elif m % 8 in (1, 7):
                assert neutral.engine.valuation(g, 2) >= 1
            checks += 1
    assert neutral.engine.valuation(closed(5, 0)[1], 2) == 0
    assert neutral.engine.valuation(closed(11, 0)[1], 2) == 0
    return {'exact_tame_and_parity_cases': checks,
            'congruence_condition_negative_controls': [5, 11]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    report = {'status': 'passed',
              'scope': 'actual mode-kernel identities and exact root arithmetic; no holomorphic VOA fixtures',
              'kernel_vs_original_mode_reconstruction': check_kernel(),
              'fourier_moment_comparisons': check_fourier(),
              'original_orbit_moment_cases': check_root_moments(),
              'arithmetic': check_arithmetic()}
    rendered = json.dumps(report, indent=2) + '\n'
    if args.output:
        args.output.write_text(rendered)
    print(json.dumps({'status': report['status'],
                      'kernel_comparisons': report['kernel_vs_original_mode_reconstruction'],
                      'fourier_comparisons': report['fourier_moment_comparisons'],
                      'root_cases': len(report['original_orbit_moment_cases']),
                      'arithmetic': report['arithmetic']}))


if __name__ == '__main__':
    main()
