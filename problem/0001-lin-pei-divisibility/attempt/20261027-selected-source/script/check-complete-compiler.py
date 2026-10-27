#!/usr/bin/env python3
"""Exact full-source compiler normal form and finite locality certificates.

The full-source fixture uses the prescribed tame coefficient algebra, not a VOA
realization. Polynomial identities are checked before any neutral projection.
"""
from fractions import Fraction as F
from functools import cache
from math import comb
from pathlib import Path
import argparse
import hashlib
import json


@cache
def choose(a, k):
    if k < 0:
        return F(0)
    if k == 0:
        return F(1)
    return choose(a, k - 1) * (a - k + 1) / k


def add_scaled(target, source, scalar=1, shift=0):
    for j, value in source.items():
        target[j + shift] = target.get(j + shift, F(0)) + scalar * value
    return {j: v for j, v in target.items() if v}


@cache
def compiler(h, beta, a, cutoff):
    """Direct original mode-word coefficients, indexed by t."""
    s, p = 2 * h - a - 1, h + cutoff + beta
    return tuple(sum(choose(-p, k) * (-1) ** (s + k - t)
                     * comb(s + k, t)
                     for k in range(a + 1) if s + k >= t)
                 for t in range(2 * h))


def full_H(h, beta, kappa):
    """All original endpoints, raised inner inputs and common singular rows."""
    @cache
    def pcoef(a, k):
        return sum((-1) ** s * comb(h + s, s) * choose(a + h, k - s)
                   for s in range(h + 1))

    last_u = 6 * h - 2
    g = [sum((-1) ** s * comb(h + s, s)
             * choose(kappa + beta, h + s + 1 + u)
             for s in range(h + 1)) for u in range(last_u + 1)]
    d = [sum(choose(-kappa - 1, u - v) * g[v] for v in range(u + 1))
         for u in range(last_u + 1)]

    @cache
    def outer(e, t):
        if t < 0 or t > h + e - 1:
            return F(0)
        return sum((-1) ** (u - t) * comb(u, t) * d[u]
                   for u in range(t, h + e))

    @cache
    def inner(a, e, difference):
        j, b = a + h - e - 1, a + 2 * h - e - difference
        return sum(choose(-a - h, k) * (-1) ** (b + k)
                   * choose(j + k, b + k)
                   for k in range(e + 1) if b + k >= 0)

    result = {}
    for a in range(h, 2 * h):
        raised = [(e, pcoef(a, e - h)) for e in range(h, a + 3 * h + 1)
                  if pcoef(a, e - h)]
        for q in list(range(h - kappa)) + list(range(h + 1, 7 * h)):
            x = q + 1 - beta
            endpoint = choose(h + x, h) * choose(h - x, h)
            for qp in range(11 * h):
                value = endpoint if q < h - kappa and q == qp else F(0)
                if q >= h + 1:
                    value += sum(pc * outer(e, q - h - 1) * inner(a, e, qp - q)
                                 for e, pc in raised)
                if value:
                    result[a, q, qp] = value
    return result


def boundary_polynomial(h, start, coefficient=1):
    return {start + i: coefficient * (-1) ** i * comb(2 * h, i)
            for i in range(2 * h + 1)}


def divide_by_locality(polynomial, h):
    """Monic Euclidean division by (z-1)^(2h), in the ordinary z basis."""
    remainder, quotient = dict(polynomial), {}
    divisor = boundary_polynomial(h, 0)
    while remainder and max(remainder) >= 2 * h:
        degree = max(remainder)
        coefficient = remainder[degree]
        quotient[degree - 2 * h] = coefficient
        remainder = add_scaled(remainder, divisor, -coefficient, degree - 2 * h)
    return quotient, remainder


def source_polynomial(h, beta, weighted_rows, q, cutoff):
    answer = {}
    for a, weight in weighted_rows:
        answer = add_scaled(answer, dict(enumerate(compiler(h, beta, a, cutoff))),
                            weight, cutoff + 2 + q)
    return answer


