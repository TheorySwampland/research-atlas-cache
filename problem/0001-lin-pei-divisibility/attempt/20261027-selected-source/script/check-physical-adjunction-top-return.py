#!/usr/bin/env python3
"""Exact checks for actual-adjunction identities and the charged-top return.

The matrix fixtures check algebraic normalizations, not VOA realizations.
The charged-gap and primary-adjunction premises are proved in the note.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import permutations
import json
from math import comb, factorial
from pathlib import Path
import sys

sys.dont_write_bytecode = True


def choose(n, k):
    if k < 0:
        return 0
    if n < 0:
        return (-1)**k * comb(k - n - 1, k)
    return comb(n, k) if k <= n else 0


def clean(p):
    return {i: x for i, x in p.items() if x}


def add(*ps):
    out = {}
    for p in ps:
        for i, x in p.items():
            out[i] = out.get(i, F(0)) + x
    return clean(out)


def scale(p, a):
    return clean({i: a*x for i, x in p.items()})


def mul(p, q):
    out = {}
    for i, a in p.items():
        for j, b in q.items():
            out[i+j] = out.get(i+j, F(0)) + a*b
    return clean(out)


def binomial_polynomial(n):
    out = {0: F(1)}
    for j in range(n):
        out = scale(mul(out, {1: F(1), 0: F(-j)}), F(1, j+1))
    return out


def ident(n, c=1):
    return [[F(c if i == j else 0) for j in range(n)] for i in range(n)]


def transpose(A):
    return [list(row) for row in zip(*A)]


def mmul(A, B):
    return [[sum((x*y for x, y in zip(row, col)), F(0))
             for col in zip(*B)] for row in A]


def madd(*matrices):
    return [[sum((A[i][j] for A in matrices), F(0))
             for j in range(len(matrices[0][0]))]
            for i in range(len(matrices[0]))]


def mscale(A, x):
    return [[x*a for a in row] for row in A]


def tr(A):
    return sum((A[i][i] for i in range(len(A))), F(0))


def rtr(R, A):
    return tr(mmul(R, A))


def permutation_matrix(p):
    return [[F(int(j == p[i])) for j in range(len(p))] for i in range(len(p))]


def commutator(A, B):
    return madd(mmul(A, B), mscale(mmul(B, A), -1))


def determinant_polynomial(A):
    """The full polynomial det(I-tA), by the independent Leibniz formula."""
    n = len(A)
    result = {}
    for perm in permutations(range(n)):
        sign = (-1)**sum(perm[i] > perm[j] for i in range(n) for j in range(i+1, n))
        term = {0: F(sign)}
        for i, j in enumerate(perm):
            term = mul(term, clean({0: F(i == j), 1: -A[i][j]}))
        result = add(result, term)
    return result


def check_adjoint_arrays(limit=40):
    def lowering(row):
        out = {}
        for d, value in row.items():
            if d > 1:
                out[d-1] = out.get(d-1, F(0)) + (d-1)*value
        return clean(out)

    theta = {0: {0: F(1)}}
    for d in range(1, limit+1):
        row = {d: F((-1)**d)}
        term = dict(row)
        for k in range(1, d+1):
            term = scale(lowering(term), F(1, k))
            row = add(row, term)
        expected = {e: F((-1)**d * comb(d-1, e-1)) for e in range(1, d+1)}
        assert row == expected
        # C_1 is the actual zero, including in all coordinate outputs.
        row.pop(1, None)
        theta[d] = row

    E = {0: {0: F(1)}}
    O = {0: {}}
    for j in range(1, limit//2+1):
        E[j] = {d: F(comb(j-1, d-j-1)) for d in range(j+1, 2*j+1)}
        if 2*j+1 <= limit:
            O[j] = {d: F(comb(j, d-j-1)) for d in range(j+1, 2*j+2)}
    count = 0
    for j, row in E.items():
        got = add(*(scale(theta[d], value) for d, value in row.items()))
        assert got == add(row, O.get(j-1, {}))
        count += 1
    for j, row in O.items():
        got = add(*(scale(theta[d], value) for d, value in row.items())) if row else {}
        assert got == scale(row, -1)
        count += 1
    return {"full_primary_adjoint_coefficients": limit,
            "complete_even_odd_coordinate_adjunctions": count,
            "scope": "zero-mode coefficient identities; no integral adjoint assumed"}


def check_actual_adjoint_type():
    R = permutation_matrix([0, 2, 1])
    diagonal = [4, 6, 6]
    G = [[F(diagonal[i] if i == j else 0) for j in range(3)] for i in range(3)]
    Gi = [[F(1, diagonal[i]) if i == j else F(0) for j in range(3)] for i in range(3)]
    c, h, D = F(2), 5, 3
    E = [ident(3, -c*D)]
    P1 = [[F(x) for x in row] for row in [[2, 3, 3], [3, 4, 5], [3, 5, 4]]]
    E.append(mscale(mmul(R, mmul(Gi, P1)), c))
    for j in range(2, h+1):
        P = [[F((j+2)*(min(i, k)+1) + (max(i, k)+2)**2 - 3*j*(i == k))
              for k in range(3)] for i in range(3)]
        E.append(mscale(mmul(R, mmul(Gi, P)), c))
    Ptop = [[F(x) for x in row] for row in [[1, 3, -2], [3, 0, 5], [-2, 5, 4]]]
    Etop = mscale(mmul(R, mmul(Gi, Ptop)), c)
    for A in E+[Etop]:
        assert mmul(Gi, mmul(transpose(A), G)) == mmul(R, mmul(A, R))
    assert commutator(R, E[1]) == ident(3, 0)
    assert commutator(R, E[2]) != ident(3, 0)
    assert commutator(E[2], E[3]) != ident(3, 0)
    pairs = 0
    for A in E:
        for B in E:
            assert rtr(R, mmul(A, B)) == rtr(R, mmul(B, A))
            pairs += 1
    K = lambda s: choose(4*h-s-1, s)
    t = lambda j, k: rtr(R, mmul(E[j], E[k]))
    whole = sum((K(j+k)*t(j, k) for j in range(h+1) for k in range(h+1)), F(0))
    diagonal_even = sum((K(2*j)*t(j, j) for j in range(0, h+1, 2)), F(0))
    R2 = sum((F(K(2*j), 2)*t(j, j) for j in range(1, h+1, 2)), F(0))
    R2 += sum((K(j+k)*t(j, k) for j in range(h+1) for k in range(j+1, h+1)), F(0))
    R4 = sum((F(K(2*j), 4)*t(j, j) for j in range(1, h+1, 2)), F(0))
    R4 += sum((F(K(j+k), 2)*t(j, k) for j in range(h+1)
               for k in range(j+1, h+1) if (j+k) % 4), F(0))
    retained_cross = 2*sum((K(j+k)*t(j, k) for j in range(h+1)
                           for k in range(j+1, h+1) if (j+k) % 4 == 0), F(0))
    assert whole == diagonal_even + 2*R2
    assert whole == diagonal_even + retained_cross + 4*R4
    assert all(F(K(2*j), 4).denominator == 1 for j in range(1, h+1, 2))
    assert all(F(K(j+k), 2).denominator == 1 for j in range(h+1)
               for k in range(j+1, h+1) if (j+k) % 4)
    clearing = 6
    assert all((clearing*x).denominator == 1 for A in E+[Etop] for row in A for x in row)
    second = -rtr(R, mmul(Etop, Etop))
    exact_source = whole+second
    sparse_source = diagonal_even+retained_cross+second
    cleared_difference = clearing**2*(exact_source-sparse_source)
    assert cleared_difference.denominator == 1 and cleared_difference.numerator % 4 == 0
    # One negative control: the old commuting congruence is not a consequence
    # of the actual adjunction type by itself.
    N = [[F(x) for x in row] for row in [[1, 0, 0], [0, 0, 0], [0, 1, 0]]]
    assert transpose(N) == mmul(R, mmul(N, R))
    square = rtr(R, mmul(N, N))
    trace_squared = rtr(R, N)**2
    assert (square, trace_squared) == (1, 4)
    # Reflection identities alone permit unequal cross traces. Defining
    # O=rEr-E always satisfies them, but does not supply invariant adjunction.
    A = [[F(x) for x in row] for row in [[0, 1, 0], [0, 0, 0], [0, 0, 0]]]
    B = [[F(x) for x in row] for row in [[0, 0, 0], [0, 0, 0], [1, 0, 0]]]
    asym = [rtr(R, mmul(A, B)), rtr(R, mmul(B, A))]
    assert asym[0] != asym[1]
    return {"scope": "one noncommuting rational matrix fixture with actual adjunction type, not a VOA",
            "h": h, "original_c": str(c), "Gram_diagonal": diagonal,
            "symmetric_cross_trace_checks": pairs,
            "exact_two_and_four_remainder_identities": 2,
            "common_operator_clearing": clearing,
            "complete_physical_scalar": str(exact_source),
            "retained_mod_four_scalar": str(sparse_source),
            "cleared_difference": str(cleared_difference),
            "commuting_square_negative_control": {"Tr_rE2": str(square), "Tr_rE_squared": str(trace_squared)},
            "reflection_only_ordered_cross_trace_negative_control": list(map(str, asym))}


def check_K():
    count = 0
    for h in (5, 10):
        K = {s: choose(4*h-s-1, s) for s in range(2*h)}
        for r in range((2*h-2)//4+1):
            assert (K.get(4*r+1, 0)-2*K[4*r]) % 4 == 0
            count += 1
        if h % 2:
            for s in K:
                if s % 4 in (2, 3):
                    assert K[s] % 4 == 0
    return {"adjacent_mod_four_coefficient_checks": count,
            "coefficient_grades": [5, 10],
            "scope": "two existing algebraic parity branches, not VOA-family tests"}


def kronecker(A, B):
    return [[a*b for a in rowa for b in rowb] for rowa in A for rowb in B]


def check_top_compression():
    c, eps, D = F(2), -1, 2
    A0 = [[F((i+1)*(j+2)-(i+j)%3) for j in range(5)] for i in range(4)]
    A = mscale(A0, c)
    B = [[F((i+2)*(j+1)-2*((2*i+j)%4)) for j in range(4)] for i in range(5)]
    R = permutation_matrix([0, 2, 1, 4, 3])
    E = mmul(B, A)
    X, Y = mmul(A, mmul(R, B)), mmul(A, B)
    Z = madd(Y, ident(4, -eps*c))
    square = rtr(R, mmul(E, E))
    assert square == tr(mmul(X, Y))
    assert rtr(R, E) == tr(X)
    assert square == eps*c*rtr(R, E)+tr(mmul(X, Z))
    assert tr(mmul(X, Y)) != tr(mmul(Y, Y))
    # Sigma=(S^{-1} tensor S) flip, with sigma:H+ -> H- represented by S.
    S = [[F(1, 2), F(0)], [F(0), F(3)]]
    Si = [[F(2), F(0)], [F(0), F(1, 3)]]
    flip = permutation_matrix([0, 2, 1, 3])
    Sigma = mmul(kronecker(Si, S), flip)
    assert mmul(Sigma, Sigma) == ident(4)
    assert tr(Sigma) == D
    assert any(x.denominator != 1 for row in Sigma for x in row)
    Xsame = madd(X, mscale(Sigma, -eps*c))
    four_terms = -c*c*D-eps*c*tr(mmul(Sigma, Z))-eps*c*tr(Xsame)-tr(mmul(Xsame, Z))
    assert -square == four_terms
    assert -square != four_terms+c*c*D
    assert determinant_polynomial(E) == determinant_polynomial(Y)
    Ep, Yp = ident(5), ident(4)
    for k in range(1, 6):
        Ep = mmul(Ep, E)
        assert rtr(R, Ep) == tr(mmul(X, Yp))
        Yp = mmul(Yp, Y)
    return {"scope": "marked rectangular algebra fixture; charged gaps are proved in the note, not imposed by arbitrary matrix values",
            "neutral_dimension": 5, "charged_top_tensor_dimension": 4,
            "original_c": str(c), "reflected_square": str(square),
            "vacuum_constant_c_squared_D": str(c*c*D),
            "full_characteristic_polynomial": {str(k): str(v) for k, v in determinant_polynomial(E).items()},
            "reflected_power_checks": 5,
            "charged_reflection_tensor_is_integral": False,
            "retained_reflection_and_vacuum_negative_controls": "passed"}


def check_pencils(h=5):
    spans = []
    for b, d, name in ((h, 2*h-1, "unreflected_Y"), (2*h, h-1, "higher_reflected_X")):
        M = [[choose(b+q, s) for s in range(d+1)] for q in range(d+1)]
        inverse = [[sum(choose(-b, j-s)*(-1)**(j-q)*comb(j, q)
                        for j in range(max(s, q), d+1))
                    for q in range(d+1)] for s in range(d+1)]
        assert all(type(x) is int for row in inverse for x in row)
        assert mmul(M, inverse) == ident(d+1)
        assert mmul(inverse, M) == ident(d+1)
        spans.append({"family": name, "binomial_degree": d,
                      "ordinary_anchor_grades": [b+1, b+d+1],
                      "integer_inverse_size": d+1,
                      "largest_integer_inverse_entry": max(abs(x) for row in inverse for x in row)})
    count = 0
    maximal = []
    for ell in range(h):
        for s in range(2*h):
            original = mul(binomial_polynomial(ell), binomial_polynomial(s))
            rebuilt = {}
            for t in range(max(ell, s), ell+s+1):
                denominator = factorial(t-ell)*factorial(t-s)*factorial(ell+s-t)
                assert factorial(t) % denominator == 0
                lam = factorial(t)//denominator
                rebuilt = add(rebuilt, scale(binomial_polynomial(t), lam))
            assert original == rebuilt
            if max(original, default=0) == 3*h-2:
                maximal.append([ell, s])
            count += 1
    assert maximal == [[h-1, 2*h-1]]
    return {"scope": "whole binomial coefficient bases, not assigned physical observations",
            "exact_integral_span_certificates": spans,
            "complete_binomial_product_identities": count,
            "unique_highest_degree_pair": maximal,
            "highest_coefficient_actual_vanishing_premise": "The partial top trace of V_{h-1} is zero for odd h, by skew adjunction in the original reflected top form; V_{h-1} itself need not vanish",
            "higher_reflected_square_degree_bound": 3*h-2,
            "odd_h_degree_bound": 3*h-3,
            "endpoint_vacuum_boundary_is_retained": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("physical-adjunction-top-return-check.json"))
    args = parser.parse_args()
    record = {"status": "passed", "arithmetic": "exact integer and rational; standard library only",
              "source_sha": "adaae4f7dae63e75d0921576afbdae399a83a47b",
              "adjunction_arrays": check_adjoint_arrays(),
              "actual_adjoint_type": check_actual_adjoint_type(),
              "complete_coefficient_congruences": check_K(),
              "second_placement_top_compression": check_top_compression(),
              "fixed_top_pencils": check_pencils(),
              "limits": "No universal cost, integral charged reflection, deletion of native source rows, or VOA realization is inferred."}
    args.output.write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps({"status": "passed", "output": str(args.output),
                      "adjunction_checks": record["adjunction_arrays"],
                      "symmetric_cross_traces": record["actual_adjoint_type"]["symmetric_cross_trace_checks"],
                      "top_pencil_certificates": len(record["fixed_top_pencils"]["exact_integral_span_certificates"])}, indent=2))


if __name__ == "__main__":
    main()
