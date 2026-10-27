#!/usr/bin/env python3
"""Complete source to actual prime-spaced words and exact paired-mode sections.

Checks coefficient identities only. All original physical observations retain
their original dual factors; no independently assigned VOA values are used.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import sys

sys.dont_write_bytecode = True


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def clean(polynomial):
    return {j: value for j, value in polynomial.items() if value}


def newton_to_words(coefficients, start):
    result = {}
    for r, coefficient in enumerate(coefficients):
        for t in range(r + 1):
            j = start + t
            result[j] = result.get(j, F(0)) + coefficient * (-1)**(r - t) * comb(r, t)
    return clean(result)


def words_to_newton(polynomial, start, length):
    assert not polynomial or min(polynomial) >= start
    return [sum(value * comb(j - start, r) for j, value in polynomial.items()
                if j - start >= r) for r in range(length)]


def source_certificate(h, p, eps, q, qp, normal, cg):
    N, start = 2 * h, q + qp + 3 - eps
    assert len(normal) == N
    raw = newton_to_words(normal, start)
    augmented = list(normal)
    locality = F(0)
    if p == 3 and eps == 2:
        locality = normal[N - 2]
        augmented.append(locality)
    whole = newton_to_words(augmented, start)
    if p == 2:
        Q = cg.next_power(h, 2)
        in_window = q + qp <= 8 * h + 5 * Q - 2
    else:
        L = cg.ternary_degree(h)
        in_window = q <= 6 * h + L - 1 and qp <= 10 * h + L - 2
    allowed_outer = q % p == qp % p == 0 and in_window
    sparse = {j: value for j, value in whole.items()
              if allowed_outer and j % p == 0}
    remainder_words = clean({j: (whole.get(j, F(0)) - sparse.get(j, F(0))) / p
                             for j in set(whole) | set(sparse)})
    assert all(cg.valuation(value, p) >= 0 for value in remainder_words.values())
    sparse_newton = words_to_newton(sparse, start, N + 1)
    remainder = words_to_newton(remainder_words, start, N + 1)
    assert newton_to_words(sparse_newton, start) == sparse
    reconstructed = dict(sparse)
    for j, value in newton_to_words(remainder, start).items():
        reconstructed[j] = reconstructed.get(j, F(0)) + p * value
    assert clean(reconstructed) == whole
    # Original highest vacuum coefficient, with its exact original scalar c.
    assert sparse_newton[N - 1] + p * remainder[N - 1] == normal[N - 1]
    assert sparse_newton[N] + p * remainder[N] == locality
    if p == 2 and eps == 1:
        assert sparse_newton[N - 1] == 0
    if allowed_outer and p == 3 and eps == 2:
        assert sparse_newton[N - 1] == N * locality
        assert remainder[N] == 0
    # Check the exact inserted row, not an invented coefficient beyond N-1.
    difference = clean({j: whole.get(j, F(0)) - raw.get(j, F(0))
                        for j in set(whole) | set(raw)})
    expected = newton_to_words([F(0)] * N + [locality], start)
    assert difference == expected
    j_bound = (10 * h + 5 * cg.next_power(h, 2) - 2 if p == 2
               else 18 * h + 2 * cg.ternary_degree(h) - 2)
    assert not sparse or max(sparse) <= j_bound
    return {'sparse': sparse, 'sparse_newton': sparse_newton,
            'remainder': remainder, 'locality_coefficient': locality,
            'max_sparse_middle': max(sparse, default=0)}


def check_template_generators(cg):
    checks = 0
    for h, p, eps in [(5, 2, 1), (21, 2, 2), (7, 3, 1), (10, 3, 2)]:
        N = 2 * h
        template = ([1, 0] if eps == 1 else [1, 1]) if p == 2 else (
            [1, 1, 0] if eps == 1 else [1, 2, 1])
        # A basis of the entire coefficient-template module, not a VOA fixture.
        generators = []
        for start in range(0, N, p):
            vector = [F(0)] * N
            for j in range(min(p, N - start)):
                vector[start + j] = F(template[j])
            generators.append(vector)
        for r in range(N):
            vector = [F(0)] * N
            vector[r] = F(p)
            generators.append(vector)
        for vector in generators:
            source_certificate(h, p, eps, 0, 0, vector, cg)
            checks += 1
        for r in range(N):
            vector = [F(0)] * N
            vector[r] = F(p)
            source_certificate(h, p, eps, 1, 0, vector, cg)
            checks += 1
    return {'scope': 'generators of the whole integral coefficient-template module',
            'exact_polynomial_and_diagonal_certificates': checks,
            'epsilon3_cases': [1, 2]}


def check_complete_sources(cc, cg):
    records = []
    for n, m, kappa, p in [(1, 5, 1, 2), (1, 7, 1, 3), (2, 5, 2, 3)]:
        h, beta = n * m, F(n, m)
        eps = 2 if m == 2 * n + 1 and kappa == 2 else 1
        exact = h == 5 and p == 2
        if exact:
            original = cc.full_H(h, beta, kappa)
            rows = {key: comb(h - 1, key[0] - h) * value for key, value in original.items()}
        else:
            rows = cg.modular_weighted_H(h, beta, kappa, p)
        groups = {}
        for (a, q, qp), value in rows.items():
            groups.setdefault((q, qp), []).append((a, value))
        digest, max_j, diagonal_count = hashlib.sha256(), 0, 0
        for (q, qp), weighted in sorted(groups.items()):
            p0 = h + qp + 1 - eps + beta
            if exact:
                normal = [sum(value * cc.choose(-p0, r - (2 * h - a - 1))
                              for a, value in weighted) for r in range(2 * h)]
                direct = cc.source_polynomial(h, beta, weighted, q, qp + 1 - eps)
                assert direct == newton_to_words(normal, q + qp + 3 - eps)
            else:
                # The full actual modular rows determine the congruence.
                # Their least integer lifts test the universal exact certificate.
                normal = [F(sum(value * cg.binom_mod(-p0, r - (2 * h - a - 1), p)
                                for a, value in weighted) % p) for r in range(2 * h)]
            certificate = source_certificate(h, p, eps, q, qp, normal, cg)
            max_j = max(max_j, certificate['max_sparse_middle'])
            diagonal_count += q == qp and bool(normal[-1])
            digest.update(json.dumps([q, qp,
                sorted((j, str(value)) for j, value in certificate['sparse'].items()),
                [str(v) for v in certificate['remainder']],
                str(certificate['locality_coefficient'])], separators=(',', ':')).encode())
        records.append({'n': n, 'm': m, 'h': h, 'kappa': kappa, 'prime': p,
                        'epsilon3': eps, 'groups_checked': len(groups),
                        'coefficient_scope': ('complete original rational H and B' if exact else
                            'complete actual H and B modulo p; exact universal certificate on residue lifts'),
                        'nonzero_top_diagonal_groups_in_checked_ring': diagonal_count,
                        'max_retained_sparse_middle': max_j,
                        'certificate_sha256': digest.hexdigest()})
    return records


def check_primitive_compiler(cc, cg):
    records = []
    for n, m, kappa, p in [(1, 5, 1, 2), (3, 7, 2, 2),
                            (1, 7, 1, 3), (2, 5, 2, 3)]:
        h, beta = n * m, F(n, m)
        alpha, N = 1 - beta, 2 * h
        g = [sum((-1)**s * comb(h + s, s) * cc.choose(kappa + beta, h + s + 1 + u)
                 for s in range(h + 1)) for u in range(N)]
        sigma = [sum(cc.choose(2 * h - kappa - beta, r - u) * g[u]
                     for u in range(r + 1)) for r in range(N)]
        d = [sum(cc.choose(-kappa - 1, r - u) * g[u]
                 for u in range(r + 1)) for r in range(N)]
        direct = {}
        for r, value in enumerate(sigma):
            for k in range(N - r):
                term = value * cc.choose(-2 * h - alpha, k)
                for t in range(r + k + 1):
                    direct[t] = direct.get(t, F(0)) + term * (-1)**(r + k - t) * comb(r + k, t)
        tau = [sum((-1)**(u - t) * comb(u, t) * d[u] for u in range(t, N))
               for t in range(N)]
        assert direct == dict(enumerate(tau))
        A = {}
        for q in range(h - kappa):
            x = q + 1 - beta
            A[q] = cc.choose(h + x, h) * cc.choose(h - x, h)
        A.update({h + 1 + t: value for t, value in enumerate(tau)})
        A = clean(A)
        sparse = {q: value for q, value in A.items() if q % p == 0}
        rest = {q: value / p for q, value in A.items() if q % p}
        assert all(cg.valuation(value, p) >= 0 for value in rest.values())
        # Actual vacuum-line scalars commute; collect identical unordered products.
        square_checks = 0
        for q in sorted(A):
            for qp in sorted(A):
                if qp < q:
                    continue
                multiplicity = 1 if q == qp else 2
                difference = multiplicity * (A[q] * A[qp]
                    - sparse.get(q, 0) * sparse.get(qp, 0))
                assert cg.valuation(difference, p) >= (2 if p == 2 else 1)
                square_checks += 1
        records.append({'n': n, 'm': m, 'h': h, 'kappa': kappa, 'prime': p,
                        'exact_primitive_compiler_coefficients': N,
                        'nonzero_primitive_pair_rows': len(A),
                        'retained_prime_spaced_rows': len(sparse),
                        'square_coefficient_checks': square_checks,
                        'primitive_square_remainder_factor': p * p if p == 2 else p})
    return records


def polynomial_power(base, exponent):
    answer = [1]
    for _ in range(exponent):
        product = [0] * (len(answer) + len(base) - 1)
        for i, a in enumerate(answer):
            for j, b in enumerate(base):
                product[i + j] += a * b
        answer = product
    return answer


def check_paired_sections():
    records, count, span_checks = [], 0, 0
    for h, p, kappa in [(5, 2, 1), (5, 2, 2), (7, 3, 1), (10, 3, 2)]:
        N = 2 * h
        multiplier = polynomial_power([1] * p, N)
        for l, j in [(0, 0), (0, p), (p, 0), (0, 3 * p), (3 * p, 0)]:
            L, D = 2 * h + j - kappa - 1, 3 * h + j + l - kappa - 1
            residue = (L - 1) % p
            shift = (L - 1 - residue) // p
            M = (D + (p - 1) * N - residue) // p
            assert residue == p - kappa
            assert shift == (2 * h + j - p - 2) // p
            assert M + 1 == ((2 * p + 1) * h + j + l - 1) // p
            assert M < D
            for degree in range(D + 1):
                # Monomial basis P(t)=t^degree proves the whole operator-polynomial identity.
                projected = [multiplier[residue + p * s - degree]
                             if 0 <= residue + p * s - degree < len(multiplier) else 0
                             for s in range(M + 1)]

                def direct(k):
                    ell = k + 1 - L - N + degree
                    return comb(N + ell - 1, ell) if ell >= 0 else 0

                for mode in range(-N, D + N + 3):
                    transformed = 0
                    for s, value in enumerate(projected):
                        ell = mode + s - shift - N
                        if ell >= 0:
                            transformed += value * comb(N + ell - 1, ell)
                    assert direct(p * mode) == transformed
                    count += 1
                for s, value in enumerate(projected):
                    recovered = sum((-1)**(N - i) * comb(N, i)
                                    * direct(p * (shift + i - s)) for i in range(N + 1))
                    assert recovered == value
                    span_checks += 1
            records.append({'h': h, 'prime': p, 'kappa': kappa, 'output_l': l,
                            'input_j': j, 'original_collision_rows': D + 1,
                            'exact_prime_section_rows': M + 1,
                            'selected_polynomial_residue': residue,
                            'integer_prefix_shift': shift})
    return {'scope': 'full monomial basis of the proved polynomial carrier, not a VOA realization',
            'independent_infinity_expansion_comparisons': count,
            'integral_span_inverse_checks': span_checks, 'cases': records}


def determinant_bareiss(matrix):
    matrix = [list(row) for row in matrix]
    previous = 1
    for k in range(len(matrix) - 1):
        pivot = matrix[k][k]
        assert pivot
        for i in range(k + 1, len(matrix)):
            for j in range(k + 1, len(matrix)):
                numerator = matrix[i][j] * pivot - matrix[i][k] * matrix[k][j]
                assert numerator % previous == 0
                matrix[i][j] = numerator // previous
            matrix[i][k] = 0
        previous = pivot
    return matrix[-1][-1]


def check_sampling_and_ward(cc, cg):
    samples = []
    for N, p in [(10, 2), (14, 3), (20, 3)]:
        matrix = [[comb(p * i, r) if r <= p * i else 0 for r in range(N)]
                  for i in range(N)]
        determinant = determinant_bareiss(matrix)
        assert determinant == p**(N * (N - 1) // 2)
        samples.append({'length': N, 'prime': p,
                        'exact_sampling_determinant': str(determinant),
                        'valuation': N * (N - 1) // 2})
    ward_checks = 0
    for p in (2, 3):
        for d in range(1, 2 * p + 1):
            for step in (-2, -1, 0, 1, 2):
                for s in range(p):
                    difference = cc.choose(d + s - 1 + p * step, s) - cc.choose(d + s - 1, s)
                    assert cg.valuation(difference, p) >= 1
                    ward_checks += 1
                difference = cc.choose(d + p - 1 + p * step, p) - cc.choose(d + p - 1, p)
                assert cg.residue(difference, p) == step % p
                assert comb(p * (step + 3) + 1, 3) % p == (step + 3) % p
                ward_checks += 2
    return {'sampling_lattice_checks': samples,
            'actual_divided_translation_coefficient_checks': ward_checks,
            'scope': 'coefficient obstruction only; no value or integrality assigned to the actual states'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--support-dir', type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    cc = load_module('complete_compiler_support', args.support_dir / 'check-complete-compiler.py')
    cg = load_module('source_congruence_support', args.support_dir / 'check-complete-source-congruences.py')
    result = {'status': 'passed',
              'scope': 'actual original coefficient compiler and integral paired-mode identities; no VOA fixture or universal valuation assertion',
              'template_certificates': check_template_generators(cg),
              'complete_source_word_certificates': check_complete_sources(cc, cg),
              'primitive_full_compiler': check_primitive_compiler(cc, cg),
              'exact_paired_mode_sections': check_paired_sections(),
              'retained_obstructions': check_sampling_and_ward(cc, cg)}
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
