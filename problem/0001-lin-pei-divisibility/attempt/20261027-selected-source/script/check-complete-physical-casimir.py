#!/usr/bin/env python3
"""Exact complete physical-Casimir compiler and reflected-matrix certificates.

This uses the preceding original Laurent-kernel and integral reflection
helpers. Matrix fixtures verify algebraic identities, not VOA realizations.
The actual magnetic charged gap and the all-weight theorem are proved in
complete-physical-casimir.md, independently of this finite certificate.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import importlib.util
import json
from math import comb
from pathlib import Path
from random import Random
import sys

sys.dont_write_bytecode = True


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    sys.modules[name] = value
    spec.loader.exec_module(value)
    return value


def choose(n, k):
    if k < 0:
        return 0
    if n < 0:
        return (-1) ** k * comb(k - n - 1, k)
    return comb(n, k) if k <= n else 0


def clean(p):
    return {i: a for i, a in p.items() if a}


def add(*ps):
    out = {}
    for p in ps:
        for i, a in p.items():
            out[i] = out.get(i, 0) + a
    return clean(out)


def scale(p, a):
    return clean({i: a * value for i, value in p.items()})


def kernel_to_C(h, kernel):
    return clean({2 * h - mode - 1: coefficient for mode, coefficient in kernel.items()})


def C_to_coordinates(row, reflection):
    out = {}
    for d, value in row.items():
        assert d >= 0
        for j in range(d // 2 + 1):
            out = add(out, {("E", j): value * reflection.alpha(d, j)})
        for j in range(1, (d - 1) // 2 + 1):
            out = add(out, {("O", j): value * reflection.beta(d, j)})
    return out


def reflect_coordinates(row, include_native=False):
    out = {}
    for (kind, j), coefficient in row.items():
        if kind == "E":
            out = add(out, {("E", j): coefficient})
            if j > 1:
                out = add(out, {("O", j - 1): coefficient})
            if include_native and j:
                out = add(out, {("RE", j): coefficient})
        else:
            assert kind == "O" and j >= 1
            out = add(out, {("O", j): -coefficient})
            if include_native:
                out = add(out, {("RO", j): coefficient})
    return out


def D_closed(h, a, s):
    out = {}
    for t in range(a - s + 1):
        j = h + s + t
        out[("E", j)] = (-1) ** t * comb(2 * s + 2 * t, t)
        out[("O", j - 1)] = (-1) ** t * choose(2 * s + 2 * t - 1, t)
    return clean(out)


def F_original(h, i):
    return {2 * h - ell - 1: comb(h + i - 1, ell)
            for ell in range(min(2 * h - 1, h + i - 1) + 1)}


def F_closed(h, i):
    out = {("E", j): choose(h + i - j - 1, 2 * h - 2 * j - 1)
           for j in range(h)}
    out.update({("O", j): choose(h + i - j - 1, 2 * h - 2 * j - 2)
                for j in range(1, h)})
    return clean(out)


def determinant(matrix):
    A = [[F(x) for x in row] for row in matrix]
    value = F(1)
    for j in range(len(A)):
        pivot = next((i for i in range(j, len(A)) if A[i][j]), None)
        assert pivot is not None
        if pivot != j:
            A[j], A[pivot] = A[pivot], A[j]
            value = -value
        diagonal = A[j][j]
        value *= diagonal
        for i in range(j + 1, len(A)):
            factor = A[i][j] / diagonal
            for k in range(j + 1, len(A)):
                A[i][k] -= factor * A[j][k]
            A[i][j] = 0
    assert value.denominator == 1
    return value.numerator


def integer_gap_certificate(h, a, literal_rows):
    """Solve E_j,O_{j-1} by D and rD with integer row operations only."""
    labels = [(kind, j if kind == "E" else j - 1)
              for j in range(a + h, a, -1) for kind in ("E", "O")]
    annihilator_rows, actual_state_rows = {}, {}
    row_order = []
    for s in range(a, a - h, -1):
        D = literal_rows[s]
        for kind, row in (("D", D), ("rD", reflect_coordinates(D))):
            name = (s, kind)
            annihilator_rows[name] = row
            actual_state_rows[name] = D if kind == "D" else reflect_coordinates(D, include_native=True)
            row_order.append(name)
    inverse = {}
    block_checks = 0
    for s in range(a, a - h, -1):
        j = h + s
        first = annihilator_rows[s, "D"]
        second = annihilator_rows[s, "rD"]
        block = [[first.get(("E", j), 0), first.get(("O", j - 1), 0)],
                 [second.get(("E", j), 0), second.get(("O", j - 1), 0)]]
        assert block == [[1, 1], [1, 0]]
        assert determinant(block) == -1
        e_witness = {(s, "rD"): 1}
        for coordinate, coefficient in second.items():
            if coordinate != ("E", j):
                assert coordinate in inverse
                e_witness = add(e_witness, scale(inverse[coordinate], -coefficient))
        inverse["E", j] = e_witness
        o_witness = {(s, "D"): 1}
        for coordinate, coefficient in first.items():
            if coordinate != ("O", j - 1):
                assert coordinate in inverse
                o_witness = add(o_witness, scale(inverse[coordinate], -coefficient))
        inverse["O", j - 1] = o_witness
        block_checks += 1
    for coordinate in labels:
        evaluated = add(*(scale(annihilator_rows[name], coefficient)
                          for name, coefficient in inverse[coordinate].items()))
        assert evaluated == {coordinate: 1}
        assert all(type(value) is int for value in inverse[coordinate].values())
    A = [[annihilator_rows[name].get(coordinate, 0) for coordinate in labels] for name in row_order]
    W = [[inverse[coordinate].get(name, 0) for name in row_order] for coordinate in labels]
    for i in range(2 * h):
        for j in range(2 * h):
            assert sum(A[i][k] * W[k][j] for k in range(2 * h)) == int(i == j)
    det = determinant(A)
    assert det == (-1) ** h
    # Reintroduce the literal state-reflection errors: E=W(D,rD)-W(native).
    native_witnesses = 0
    for coordinate in labels:
        expanded = add(*(scale(actual_state_rows[name], coefficient)
                         for name, coefficient in inverse[coordinate].items()))
        native = {label: coefficient for label, coefficient in expanded.items()
                  if label[0] in ("RE", "RO")}
        assert add(expanded, scale(native, -1)) == {coordinate: 1}
        for (kind, j), coefficient in native.items():
            assert type(coefficient) is int
            weight = 2 * j if kind == "RE" else 2 * j + 1
            assert weight <= 2 * h + 2 * a
        native_witnesses += 1
    return {"h": h, "a": a, "unit_2_by_2_blocks": block_checks,
            "full_matrix_determinant": det, "integer_inverse_size": 2 * h,
            "inverse_largest_absolute_entry": max(abs(x) for row in W for x in row),
            "literal_native_error_witnesses": native_witnesses,
            "coordinate_range_killed": [a + 1, a + h],
            "scope": "unit algebraic inversion; actual charged-gap zero action is the cited source theorem"}


def coefficient_and_gap_checks(cases, native, reflection):
    count_D = count_F = 0
    gap = []
    cached = {}
    for h in cases:
        for a in (h, 2 * h):
            rows = {}
            for s in range(a + 1):
                kernel = native.cross_kernel(h, a, s)
                if s == 0:
                    assert kernel == native.star_kernel(h, a)
                C = kernel_to_C(h, kernel)
                literal = C_to_coordinates(C, reflection)
                assert literal == D_closed(h, a, s), (h, a, s)
                assert max(C) == 2 * h + 2 * a
                assert min(C) >= h + s
                rows[s] = literal
                cached[h, a, s] = C
                count_D += 1
            gap.append(integer_gap_certificate(h, a, rows))
        for i in range(2 * h + 1):
            literal = C_to_coordinates(F_original(h, i), reflection)
            assert literal == F_closed(h, i), (h, i)
            if i == 0:
                assert literal == {("O", h - 1): 1}
            count_F += 1
    return {"complete_original_cross_star_kernels": count_D,
            "complete_original_commutator_inputs": count_F,
            "gap_certificates": gap}, cached


def mmul(a, b):
    return [[sum((x * y for x, y in zip(row, col)), F(0)) for col in zip(*b)] for row in a]


def madd(*matrices):
    n = len(matrices[0])
    return [[sum((matrix[i][j] for matrix in matrices), F(0)) for j in range(n)] for i in range(n)]


def mscale(matrix, coefficient):
    return [[coefficient * x for x in row] for row in matrix]


def mzero(size):
    return [[F(0)] * size for _ in range(size)]


def matrix_sum(terms, size):
    result = mzero(size)
    for coefficient, matrix in terms:
        result = madd(result, mscale(matrix, coefficient))
    return result


def matrix_fixture(h, a, native, reflection, seed):
    rng = Random(seed)
    perm = [1, 0, 2, 4, 3]  # One fixed basis element retains a nonzero vacuum trace.
    size = len(perm)
    c, D = F(2), 3
    E = {0: native.ident(size, (-1) ** h * c * D)}
    E[1] = native.mscale(native.parity_matrix(perm, 1, rng), c)
    for j in range(2, a + 1):
        E[j] = [[c * F(rng.randrange(-4, 5), 2 if j % 2 else 3)
                 for k in range(size)] for i in range(size)]
    O = {j - 1: madd(native.refl(E[j], perm), mscale(E[j], -1)) for j in range(2, a + 1)}
    for j in range(a + 1, a + h + 1):
        E[j], O[j - 1] = mzero(size), mzero(size)
    assert native.refl(E[1], perm) == E[1]
    for j in range(2, a + h + 1):
        assert native.refl(E[j], perm) == madd(E[j], O[j - 1])
        assert native.refl(O[j - 1], perm) == mscale(O[j - 1], -1)
    C = []
    for d in range(2 * h + 2 * a + 1):
        C.append(matrix_sum(
            [(reflection.alpha(d, j), matrix) for j, matrix in E.items()]
            + [(reflection.beta(d, j), matrix) for j, matrix in O.items()], size))
        if d:
            original_reflection = matrix_sum(
                [((-1) ** d * comb(d - 1, k - 1), C[k]) for k in range(2, d + 1)], size)
            assert native.refl(C[d], perm) == original_reflection
    assert C[1] == mzero(size)
    assert mmul(E[2], E[3]) != mmul(E[3], E[2])
    asymmetry = native.rtrace(mmul(E[2], E[3]), perm) != native.rtrace(mmul(E[3], E[2]), perm)
    return E, O, C, perm, {"original_c": str(c), "original_D": D,
                            "r_has_fixed_basis_element": True,
                            "noncommuting_even_coordinates": True,
                            "ordered_reflected_trace_asymmetry": asymmetry}


def evaluate_C(row, C):
    return matrix_sum([(coefficient, C[d]) for d, coefficient in row.items()], len(C[0]))


def rational(value):
    value = F(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def complete_placement_checks(cases, native, reflection, cache):
    records = []
    any_asymmetry = False
    for h in cases:
        E, O, C, perm, fixture = matrix_fixture(h, h, native, reflection, 7000 + h)
        any_asymmetry |= fixture["ordered_reflected_trace_asymmetry"]
        gap_count = 0
        for s in range(1, h + 1):
            D = evaluate_C(cache[h, h, s], C)
            assert D == mzero(len(perm))
            assert native.refl(D, perm) == D
            gap_count += 2
        original = []
        for i in range(2 * h + 1):
            if i == 0:
                state = evaluate_C(cache[h, h, 0], C)
                assert state == madd(E[h], O[h - 1])
            else:
                state = evaluate_C(F_original(h, i), C)
                if i <= h:
                    # Keep the opposite cross-level term through its actual reflected action.
                    opposite = native.refl(evaluate_C(cache[h, h, i], C), perm)
                    state = madd(state, opposite)
            original.append(mscale(state, (-1) ** h))
        first = sum((native.rtrace(mmul(original[i], original[2 * h - i]), perm)
                     for i in range(2 * h + 1)), F(0))
        first_reduced = sum((choose(4 * h - j - k - 1, j + k)
                             * native.rtrace(mmul(E[j], E[k]), perm)
                             for j in range(h + 1) for k in range(h + 1)), F(0))
        assert first == first_reduced
        # Do not substitute 2 Tr(rE_jE_k) for the ordered off-diagonal sum.
        vacuum = native.rtrace(mmul(E[0], E[0]), perm)
        assert vacuum == F(36)
        Ea, Oa, Ca, perma, fixture_second = matrix_fixture(h, 2 * h, native, reflection, 9000 + h)
        any_asymmetry |= fixture_second["ordered_reflected_trace_asymmetry"]
        for s in range(h + 1, 2 * h + 1):
            D = evaluate_C(cache[h, 2 * h, s], Ca)
            assert D == mzero(len(perma))
            assert native.refl(D, perma) == D
            gap_count += 2
        theta = evaluate_C(cache[h, 2 * h, h], Ca)
        assert theta == madd(Ea[2 * h], Oa[2 * h - 1])
        assert native.refl(theta, perma) == Ea[2 * h]
        second = -native.rtrace(mmul(mscale(theta, (-1) ** h), mscale(theta, (-1) ** h)), perma)
        second_reduced = -native.rtrace(mmul(Ea[2 * h], Ea[2 * h]), perma)
        assert second == second_reduced
        for odd in (O[h - 1], Oa[2 * h - 1]):
            assert native.rtrace(mmul(odd, odd), perm) == 0
        records.append({"h": h, "first": rational(first), "first_reduced": rational(first_reduced),
                        "second": rational(second), "second_reduced": rational(second_reduced),
                        "full_two_placement_scalar": rational(first + second),
                        "vacuum_augmentation_return": rational(vacuum),
                        "retained_original_gap_actions": gap_count,
                        "first_fixture": fixture, "second_fixture": fixture_second,
                        "maximum_original_first_state_weight": 10 * h,
                        "maximum_original_second_state_weight": 16 * h,
                        "maximum_reduced_first_state_weight": 6 * h - 2,
                        "maximum_reduced_second_state_weight": 12 * h})
    assert any_asymmetry
    return {"fixtures": records, "ordered_trace_asymmetry_observed": any_asymmetry,
            "warning": "noncommuting reflected matrix identities only; not VOA examples"}


def K_checks(cases, native):
    convolution_count = parity_count = 0
    records = []
    for h in cases:
        # Derive the even rows from the actual reduced inputs, including i=0.
        rows = []
        for i in range(2 * h + 1):
            rows.append([int(i == 0) if j == h else
                         choose(h + i - j - 1, 2 * h - 2 * j - 1)
                         for j in range(h + 1)])
        for j in range(h + 1):
            for k in range(h + 1):
                literal = sum(rows[i][j] * rows[2 * h - i][k] for i in range(2 * h + 1))
                assert literal == choose(4 * h - j - k - 1, j + k)
                convolution_count += 1
        assert choose(2 * h - 1, 2 * h) == 0
        K = {s: choose(4 * h - s - 1, s) for s in range(2 * h)}
        f0, f1 = {}, {0: 1}
        Fh = None
        for n in range(1, 4 * h):
            if n == h:
                Fh = dict(f1)
            f0, f1 = f1, native.add(f1, native.mul({1: 1}, f0))
        assert f1 == K
        assert Fh is not None
        fourth = native.mul(native.mul(Fh, Fh), native.mul(Fh, Fh))
        assert clean({s: value % 2 for s, value in K.items()}) == clean({s: value % 2 for s, value in fourth.items()})
        for s, value in K.items():
            if s % 4:
                assert value % 2 == 0
            if h % 2 and s % 4 in (2, 3):
                assert value % 4 == 0
            parity_count += 1
        assert native.val(2, K[4]) == native.val(2, h - 2)
        records.append({"h": h, "K4": K[4], "v2_K4": native.val(2, K[4]),
                        "K_hh": 0, "K_s_mod4": [K[s] % 4 for s in range(2 * h)]})
    return {"complete_endpoint_coefficient_convolutions": convolution_count,
            "Fibonacci_coefficients_and_congruences": parity_count,
            "cases": records}


def literal_comparison_checks(cases):
    def word(level, left, right):
        return {(level, left, right): 1}

    def K(level, y, x):
        return add(word(level, y, x), scale(word(level, x, "r" + y), -1))

    def xZ(level, x, y):
        return add(word(level, x, "r" + y), word(level, x, y))

    count = 0
    for h in cases:
        target, witness = {}, {}
        for i in range(2 * h + 1):
            j = 2 * h - i
            Xi, Yi, Xj, Yj = f"X{i}", f"Y{i}", f"X{j}", f"Y{j}"
            target = add(target, word(h, Xi, Yj), word(h, Yi, Xj), word(h, Yi, Yj))
            witness = add(witness, K(h, Yi, Xj), xZ(h, Xj, Yi))
        for i in range(h):
            j = 2 * h - i
            witness = add(witness, K(h, f"Y{i}", f"Y{j}"), xZ(h, f"Y{j}", f"Y{i}"))
        first_residue = word(h, f"Y{h}", f"Y{h}")
        assert add(target, scale(witness, -1)) == first_residue
        witness = add(witness, first_residue)
        assert target == witness
        second_target = scale(add(word(2 * h, "X", "Y"), word(2 * h, "Y", "X"),
                                  word(2 * h, "Y", "Y")), -1)
        second_partial = scale(add(K(2 * h, "Y", "X"), xZ(2 * h, "X", "Y")), -1)
        second_residue = scale(word(2 * h, "Y", "Y"), -1)
        assert add(second_target, scale(second_partial, -1)) == second_residue
        assert add(second_partial, second_residue) == second_target
        count += 2
    return {"free_noncommuting_literal_state_equalities": count,
            "first_undivided_square_coefficient": 1,
            "second_undivided_square_coefficient": -1,
            "negative_control": "deleting either square leaves exactly its nonzero free-word residual",
            "tuple_policy": "comparison changes only the physical entry; original q_C, q_J, q and all marks remain"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--support-dir", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("complete-physical-casimir-check.json"))
    args = parser.parse_args()
    native = module("complete_physical_native_reference", args.support_dir / "check-native-low-casimir.py")
    reflection = module("complete_physical_reflection_reference", args.support_dir / "check-integral-reflection-block.py")
    # Three allowed (n,m) configurations: odd grades with different binary shape,
    # and one even grade with v2(h-2)=3. These are coefficient checks, not a family scan.
    cases = (5, 7, 10)
    coefficients, cache = coefficient_and_gap_checks(cases, native, reflection)
    result = {"status": "passed", "arithmetic": "exact integer and rational; standard library only",
              "original_source_sha": "adaae4f7dae63e75d0921576afbdae399a83a47b",
              "scope": "complete original physical compiler, both placements, unit gap inversion, and specified reflected identities",
              "allowed_coefficient_parameters": [{"n": 1, "m": 5}, {"n": 1, "m": 7}, {"n": 2, "m": 5}],
              "original_kernels_and_gap": coefficients,
              "complete_physical_placements": complete_placement_checks(cases, native, reflection, cache),
              "coefficient_structure": K_checks(cases, native),
              "literal_comparisons": literal_comparison_checks(cases),
              "limits": "no universal integrality, native-circle identification of gap rows, or VOA realization is asserted"}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": "passed", "output": str(args.output),
                      "cross_star_kernels": coefficients["complete_original_cross_star_kernels"],
                      "commutator_inputs": coefficients["complete_original_commutator_inputs"],
                      "gap_certificates": len(coefficients["gap_certificates"]),
                      "both_placement_fixtures": len(cases),
                      "free_state_equalities": result["literal_comparisons"]["free_noncommuting_literal_state_equalities"]}, indent=2))


if __name__ == "__main__":
    main()