def run_checks():
    local_checks = 0
    bottom_cases = []
    for n, m, kappa in [(1, 5, 1), (1, 5, 2), (2, 5, 2), (2, 7, 1)]:
        h, beta = n * m, F(n, m)
        eps = 2 if m == 2 * n + 1 and kappa == 2 else 1
        mu2, mu3 = h + 1 - 2 * beta, h + eps - 3 * beta
        for qp in [0, 2, 11 * h - 1]:
            minimum = qp + 1 - eps
            reverse_grade = mu2 + qp + h - (h + minimum + beta) - 1
            assert reverse_grade == mu3 - 1
            assert reverse_grade + 1 == mu3
            for a in range(h, 2 * h):
                for cutoff in [minimum, 12 * h]:
                    old = {cutoff + 2 + t: v for t, v in enumerate(compiler(h, beta, a, cutoff)) if v}
                    new = {cutoff + 3 + t: v for t, v in enumerate(compiler(h, beta, a, cutoff + 1)) if v}
                    difference = add_scaled(dict(new), old, -1)
                    predicted = boundary_polynomial(h, cutoff + 2,
                                                    choose(-h - cutoff - beta - 1, a))
                    assert difference == {j: v for j, v in predicted.items() if v}
                    local_checks += 1
        bottom_cases.append({'n': n, 'm': m, 'kappa': kappa, 'epsilon3': eps,
                             'new_module_cutoff': 21 * h - eps - 1,
                             'new_neutral_cutoff': 23 * h - eps - kappa - 2,
                             'minimum_middle_offset': 3 - eps})

    h, beta, kappa, eps = 5, F(1, 5), 1, 1
    rows = full_H(h, beta, kappa)
    groups = {}
    for (a, q, qp), value in rows.items():
        groups.setdefault((q, qp), []).append((a, comb(h - 1, a - h) * value))
    counts = {'complete_groups': 0, 'locality_quotient_coefficients': 0,
              'normal_form_coefficients': 0, 'singular_groups': 0,
              'singular_insertion_reconstructions': 0, 'retained_diagonal_vacuum_rows': 0}
    digest = hashlib.sha256()
    max_j = 0
    diagonal = {}
    for (q, qp), weighted in sorted(groups.items()):
        minimum, old_cutoff = qp + 1 - eps, 12 * h
        first = source_polynomial(h, beta, weighted, q, minimum)
        old = source_polynomial(h, beta, weighted, q, old_cutoff)
        difference = add_scaled(dict(old), first, -1)
        quotient, remainder = divide_by_locality(difference, h)
        assert not remainder
        predicted = {}
        for cutoff in range(minimum, old_cutoff):
            omega = sum(weight * choose(-h - cutoff - beta - 1, a)
                        for a, weight in weighted)
            if omega:
                predicted[cutoff + 2 + q] = omega
        assert quotient == predicted

        j0 = q + qp + 3 - eps
        p0 = h + qp + 1 - eps + beta
        normal = [sum(weight * choose(-p0, r - (2 * h - a - 1))
                      for a, weight in weighted)
                  for r in range(2 * h)]
        expanded = {}
        for r, coefficient in enumerate(normal):
            for t in range(r + 1):
                j = j0 + t
                expanded[j] = expanded.get(j, F(0)) + coefficient * (-1) ** (r - t) * comb(r, t)
        expanded = {j: v for j, v in expanded.items() if v}
        assert first == expanded
        assert j0 >= 1 and max(first) <= 20 * h - eps
        targets = {2 * h - a - 1: weight for a, weight in weighted}
        for k in range(2 * h):
            recovered = sum(normal[r] * choose(p0, k - r) for r in range(k + 1))
            assert recovered == targets.get(k, 0)
            counts['singular_insertion_reconstructions'] += 1
        reduced = {}
        for r, coefficient in enumerate(normal[:-1]):
            for t in range(r + 1):
                j = j0 + t
                reduced[j] = reduced.get(j, F(0)) + coefficient * (-1) ** (r - t) * comb(r, t)
        reduced = {j: v for j, v in reduced.items() if v}
        assert max(reduced) <= 20 * h - eps - 1
        max_j = max(max_j, max(reduced))
        counts['retained_diagonal_vacuum_rows'] += q == qp and bool(normal[-1])
        if q == qp and normal[-1]:
            diagonal[q] = normal[-1]
        for value in normal:
            denom = value.denominator
            while denom % 5 == 0:
                denom //= 5
            assert denom == 1
        digest.update(json.dumps([q, qp, [str(v) for v in normal]], separators=(',', ':')).encode())
        counts['complete_groups'] += 1
        counts['locality_quotient_coefficients'] += len(quotient)
        counts['normal_form_coefficients'] += sum(bool(v) for v in normal)
        counts['singular_groups'] += q >= h + 1

    assert counts['singular_groups'] > 0
    max_physical = h - beta + max_j
    assert max_physical < 21 * h - eps - 1
    max_neutral = 3 * h + max_j - kappa - 1
    assert max_neutral <= 23 * h - eps - kappa - 2
    degree, exponent = 3 * h - kappa - 1, 2 * h - kappa - beta

    def collision(d, q):
        return sum((-1) ** (r - degree + q) * choose(r - 2 * h, r - degree + q)
                   * choose(exponent, r - d)
                   for r in range(max(d, degree - q), degree + 1))

    g = [sum((-1) ** s * comb(h + s, s) * choose(kappa + beta, h + s + 1 + u)
             for s in range(h + 1)) for u in range(2 * h)]
    sigma = [sum(choose(exponent, j - u) * g[u] for u in range(j + 1))
             for j in range(2 * h)]
    primitive, vacuum = {}, {}
    for d in [0, 2]:
        primitive[d] = sum(choose(h + q + 1 - beta, h) * choose(h - q - 1 + beta, h)
                           * collision(d, q) for q in range(h - kappa)) + sigma[2 * h - d - 1]
        vacuum[d] = sum(value * collision(d, q) for q, value in diagonal.items())
    residue = lambda a: a.numerator * pow(a.denominator, -1, 3) % 3
    determinant = vacuum[0] * primitive[2] - vacuum[2] * primitive[0]
    assert [residue(primitive[d]) for d in [0, 2]] == [1, 2]
    assert [residue(vacuum[d]) for d in [0, 2]] == [0, 2]
    assert residue(determinant) == 1
    return {'status': 'passed', 'scope': 'exact original complete-source coefficients; no VOA fixture or universal integrality assumed',
            'one_step_compiler_certificates': local_checks, 'actual_bottom_cases': bottom_cases,
            'full_source_fixture': {'h': h, 'beta': str(beta), 'kappa': kappa,
                'epsilon3': eps, 'nonzero_original_H_rows': len(rows), **counts,
                'max_middle_offset': max_j, 'max_physical_weight': str(max_physical),
                'max_neutral_weight': max_neutral, 'normal_form_sha256': digest.hexdigest(),
                'diagonal_primitive_comparison': {
                    'scope': 'full collision coefficient vectors, not independently assigned VOA values',
                    'primitive_C0_C2_mod3': [residue(primitive[d]) for d in [0, 2]],
                    'diagonal_C0_C2_mod3': [residue(vacuum[d]) for d in [0, 2]],
                    'determinant_mod3': residue(determinant),
                    'exact_primitive_C0_C2': [str(primitive[d]) for d in [0, 2]],
                    'exact_diagonal_C0_C2': [str(vacuum[d]) for d in [0, 2]]}}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = run_checks()
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))
