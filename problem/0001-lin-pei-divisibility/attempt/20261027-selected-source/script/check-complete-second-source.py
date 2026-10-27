#!/usr/bin/env python3
"""Exact coefficient and rectangular-trace checks for complete second extraction.

These finite matrices and free words test the universal algebraic identities;
they are not VOA realizations or independently assigned actual observations.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
import json
from math import comb
from pathlib import Path
from random import Random
import sys

sys.dont_write_bytecode = True


def choose(n, k):
    if k < 0:
        return 0
    return (-1) ** k * comb(k - n - 1, k) if n < 0 else comb(n, k) if k <= n else 0


def nu(h, s, ell):
    return (choose(4 * h - 1, s + ell + 1)
            + (-1) ** s * choose(4 * h - 1, ell)
            + (-1) ** ell * choose(4 * h - 1, s))


def clean(values):
    return {key: coefficient for key, coefficient in values.items() if coefficient}


def coefficient_and_free_word_checks(h):
    """Keep the two matrix factors in their original order and the total minus."""
    literal = defaultdict(int)
    mixed_support = []
    for a in range(4 * h + 1):
        b = 4 * h - a
        left = {(('M', s)): choose(a - 1, s) for s in range(2 * h)}
        right = {(('N', ell)): choose(b - 1, ell) for ell in range(h)}
        if a <= h:
            left['U', a] = 1
        if b <= 2 * h:
            right['V', b] = 1
        assert not (a <= h and b <= 2 * h)
        for x, cx in left.items():
            for y, cy in right.items():
                literal[x, y] -= cx * cy
        mixed_support.append([a, b, a <= h, b <= 2 * h])
    compiled = defaultdict(int)
    coefficient_count = 0
    for s in range(2 * h):
        for ell in range(h):
            direct = sum(choose(a - 1, s) * choose(4 * h - a - 1, ell)
                         for a in range(4 * h + 1))
            assert direct == nu(h, s, ell)
            interior = sum(choose(a - 1, s) * choose(4 * h - a - 1, ell)
                           for a in range(1, 4 * h))
            assert interior == choose(4 * h - 1, s + ell + 1)
            compiled[('M', s), ('N', ell)] -= nu(h, s, ell)
            coefficient_count += 1
    for a in range(h + 1):
        for ell in range(h):
            compiled[('U', a), ('N', ell)] -= choose(4 * h - a - 1, ell)
    for b in range(2 * h + 1):
        for s in range(2 * h):
            compiled[('M', s), ('V', b)] -= choose(4 * h - b - 1, s)
    literal, compiled = clean(literal), clean(compiled)
    assert literal == compiled
    assert not any(x[0] == 'U' and y[0] == 'V' for x, y in literal)
    # Two original endpoint sums are independently necessary.
    assert nu(h, 0, 0) == 4 * h + 1
    assert nu(h, 0, 0) != 4 * h - 1
    # The actual b=2h boundary is part of the retained second rectangular row.
    boundary = {key: value for key, value in compiled.items() if key[1] == ('V', 2 * h)}
    assert boundary and boundary[('M', 0), ('V', 2 * h)] == -1
    assert {key: value for key, value in compiled.items() if key not in boundary} != literal
    # The global minus is part of the actual extractor, not a matrix convention.
    assert {key: -value for key, value in compiled.items()} != literal
    return {'formal_coefficient_h': h, 'complete_nu_coefficients': coefficient_count,
            'exact_free_word_coefficients': len(compiled),
            'retained_U_support': [0, h], 'retained_V_support': [0, 2 * h],
            'forbidden_UV_terms': 0,
            'b_2h_boundary_coefficients': [boundary[('M', s), ('V', 2 * h)] for s in range(2 * h)],
            'vacuum_endpoint_coefficient_nu00': nu(h, 0, 0),
            'negative_controls': ['remove both sum endpoints', 'drop b=2h V boundary',
                                  'reverse the total second-extractor sign']}


def anchor_inverse(shift, count):
    # First use forward differences in k, then invert the shift Vandermonde.
    direct = [[choose(shift + k, s) for s in range(count)] for k in range(count)]
    inverse = [[sum(choose(-shift, t - s) * (-1) ** (t - k) * choose(t, k)
                    for t in range(max(s, k), count))
                for k in range(count)] for s in range(count)]
    assert all(type(entry) is int for row in inverse for entry in row)
    for i in range(count):
        for j in range(count):
            assert sum(direct[i][k] * inverse[k][j] for k in range(count)) == int(i == j)
            assert sum(inverse[i][k] * direct[k][j] for k in range(count)) == int(i == j)
    # Verify the unit determinant by integral row differencing, with no division.
    differences = [[sum((-1) ** (t - k) * choose(t, k) * direct[k][s]
                        for k in range(t + 1)) for s in range(count)] for t in range(count)]
    assert all(differences[t][s] == choose(shift, s - t) for t in range(count) for s in range(count))
    assert all(differences[t][t] == 1 for t in range(count))
    assert all(differences[t][s] == 0 for t in range(count) for s in range(t))
    return {'shift': shift, 'number_of_anchors': count, 'forward_shift_matrix': direct,
            'exact_integer_inverse': inverse, 'determinant': 1}


def anchor_checks(h):
    first = anchor_inverse(h, 2 * h)
    first['actual_anchor_grades'] = [h + 1, 3 * h]
    second = anchor_inverse(2 * h, h)
    second['actual_anchor_grades'] = [2 * h + 1, 3 * h]
    return {'C_moment_reconstruction': first, 'R_moment_reconstruction': second,
            'scope': 'integer identity on the original trace anchors; no divided source relation'}


def poly_add(A, B):
    out = dict(A)
    for degree, coefficient in B.items():
        out[degree] = out.get(degree, F(0)) + coefficient
    return clean(out)


def poly_scale(A, coefficient):
    return clean({degree: coefficient * value for degree, value in A.items()})


def poly_mul(A, B):
    out = defaultdict(F)
    for d, a in A.items():
        for e, b in B.items():
            out[d + e] += a * b
    return clean(out)


def binomial_polynomial(shift, slope, degree):
    answer = {0: F(1)}
    for k in range(degree):
        answer = poly_mul(answer, {0: F(shift - k, k + 1), 1: F(slope, k + 1)})
    return answer


def odd_polynomial_checks(h):
    count = h // 2
    # Check the exact coefficient adjunction on the entire original basis.
    adjunction = [[(-1) ** (ell + 1) * choose(2 * h - ell - 2, t - ell)
                   for t in range(h)] for ell in range(h)]
    for t in range(h):
        reflected = binomial_polynomial(2 * h - 2, -1, t)
        expansion = {}
        for ell in range(t + 1):
            expansion = poly_add(expansion, poly_scale(binomial_polynomial(0, 1, ell),
                                 (-1) ** ell * choose(2 * h - ell - 2, t - ell)))
        assert reflected == expansion
    assert product(adjunction, adjunction) == identity(h)
    # Integer odd basis B_j(x), with the actual values x=1,...,count.
    values = [[choose(k + j - 1, 2 * j - 1) for j in range(1, count + 1)]
              for k in range(1, count + 1)]
    values_inverse = [[int(i == j) for j in range(count)] for i in range(count)]
    for i in range(count):
        assert values[i][i] == 1
        assert all(values[i][j] == 0 for j in range(i + 1, count))
        for j in range(count):
            values_inverse[i][j] -= sum(values[i][k] * values_inverse[k][j] for k in range(i))
    assert product(values_inverse, values) == product(values, values_inverse) == identity(count)
    for j in range(1, count + 1):
        B = binomial_polynomial(j - 1, 1, 2 * j - 1)
        reflected = binomial_polynomial(j - 1, -1, 2 * j - 1)
        assert reflected == poly_scale(B, -1)
    # Q_(h+k) is an evaluation of the reconstructed polynomial, not R_(h+k).
    evaluations = [[choose(h + k - 1, ell) for ell in range(h)] for k in range(1, count + 1)]
    D_from_N = product(values_inverse, evaluations)
    N_from_D = [[choose(j - h, 2 * j - 1 - ell) for j in range(1, count + 1)]
                for ell in range(h)]
    assert product(D_from_N, N_from_D) == identity(count)
    assert product(adjunction, N_from_D) == N_from_D
    assert all(F(value).denominator == 1 for row in D_from_N + N_from_D for value in row)
    for j in range(1, count + 1):
        actual = binomial_polynomial(j - h - 1, 1, 2 * j - 1)
        expansion = {}
        for ell in range(h):
            expansion = poly_add(expansion, poly_scale(binomial_polynomial(-1, 1, ell),
                                 N_from_D[ell][j - 1]))
        assert actual == expansion
    # Integer identities show that the actual +1 eigenspace is exactly this
    # odd-polynomial space; no divided projector is used for reconstruction.
    projection = product(N_from_D, D_from_N)
    assert product(projection, projection) == projection
    remainder = [[int(i == j) - projection[i][j] for j in range(h)] for i in range(h)]
    plus = [[int(i == j) + adjunction[i][j] for j in range(h)] for i in range(h)]
    assert product(remainder, plus) == [[F(0) for _ in range(h)] for _ in range(h)]

    nu_odd = [[sum(N_from_D[ell][j - 1] * nu(h, s, ell) for ell in range(h))
               for j in range(1, count + 1)] for s in range(2 * h)]
    for s in range(2 * h):
        for j in range(1, count + 1):
            direct = sum(choose(a - 1, s) * choose(3 * h - a + j - 1, 2 * j - 1)
                         for a in range(4 * h + 1))
            assert direct == nu_odd[s][j - 1]
    literal, compiled = defaultdict(int), defaultdict(int)
    for a in range(4 * h + 1):
        b = 4 * h - a
        left = {('M', s): choose(a - 1, s) for s in range(2 * h)}
        right = {('D', j): choose(b - h + j - 1, 2 * j - 1) for j in range(1, count + 1)}
        if a <= h:
            left['U', a] = 1
        if b <= 2 * h:
            right['V', b] = 1
        for x, cx in left.items():
            for y, cy in right.items():
                literal[x, y] -= cx * cy
    for s in range(2 * h):
        for j in range(1, count + 1):
            compiled[('M', s), ('D', j)] -= nu_odd[s][j - 1]
    for a in range(h + 1):
        for j in range(1, count + 1):
            compiled[('U', a), ('D', j)] -= choose(3 * h - a + j - 1, 2 * j - 1)
    for b in range(2 * h + 1):
        for s in range(2 * h):
            compiled[('M', s), ('V', b)] -= choose(4 * h - b - 1, s)
    assert clean(literal) == clean(compiled)
    return {'formal_coefficient_h': h, 'original_coefficient_count': h,
            'odd_basis_count': count, 'complete_adjunction_basis_identities': h,
            'adjunction_matrix': adjunction, 'odd_basis_value_matrix': values,
            'odd_basis_integer_inverse': values_inverse,
            'N_from_D_integer_matrix': [[int(x) for x in row] for row in N_from_D],
            'D_from_N_integer_matrix': [[int(x) for x in row] for row in D_from_N],
            'compressed_nu_coefficients': nu_odd,
            'compressed_free_word_coefficients': len(clean(compiled)),
            'original_b_2h_boundary_retained': True,
            'scope': 'exact R-span on the actual adjunction subspace; lower Q values are computed from the polynomial, not substituted lower R anchors'}


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def transpose(A):
    return [list(row) for row in zip(*A)]


def product(A, B):
    assert len(A[0]) == len(B)
    return [[sum((x * y for x, y in zip(row, col)), F(0)) for col in zip(*B)] for row in A]


def scale(A, scalar):
    return [[scalar * entry for entry in row] for row in A]


def trace(A):
    assert len(A) == len(A[0])
    return sum((row[i] for i, row in enumerate(A)), F(0))


def inverse(A):
    n = len(A)
    rows = [[F(value) for value in row] + unit for row, unit in zip(A, identity(n))]
    for j in range(n):
        pivot = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        divisor = rows[j][j]
        rows[j] = [x / divisor for x in rows[j]]
        for i in range(n):
            if i != j:
                amount = rows[i][j]
                rows[i] = [a - amount * b for a, b in zip(rows[i], rows[j])]
    assert [row[:n] for row in rows] == identity(n)
    answer = [row[n:] for row in rows]
    assert product(A, answer) == product(answer, A) == identity(n)
    return answer


def adjoint(A, G, Ginv):
    return product(product(Ginv, transpose(A)), G)


def partial_trace(matrix, top_dimension):
    d = top_dimension
    assert len(matrix) == len(matrix[0]) == d * d
    return [[sum((matrix[i * d + k][j * d + k] for k in range(d)), F(0))
             for j in range(d)] for i in range(d)]


def as_strings(A):
    return [[str(value) for value in row] for row in A]


def actual_trace_package(G, permutation, epsilon, seed):
    """Build the two original mode orders from the invariant adjunction.

    H and H^- are dual bases. A_j is the c v^j low mode U -> H^-,
    B_k the u_k high mode H^- -> U. Their primary adjoints determine
    the original reverse modes D_j and C_k, with no charged top form F.
    """
    n, d, c = len(G), 3, F(2)
    G = [[F(value) for value in row] for row in G]
    Ginv = inverse(G)
    r = [[F(j == permutation[i]) for j in range(n)] for i in range(n)]
    assert product(r, r) == identity(n)
    assert product(product(transpose(r), G), r) == G
    assert adjoint(r, G, Ginv) == r
    assert any(value.denominator != 1 for row in Ginv for value in row)
    rng = Random(seed)
    A = [[[c * F(rng.randrange(-4, 5), 3) for _ in range(n)] for _ in range(d)] for _ in range(d)]
    B = [[[F(rng.randrange(-3, 4)) for _ in range(d)] for _ in range(n)] for _ in range(d)]
    # Original high negative and low positive modes, fixed by invariant adjunction.
    negative_high = [scale(product(Ginv, transpose(block)), epsilon) for block in A]
    positive_low = [scale(product(transpose(block), G), epsilon) for block in B]
    original_C = [[F(0) for _ in range(d)] for _ in range(d)]
    original_R = [[F(0) for _ in range(d)] for _ in range(d)]
    block_checks = 0
    for j in range(d):
        for k in range(d):
            cleared_K = scale(product(negative_high[j], positive_low[k]), epsilon)
            expected_adjoint = scale(product(B[k], A[j]), epsilon)
            assert adjoint(cleared_K, G, Ginv) == expected_adjoint
            original_C[j][k] = trace(cleared_K)
            original_R[j][k] = trace(product(r, cleared_K))
            assert original_C[j][k] == epsilon * trace(product(A[j], B[k]))
            assert original_R[j][k] == epsilon * trace(product(product(A[j], r), B[k]))
            block_checks += 1
    rectangular_A = [row for block in A for row in block]
    rectangular_B = [sum((B[k][i] for k in range(d)), []) for i in range(n)]
    Y = product(rectangular_A, rectangular_B)
    X = product(product(rectangular_A, r), rectangular_B)
    barY, barX = partial_trace(Y, d), partial_trace(X, d)
    assert original_C == scale(barY, epsilon)
    assert original_R == scale(barX, epsilon)
    assert trace(Y) == trace(product(rectangular_B, rectangular_A))
    assert trace(X) == trace(product(product(r, rectangular_B), rectangular_A))
    assert original_C != original_R  # The original neutral reflection is material.
    return {'epsilon': epsilon, 'neutral_dimension': n, 'charged_top_dimension': d,
            'original_c': str(c), 'neutral_Gram': as_strings(G),
            'neutral_Gram_inverse_has_denominators': True,
            'original_neutral_reflection': permutation,
            'independent_original_K_block_checks': block_checks,
            'C': as_strings(original_C), 'R': as_strings(original_R),
            'barY': as_strings(barY), 'barX': as_strings(barX)}, original_C, original_R, barY, barX


def partial_trace_checks():
    G4 = [[4, 2, 0, 0], [2, 4, 0, 0], [0, 0, 6, 1], [0, 0, 1, 10]]
    G5 = [[2 if i == j < 2 else 3 if i == j < 4 else 5 if i == j else 0
           for j in range(5)] for i in range(5)]
    records, products = [], []
    for epsilon in (-1, 1):
        left = actual_trace_package(G4, [1, 0, 2, 3], epsilon, 8124)
        right = actual_trace_package(G5, [1, 0, 3, 2, 4], epsilon, 8125)
        records.extend([left[0], right[0]])
        original = trace(product(left[1], right[2]))
        reduced = trace(product(left[3], right[4]))
        assert original == reduced and original != 0
        products.append({'epsilon': epsilon, 'original_complete_pair_trace': str(original),
                         'partial_trace_expression': str(reduced),
                         'original_extractor_contribution': str(-original)})
    # This original vacuum branch survives even if the charged reflection matrix
    # is nonunimodular in the chosen opposite-top bases.
    sigma = [[F(x) for x in row] for row in [[2, 1, 0], [1, 4, 1], [0, 1, 6]]]
    sigma_inv, d, c = inverse(sigma), 3, F(2)
    interchange = [[F(0) for _ in range(d * d)] for _ in range(d * d)]
    for i in range(d):
        for k in range(d):
            for j in range(d):
                for ell in range(d):
                    interchange[i * d + k][j * d + ell] = sigma_inv[i][ell] * sigma[k][j]
    assert product(interchange, interchange) == identity(d * d)
    assert trace(interchange) == d
    assert partial_trace(interchange, d) == identity(d)
    for epsilon in (-1, 1):
        boundary = scale(partial_trace(scale(interchange, epsilon * c), d), epsilon)
        assert boundary == scale(identity(d), c)
    return {'scope': 'exact rectangular-mode normalization, not VOA realizations',
            'original_mode_packages': records, 'two_grade_product_checks': products,
            'vacuum_boundary': {'charged_reflection_matrix': as_strings(sigma),
                               'nonunimodular_field_interchange': True,
                               'full_interchange_trace': str(trace(interchange)),
                               'partial_trace': as_strings(partial_trace(interchange, d)),
                               'original_V_2h': as_strings(scale(identity(d), c)),
                               'epsilon_policy': 'the two original signs cancel to V_2h = c I'}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    # One actual allowed h is enough to check the polynomial endpoints and
    # matrix indexing; the note proves the identities for general h.
    h = 5
    result = {'status': 'passed', 'arithmetic': 'exact rational and integer',
              'source_sha': 'adaae4f7dae63e75d0921576afbdae399a83a47b',
              'scope': 'whole second extraction including original physical/exterior/secondary summands',
              'partial_trace_and_original_adjunction': partial_trace_checks(),
              'complete_coefficient': coefficient_and_free_word_checks(h),
              'integer_anchor_inverses': anchor_checks(h),
              'odd_reflected_trace_reconstruction': odd_polynomial_checks(h),
              'original_source_policy': 'one original c per matrix, original second-extractor minus retained, no additional Gram/transpose conductor',
              'limits': 'coefficient-field matrix checks do not supply universal integral VOA realizations or valuations'}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'status': 'passed', 'original_mode_blocks': 36,
                      'two_grade_product_sign_cases': 2, 'nu_coefficients': 50,
                      'complete_free_word_coefficients': 190,
                      'integer_anchor_sizes': [10, 5],
                      'odd_reflected_coefficients': h // 2,
                      'original_V_2h_equals_c_identity': True}, indent=2))


if __name__ == '__main__':
    main()
