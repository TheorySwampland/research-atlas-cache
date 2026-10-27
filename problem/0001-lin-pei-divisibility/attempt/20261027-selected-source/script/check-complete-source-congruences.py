#!/usr/bin/env python3
"""Exact complete-source carry filtration and parity checks; no VOA fixture.

The existing complete compiler supplies the independent original H calculation.
This checker reconstructs it by the literal inner-kernel summands, keeps the
complete outer singular series, and checks every full normal-form coefficient.
"""
from fractions import Fraction as F
from functools import cache
from math import comb
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import sys

sys.dont_write_bytecode = True


@cache
def choose(a, k):
    if k < 0:
        return F(0)
    result = F(1)
    for i in range(k):
        result = result * (a - i) / (i + 1)
    return result


def valuation(a, p):
    a = F(a)
    if not a:
        return 10**9
    n, d, result = abs(a.numerator), a.denominator, 0
    while n % p == 0:
        n //= p
        result += 1
    while d % p == 0:
        d //= p
        result -= 1
    return result


def residue(a, p):
    a = F(a)
    return a.numerator * pow(a.denominator, -1, p) % p


def carry_count(a, b, p):
    answer = carry = 0
    while a or b or carry:
        carry = (a % p + b % p + carry) // p
        answer += carry
        a //= p
        b //= p
    return answer


def next_power(h, p):
    answer = p
    while answer <= h:
        answer *= p
    return answer


def ternary_degree(h):
    digits, value = [], h
    while value:
        digits.append(value % 3)
        value //= 3
    twos = [i for i, d in enumerate(digits) if d == 2]
    if not twos:
        return h
    k = max(twos)
    return (sum(digits[i] * 3**i for i in range(k + 1, len(digits)))
            + sum((2 - digits[i]) * 3**i for i in range(k)))


@cache
def binom_mod(a, k, p):
    if k < 0:
        return 0
    if not k:
        return 1
    a = F(a)
    modulus = next_power(k, p)
    top = a.numerator * pow(a.denominator, -1, modulus) % modulus
    answer = 1
    while k:
        ai, ki = top % p, k % p
        if ki > ai:
            return 0
        answer = answer * comb(ai, ki) % p
        top //= p
        k //= p
    return answer


def check_integer_filtration():
    carry_checks = degree_checks = dyadic_polynomial_checks = 0
    for h in range(1, 129):
        coefficients = [(-1)**j * comb(h + j, j) for j in range(h + 1)]
        for p in (2, 3):
            carries = [carry_count(h, j, p) for j in range(h + 1)]
            for j, b in enumerate(coefficients):
                assert valuation(b, p) == carries[j]
                carry_checks += 1
            for precision in range(1, 5):
                literal = max(j for j, b in enumerate(coefficients)
                              if b % p**precision)
                predicted = max(j for j, v in enumerate(carries) if v < precision)
                assert literal == predicted
                degree_checks += 1
            degree = max(j for j, b in enumerate(coefficients) if b % p)
            assert degree == (next_power(h, 2) - h - 1 if p == 2
                              else ternary_degree(h))
        if h <= 32:
            Q = next_power(h, 2)
            for a in (h, 2 * h - 1):
                for k in range(a + 2 * h + 1):
                    literal = sum(b * comb(a + h, k - j)
                                  for j, b in enumerate(coefficients)
                                  if 0 <= k - j <= a + h)
                    predicted = comb(a + Q - 1, k) if k <= a + Q - 1 else 0
                    assert (literal - predicted) % 2 == 0
                    dyadic_polynomial_checks += 1
    return {'h_range': [1, 128], 'prime_power_precisions': [1, 2, 3, 4],
            'independent_carry_valuation_checks': carry_checks,
            'prime_power_degree_checks': degree_checks,
            'direct_inner_star_polynomial_checks': dyadic_polynomial_checks}


def check_physical_parity_kernels():
    answer = []
    for n, m, kappa in [(1, 5, 1), (1, 5, 2), (1, 7, 1),
                        (3, 7, 2), (1, 431, 1), (1, 433, 1)]:
        h, beta = n * m, F(n, m)
        eps = 2 if m == 2 * n + 1 and kappa == 2 else 1
        assert h % 2 == 1
        b = [(s, comb(h + s, s) % 2) for s in range(h + 1)]
        active = [s for s, value in b if value]
        assert all(s % 2 == 0 for s in active)
        last = 6 * h - 2
        g = [sum(binom_mod(kappa + beta, h + s + 1 + u, 2)
                 for s in active) % 2 for u in range(last + 1)]
        # Independent short recurrence for the COMPLETE quotient G/(1+z)^(k+1).
        d = []
        for u, value in enumerate(g):
            d.append((value - sum(comb(kappa + 1, j) * d[u - j]
                                  for j in range(1, min(kappa + 1, u) + 1))) % 2)
        assert all(d[u] == 0 for u in range(1, len(d), 2))
        for q in range(h - kappa):
            x = q + 1 - beta
            if q % 2:
                assert binom_mod(h + x, h, 2) * binom_mod(h - x, h, 2) == 0
        a_values = [a for a in range(h, 2 * h) if comb(h - 1, a - h) % 2]
        assert all(a % 2 for a in a_values)
        normal_checks = 0
        for a in a_values:
            s = 2 * h - a - 1
            for qp in sorted({0, 2, 2 * (h // 2), 2 * h, 10 * h}):
                p0 = h + qp + 1 - eps + beta
                for r in range(0, 2 * h, 2):
                    even = binom_mod(-p0, r - s, 2)
                    odd = binom_mod(-p0, r + 1 - s, 2)
                    assert (odd == 0) if eps == 1 else (even == odd)
                    normal_checks += 1
        Q = next_power(h, 2)
        # Full possible inner compiler support, before using any outer d zero.
        max_e_plus_k = 0
        for a in range(h, 2 * h):
            A = a + h
            E = A + Q - 1
            admissible = [k for k in range(E + 1) if not ((A - 1) & k)]
            assert admissible
            max_e_plus_k = max(max_e_plus_k, E + max(admissible))
            assert E + max(admissible) <= 5 * Q - 1
        assert max_e_plus_k == 5 * Q - 1
        answer.append({'n': n, 'm': m, 'h': h, 'kappa': kappa, 'epsilon3': eps,
                       'complete_outer_d_coefficients': len(d),
                       'odd_d_coefficients_all_zero_mod2': True,
                       'last_compiler_parity_checks': normal_checks,
                       'next_dyadic_power': Q,
                       'max_inner_e_plus_k': max_e_plus_k,
                       'dyadic_neutral_support_bound': 13 * h + 5 * Q - 2 - eps - kappa})
    return answer


def full_kernel_components(h, beta, kappa):
    last = 6 * h - 2
    g = [sum((-1)**s * comb(h + s, s)
             * choose(kappa + beta, h + s + 1 + u)
             for s in range(h + 1)) for u in range(last + 1)]
    d = [sum(choose(-kappa - 1, u - v) * g[v] for v in range(u + 1))
         for u in range(last + 1)]

    @cache
    def outer(e, t):
        return sum((-1)**(u - t) * comb(u, t) * d[u]
                   for u in range(t, h + e))

    @cache
    def inner(a, e, delta):
        b, top = a + 2 * h - e - delta, a + h - e - 1
        return sum(choose(-a - h, k) * (-1)**(b + k)
                   * choose(top + k, b + k)
                   for k in range(e + 1) if b + k >= 0)

    components = [{} for _ in range(h + 1)]
    for a in range(h, 2 * h):
        A = a + h
        for e in range(h, a + 3 * h + 1):
            weights = [(j, comb(A, e - h - j)) for j in range(h + 1)
                       if 0 <= e - h - j <= A]
            for q in range(h + 1, 2 * h + e + 1):
                tau = outer(e, q - h - 1)
                if not tau:
                    continue
                for qp in range(q + a + 2 * h + 1):
                    ii = inner(a, e, qp - q)
                    if not ii:
                        continue
                    value = tau * ii
                    key = a, q, qp
                    for j, weight in weights:
                        components[j][key] = components[j].get(key, F(0)) + weight * value
    return [{key: value for key, value in row.items() if value} for row in components]


def modular_weighted_H(h, beta, kappa, p):
    """Direct original complete formula, reduced exactly in F_p, no row theorem."""
    b = [(-1)**s * comb(h + s, s) % p for s in range(h + 1)]
    last = 6 * h - 2
    g = [sum(b[s] * binom_mod(kappa + beta, h + s + 1 + u, p)
             for s in range(h + 1)) % p for u in range(last + 1)]
    d = [sum(binom_mod(-kappa - 1, u - v, p) * g[v]
             for v in range(u + 1)) % p for u in range(last + 1)]

    @cache
    def tau(e, t):
        if not 0 <= t <= h + e - 1:
            return 0
        return sum((-1)**(u - t) * comb(u, t) * d[u]
                   for u in range(t, h + e)) % p

    @cache
    def inner(a, e, delta):
        low, top = a + 2 * h - e - delta, a + h - e - 1
        return sum(binom_mod(-a - h, k, p) * (-1)**(low + k)
                   * binom_mod(top + k, low + k, p)
                   for k in range(e + 1) if low + k >= 0) % p

    result = {}
    for a in range(h, 2 * h):
        gamma = comb(h - 1, a - h) % p
        if not gamma:
            continue
        raised = [(e, sum(b[s] * binom_mod(a + h, e - h - s, p)
                          for s in range(h + 1)) % p)
                  for e in range(h, a + 3 * h + 1)]
        raised = [(e, value) for e, value in raised if value]
        for q in range(7 * h):
            x = q + 1 - beta
            endpoint = binom_mod(h + x, h, p) * binom_mod(h - x, h, p) % p
            for qp in range(11 * h):
                value = endpoint if q < h - kappa and q == qp else 0
                value += sum(value * tau(e, q - h - 1) * inner(a, e, qp - q)
                             for e, value in raised if tau(e, q - h - 1))
                value = value * gamma % p
                if value:
                    result[a, q, qp] = value
    return result


def check_ternary_complete_rows():
    answer = []
    for n, m, kappa in [(1, 7, 1), (2, 5, 2), (1, 433, 1), (2, 431, 1)]:
        h, beta = n * m, F(n, m)
        eps = 2 if m == 2 * n + 1 and kappa == 2 else 1
        assert h % 3 == 1 and residue(beta, 3) == 1
        H = (h - 1) // 3
        b = [(-1)**s * comb(h + s, s) % 3 for s in range(h + 1)]
        for s, value in enumerate(b):
            predicted = ((-1)**(s // 3) * comb(H + s // 3, s // 3) % 3
                         if s % 3 in (0, 1) else 0)
            assert value == predicted
        last = 6 * h - 2
        active = [(s, value) for s, value in enumerate(b) if value]
        g = [sum(value * binom_mod(kappa + beta, h + s + 1 + u, 3)
                 for s, value in active) % 3 for u in range(last + 1)]
        d = []
        for u, value in enumerate(g):
            d.append((value - sum(comb(kappa + 1, j) * d[u - j]
                                  for j in range(1, min(kappa + 1, u) + 1))) % 3)
        for u in range(0, len(d), 3):
            assert d[u] == d[u + 1]
            if u + 2 < len(d):
                assert d[u + 2] == 0
        for q in range(h - kappa):
            x = q + 1 - beta
            if q % 3:
                assert binom_mod(h + x, h, 3) * binom_mod(h - x, h, 3) % 3 == 0
        a_values = [a for a in range(h, 2 * h) if comb(h - 1, a - h) % 3]
        assert all(a % 3 == 1 for a in a_values)
        template_checks = 0
        template = (1, 1, 0) if eps == 1 else (1, 2, 1)
        for a in a_values:
            s = 2 * h - a - 1
            for qp in sorted({0, 3, 3 * (h // 3), 3 * h, 9 * h}):
                p0 = h + qp + 1 - eps + beta
                for r in range(0, 2 * h, 3):
                    base = binom_mod(-p0, r - s, 3)
                    for v in range(min(3, 2 * h - r)):
                        assert binom_mod(-p0, r + v - s, 3) == template[v] * base % 3
                        template_checks += 1
        entry = {'n': n, 'm': m, 'h': h, 'kappa': kappa, 'epsilon3': eps,
                 'complete_outer_d_coefficients': len(d),
                 'complete_outer_d_template_mod3': [1, 1, 0],
                 'last_compiler_template_mod3': list(template),
                 'last_compiler_template_checks': template_checks,
                 'auxiliary_m_mod144': m % 144}
        if h <= 10:
            rows = modular_weighted_H(h, beta, kappa, 3)
            groups = {}
            for (a, q, qp), value in rows.items():
                assert a % 3 == 1 and q % 3 == qp % 3 == 0
                groups.setdefault((q, qp), []).append((a, value))
            digest, normal_count = hashlib.sha256(), 0
            for (q, qp), weighted in sorted(groups.items()):
                p0 = h + qp + 1 - eps + beta
                normal = [sum(value * binom_mod(-p0, r - (2 * h - a - 1), 3)
                              for a, value in weighted) % 3 for r in range(2 * h)]
                for r in range(0, 2 * h, 3):
                    for v in range(min(3, 2 * h - r)):
                        assert normal[r + v] == template[v] * normal[r] % 3
                normal_count += sum(bool(v) for v in normal)
                digest.update(json.dumps([q, qp, normal], separators=(',', ':')).encode())
            entry.update({'full_weighted_H_nonzero_rows_mod3': len(rows),
                          'full_normal_groups_mod3': len(groups),
                          'nonzero_normal_coefficients_mod3': normal_count,
                          'full_mod3_normal_sha256': digest.hexdigest()})
        answer.append(entry)
    return answer


def check_selected_auxiliary_prime_unit_rows():
    """Literal original k/u sums at m=433; no diagonal shortcut is assumed."""
    h, beta, kappa, a = 433, F(1, 433), 1, 865
    A = a + h
    result = []
    for p, q, expected_e in [(2, 848, 1457), (3, 1026, 1891)]:
        b = [(-1)**j * comb(h + j, j) % p for j in range(h + 1)]
        power = [binom_mod(A, k, p) for k in range(A + 1)]
        # The complete original star polynomial, including every b_j.
        pc = [0] * (A + h + 1)
        for j, bj in enumerate(b):
            if bj:
                for k, value in enumerate(power):
                    if value:
                        pc[j + k] = (pc[j + k] + bj * value) % p
        raised = [(h + k, value) for k, value in enumerate(pc) if value]
        last = 6 * h - 2
        g = [sum(value * binom_mod(kappa + beta, h + j + 1 + u, p)
                 for j, value in enumerate(b) if value) % p
             for u in range(last + 1)]
        d = []
        for u, value in enumerate(g):
            d.append((value - sum(comb(kappa + 1, k) * d[u - k]
                                  for k in range(1, min(kappa + 1, u) + 1))) % p)
        contributions = []
        t, total = q - h - 1, 0
        for e, value in raised:
            tau = sum((-1)**(u - t) * binom_mod(u, t, p) * d[u]
                      for u in range(t, h + e)) % p
            low, top = a + 2 * h - e, a + h - e - 1
            # Literal formula (4), with every legal k, at Delta=0.
            inner = sum(binom_mod(-a - h, k, p) * (-1)**(low + k)
                        * binom_mod(top + k, low + k, p)
                        for k in range(e + 1) if low + k >= 0) % p
            contribution = value * tau * inner % p
            total = (total + contribution) % p
            contributions.append({'e': e, 'p_coefficient': value,
                                  'full_tau': tau, 'full_inner_I': inner,
                                  'source_contribution': contribution})
        assert total == 1
        assert [v['e'] for v in contributions if v['source_contribution']] == [expected_e]
        assert comb(h - 1, a - h) == 1 and 2 * h - a - 1 == 0
        result.append({'n': 1, 'm': 433, 'm_mod144': 1, 'h': h,
                       'beta': str(beta), 'kappa': kappa, 'epsilon3': 1,
                       'prime': p, 'q': q, 'q_prime': q, 'normal_r': 0,
                       'a': a, 'original_gamma_a': 1,
                       'original_raised_weight_count': len(pc),
                       'nonzero_raised_coefficients_mod_p': len(raised),
                       'complete_outer_d_coefficients': len(d),
                       'exact_B0_mod_p': total,
                       'literal_raised_contributions_mod_p': contributions,
                       'scope': 'complete original B0=H_(2h-1) coefficient under the selected auxiliary-prime congruence; no VOA observation value assigned'})
    return result


def check_full_fixture(reference):
    h, beta, kappa, eps = 5, F(1, 5), 1, 1
    original = reference.full_H(h, beta, kappa)
    components = full_kernel_components(h, beta, kappa)
    rebuilt = {}
    for a in range(h, 2 * h):
        for q in range(h - kappa):
            x = q + 1 - beta
            rebuilt[a, q, q] = choose(h + x, h) * choose(h - x, h)
    component_records = []
    for j, component in enumerate(components):
        b = (-1)**j * comb(h + j, j)
        for (a, q, qp), value in component.items():
            assert q <= a + 4 * h + j
            assert qp <= q + a + 2 * h
            rebuilt[a, q, qp] = rebuilt.get((a, q, qp), F(0)) + b * value
        component_records.append({'kernel_index': j, 'exact_kernel_coefficient': b,
                                  'v2': valuation(b, 2), 'v3': valuation(b, 3),
                                  'nonzero_component_H_rows': len(component),
                                  'module_bound': 19 * h + 2 * j - 2 - eps,
                                  'neutral_bound': 21 * h + 2 * j - 3 - eps - kappa})
    rebuilt = {key: value for key, value in rebuilt.items() if value}
    assert rebuilt == original
    modular_reference_checks = {}
    for p in (2, 3):
        reduced = {key: residue(comb(h - 1, key[0] - h) * value, p)
                   for key, value in original.items()
                   if residue(comb(h - 1, key[0] - h) * value, p)}
        assert modular_weighted_H(h, beta, kappa, p) == reduced
        modular_reference_checks[p] = len(reduced)
    groups = {}
    for (a, q, qp), value in original.items():
        weighted = comb(h - 1, a - h) * value
        groups.setdefault((q, qp), []).append((a, weighted))
        assert qp <= q + a + 2 * h
        if residue(weighted, 2):
            assert a % 2 == 1 and q % 2 == qp % 2 == 0
    Q = next_power(h, 2)
    L3 = ternary_degree(h)
    digest = hashlib.sha256()
    unit_counts, max_middle = {2: 0, 3: 0}, {2: 0, 3: 0}
    min_top_v2 = 10**9
    normal_count = content_checks = top_count = 0
    actual_middle = 0
    for (q, qp), weighted in sorted(groups.items()):
        p0 = h + qp + 1 - eps + beta
        normal = [sum(value * choose(-p0, r - (2 * h - a - 1))
                      for a, value in weighted) for r in range(2 * h)]
        for p in (2, 3):
            assert min(valuation(value, p) for a, value in weighted) == min(
                valuation(value, p) for value in normal)
            content_checks += 1
        for r, value in enumerate(normal):
            normal_count += bool(value)
            if r < 2 * h - 1 and value:
                actual_middle = max(actual_middle, q + qp + 3 - eps + r)
            for p in (2, 3):
                if residue(value, p):
                    unit_counts[p] += 1
                    if r < 2 * h - 1:
                        max_middle[p] = max(max_middle[p], q + qp + 3 - eps + r)
                    if p == 2:
                        assert q % 2 == qp % 2 == r % 2 == 0
                        assert q + qp <= 8 * h + 5 * Q - 2
                    else:
                        assert q <= 6 * h + L3 - 1
                        assert qp <= 10 * h + L3 - 2
        if q == qp and normal[-1]:
            min_top_v2 = min(min_top_v2, valuation(normal[-1], 2))
            assert valuation(normal[-1], 2) >= 1
            top_count += 1
        digest.update(json.dumps([q, qp, [str(v) for v in normal]], separators=(',', ':')).encode())
    witness = original[9, 6, 6]
    assert witness == F(86007269689576681572081264002452759, 5**47)
    assert [residue(witness, p) for p in (2, 3)] == [1, 2]
    return {'h': h, 'beta': str(beta), 'kappa': kappa, 'epsilon3': eps,
            'original_H_rows': len(original), 'reconstruction_is_exact': True,
            'independent_modular_H_comparisons': modular_reference_checks,
            'kernel_components': component_records,
            'complete_normal_form_groups': len(groups),
            'nonzero_normal_form_coefficients': normal_count,
            'coefficient_ideal_valuation_checks': content_checks,
            'normal_form_sha256': digest.hexdigest(),
            'unit_normal_coefficients': unit_counts,
            'retained_nonzero_top_diagonal_rows': top_count,
            'minimum_top_diagonal_coefficient_v2': min_top_v2,
            'rational_max_middle_offset': actual_middle,
            'unit_normal_max_middle_offset': max_middle,
            'rational_neutral_bound': 23 * h - 3 - eps - kappa,
            'dyadic_neutral_bound': 13 * h + 5 * Q - 2 - eps - kappa,
            'ternary_neutral_bound': 21 * h + 2 * L3 - 3 - eps - kappa,
            'retained_actual_unit_row': {'q': 6, 'q_prime': 6, 'r': 0,
                'a': 9, 'exact_B0': str(witness), 'residues_mod_2_3': [1, 2],
                'scope': 'complete singular coefficient in the specified carrier, not an assigned VOA value'}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--support-dir', type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    path = args.support_dir / 'check-complete-compiler.py'
    spec = importlib.util.spec_from_file_location('complete_compiler_reference', path)
    reference = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reference)
    result = {'status': 'passed',
              'scope': 'literal complete-source coefficients, all singular and raised rows retained; no universal integrality or VOA realization asserted',
              'integer_filtration': check_integer_filtration(),
              'physical_parity_kernels': check_physical_parity_kernels(),
              'physical_ternary_kernels_and_full_rows': check_ternary_complete_rows(),
              'selected_auxiliary_prime_unit_rows': check_selected_auxiliary_prime_unit_rows(),
              'full_source_fixture': check_full_fixture(reference)}
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
