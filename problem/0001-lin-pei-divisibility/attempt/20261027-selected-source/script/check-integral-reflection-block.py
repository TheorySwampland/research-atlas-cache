#!/usr/bin/env python3
"""Exact certificates for the original physical-square block below h.

This is a standard-library integer/rational checker. Matrix fixtures test
universal trace identities only; they are not purported holomorphic VOAs.
The companion note proves the all-weight statements independently of bounds.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import comb
from pathlib import Path
from random import Random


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


def scale(p, c):
    return clean({i: c * a for i, a in p.items()})


def mul(p, q):
    out = {}
    for i, a in p.items():
        for j, b in q.items():
            out[i + j] = out.get(i + j, 0) + a * b
    return clean(out)


def divided_deriv(p, j):
    return clean({i - j: choose(i, j) * a for i, a in p.items()})


def oneplus(n):
    assert n >= 0
    return {i: comb(n, i) for i in range(n + 1)}


def singular(H):
    return {-H - q - 1: (-1) ** q * comb(H + q, q)
            for q in range(H + 1)}


def estar(j):
    if j == 0:
        return {0: 1}
    return {d: comb(j - 1, d - j - 1) for d in range(j + 1, 2 * j + 1)}


def ostar(j):
    if j == 0:
        return {}  # C_1=0 in the actual source.
    return {d: comb(j, d - j - 1) for d in range(j + 1, 2 * j + 2)}


def alpha(d, j):
    if j == 0:
        return int(d == 0)
    return (-1) ** d * choose(d - j - 1, j - 1) if d >= 2 * j else 0


def beta(d, j):
    return (-1) ** (d - 1) * choose(d - j - 2, j - 1) if d >= 2 * j + 1 else 0


def reflect_zero(p):
    out = {}
    for d, a in p.items():
        if d == 0:
            out[0] = out.get(0, 0) + a
        else:
            for k in range(2, d + 1):
                out[k] = out.get(k, 0) + a * (-1) ** d * comb(d - 1, k - 1)
    return clean(out)


def reflect_state(p):
    out = {}
    for d, a in p.items():
        if d == 0:
            out[(0, 0)] = out.get((0, 0), 0) + a
        else:
            for k in range(2, d + 1):
                out[(k, d - k)] = out.get((k, d - k), 0) + a * (-1) ** k
    return clean(out)


def lift(p):
    return {(d, 0): a for d, a in p.items()}


def hasse_error(k, j):
    if j == 0:
        return {}
    return {(k, j): 1, (k, 0): -(-1) ** j * comb(k + j - 1, j)}


def r_error(d):
    return add(*(scale(hasse_error(k, d - k), (-1) ** k) for k in range(2, d)))


def check_reflection():
    n = 52
    nref = ninv = nstate = nhasse = 0
    for j in range(1, n // 2):
        E, O = estar(j), ostar(j)
        assert reflect_zero(O) == scale(O, -1)
        assert reflect_zero(E) == add(E, ostar(j - 1))
        nref += 2
        for p, residual in [(O, scale(O, -1)), (E, add(E, ostar(j - 1)))]:
            direct = add(reflect_state(p), scale(lift(residual), -1))
            witness = add(*(scale(r_error(d), a) for d, a in p.items()))
            assert direct == witness
            nstate += 1
    for d in range(n):
        got = add(*(scale(estar(j), alpha(d, j)) for j in range(n // 2 + 1)),
                  *(scale(ostar(j), beta(d, j)) for j in range(1, n // 2 + 1)))
        assert got == ({} if d == 1 else {d: 1})
        ninv += 1
    for k in range(1, 13):
        for j in range(1, 17):
            witness = {}
            for s in range(j):
                # Literal full native vacuum-circle coefficient in Hasse basis.
                circle = {(k, ell): choose(k, s + 1 - ell) for ell in range(s + 2)}
                coefficient = (-1) ** (j - 1 - s) * comb(k + j - s - 2, j - 1 - s)
                witness = add(witness, scale(circle, coefficient))
            assert witness == hasse_error(k, j)
            nhasse += 1
    return {"reflection_weight_bound": n - 1, "zero_mode_relations": nref,
            "inverse_prefix_rows": ninv, "literal_state_reflection_errors": nstate,
            "native_hasse_error_witnesses": nhasse}


def native_kernels(H, k, j):
    S = singular(H)
    endpoint = (-1) ** j * comb(k + j - 1, j)
    terms = [mul(oneplus(i), divided_deriv(S, i)) for i in range(j + 1)]
    L = add(*(scale(terms[i], (-1) ** j * comb(k + j + H, j - i))
              for i in range(j + 1)), scale(S, -endpoint))
    R = add(*(scale(terms[i], choose(H - k + 1, j - i))
              for i in range(j + 1)), scale(S, -endpoint))
    return L, R


def check_native_kernels():
    left_count = right_count = transfer_count = first_hasse_count = 0
    for H in range(7):
        S = singular(H)
        for k in (1, 2, 3, 5, 8):
            for j in range(1, 9):
                L, R = native_kernels(H, k, j)
                permitted = set(range(-2 * H - j - 1, -2 * H - 1))
                assert set(L) <= permitted and set(R) <= permitted
                endpoint = (-1) ** j * comb(k + j - 1, j)
                # Independently differentiate the literal left product.
                direct_left = add(scale(divided_deriv(mul(oneplus(k + j + H), S), j), (-1) ** j),
                                  scale(mul(oneplus(k + H), S), -endpoint))
                assert direct_left == mul(oneplus(k + H), L)
                left_count += 1
                if j == 1:
                    factor = (-1) ** H * (2 * H + 1) * comb(2 * H, H)
                    assert L == {-2 * H - 2: factor}
                    assert R == {-2 * H - 2: -factor}
                    first_hasse_count += 1
                for d in (1, 2, 4, 7):
                    P = mul(oneplus(d + H), S)
                    direct_right = scale(P, -endpoint)
                    for i in range(j + 1):
                        for e, p in P.items():
                            # Output weight w=d+k-e+i-1 and Hasse order j-i.
                            w = d + k - e + i - 1
                            assert w >= k + i
                            coefficient = p * choose(e, i) * (-1) ** (j - i) * choose(w + j - i - 1, j - i)
                            direct_right = add(direct_right, {e - i: coefficient})
                    assert direct_right == mul(oneplus(d + H), R)
                    right_count += 1
        for d in (1, 3, 7):
            for s in range(9):
                higher = mul(oneplus(d + H), {-2 * H - 2 - s: 1})
                native = add(*(scale(mul(oneplus(d), {-2 * H - 2 - s + v: 1}), comb(H, v))
                               for v in range(H + 1)))
                assert higher == native
                transfer_count += 1
    return {"left_product_kernel_identities": left_count,
            "right_product_with_actual_output_hasse_errors": right_count,
            "first_hasse_specializations": first_hasse_count,
            "native_circle_transfers": transfer_count}


def boundary_polynomial(h, i):
    out = {}
    for v in range(i):
        out = add(out, scale(mul({v: (-1) ** v}, oneplus(i - 1 - v)),
                             choose(h - i - 1, i - 1 - v)))
    return out


def coefficient_closed(h, i, j):
    M = 4 * h - 1
    if i == 0 and j == 0:
        return 1
    if i == 0 or j == 0:
        i = i + j
        return choose(M - i, i) - (-1) ** h * sum(p * choose(M - i, h + a - i)
                                                   for a, p in boundary_polynomial(h, i).items())
    s = i + j
    pi, pj = boundary_polynomial(h, i), boundary_polynomial(h, j)
    return (choose(M - s, s)
            - (-1) ** h * sum(p * choose(M - s, h + j - i + a) for a, p in pi.items())
            - (-1) ** h * sum(p * choose(M - s, h + i - j + a) for a, p in pj.items())
            + sum(p * q * choose(M - s, 2 * h + a + b - s)
                  for a, p in pi.items() for b, q in pj.items()))


def transform_matrix(h):
    labels = [("E", 0)]
    for d in range(2, h):
        labels.append(("E", d // 2) if d % 2 == 0 else ("O", d // 2))
    columns = []
    for kind, i in labels:
        columns.append([alpha(d, i) if kind == "E" else beta(d, i) for d in range(h)])
    binoms = [comb(4 * h - 1, n) for n in range(2 * h - 1)]
    images = [[sum(binoms[d + e] * column[e] for e in range(h)) for d in range(h)]
              for column in columns]
    matrix = [[sum(a * b for a, b in zip(col, image)) for image in images] for col in columns]
    assert all(matrix[i][j] == matrix[j][i] for i in range(len(labels)) for j in range(len(labels)))
    return labels, matrix


def check_coefficients():
    boundary_count = matrix_count = compiler_count = diagonal_count = parity_count = 0
    retained = []
    for h in range(5, 33):
        labels, matrix = transform_matrix(h)
        for a, (kind_i, i) in enumerate(labels):
            if kind_i != "E":
                continue
            if i:
                F = {d: alpha(d, i) for d in range(h) if alpha(d, i)}
                numerator = add({2 * i: 1}, scale(mul({h: 1}, boundary_polynomial(h, i)), -(-1) ** h))
                assert mul(F, oneplus(i)) == numerator
                boundary_count += 1
            for b, (kind_j, j) in enumerate(labels):
                if kind_j == "E":
                    assert matrix[a][b] == coefficient_closed(h, i, j)
                    matrix_count += 1
            if i:
                diagonal = sum(choose(2 * h - 1, d) * choose(d - i - 1, i - 1) for d in range(2 * i, h)) % 2
                assert matrix[a][a] % 2 == diagonal
                diagonal_count += 1
        if h in (5, 6, 7, 8, 9, 11, 13, 17):
            ei = [a for a, (kind, _) in enumerate(labels) if kind == "E"]
            oi = [a for a, (kind, _) in enumerate(labels) if kind == "O"]
            e2 = labels.index(("E", 2))
            item = {"h": h, "L22": matrix[e2][e2],
                    "even_coordinate_matrix_mod_4": [[matrix[a][b] % 4 for b in ei] for a in ei],
                    "undivided_odd_square_labels": ["O" + str(labels[a][1]) for a in oi if matrix[a][a] % 2]}
            if ("O", 2) in labels:
                o2 = labels.index(("O", 2))
                item["N22"] = matrix[o2][o2]
            retained.append(item)
    for h in (5, 6, 7, 8, 11):
        for d in range(h):
            for e in range(h):
                literal = sum(choose(h + i - 1, 2 * h - d - 1)
                              * choose(3 * h - i - 1, 2 * h - e - 1) for i in range(2 * h + 1))
                assert literal == comb(4 * h - 1, d + e)
                compiler_count += 1
    large = []
    for h in list(range(5, 257)) + [431, 433]:
        L22 = coefficient_closed(h, 2, 2)
        parity_original = sum(comb(4 * h - 1, 2 * d) * alpha(d, 2) ** 2 for d in range(4, h)) % 2
        parity_formula = (choose(h - 2, (h - 1) // 2) + h) % 2
        assert L22 % 2 == parity_original == parity_formula
        if h % 2:
            s = (h - 1) // 2
            assert parity_formula == (1 + int(s & (s - 1) == 0)) % 2
        else:
            assert parity_formula == 0
        parity_count += 1
        if h in (431, 433):
            large.append({"h": h, "original_diagonal_parity": parity_original,
                          "L22_mod_16": L22 % 16,
                          "L22_decimal_digits": len(str(abs(L22))),
                          "scope": "actual coefficient only; not evaluated VOA scalar"})
    return {"truncated_boundary_identities": boundary_count,
            "closed_matrix_entries_against_literal_hankel": matrix_count,
            "original_physical_compiler_vandermonde_coefficients": compiler_count,
            "general_diagonal_parities": diagonal_count,
            "L22_parities_checked": parity_count,
            "small_complete_blocks": retained, "large_auxiliary_prime_coefficients": large}


def madd(*matrices):
    return [[sum(m[i][j] for m in matrices) for j in range(len(matrices[0]))]
            for i in range(len(matrices[0]))]


def mscale(m, a):
    return [[a * x for x in row] for row in m]


def mmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def mzero(n):
    return [[0] * n for _ in range(n)]


def trace(m):
    return sum(m[i][i] for i in range(len(m)))


def msummation(terms, n):
    out = mzero(n)
    for coefficient, m in terms:
        out = madd(out, mscale(m, coefficient))
    return out


def rational_string(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else str(x.numerator) + "/" + str(x.denominator)


def check_matrix_traces():
    rng = Random(28931)
    size = 4
    I = [[int(i == j) for j in range(size)] for i in range(size)]
    r = [[int(j == i ^ 1) for j in range(size)] for i in range(size)]
    assert mmul(r, r) == I
    checks = 0
    examples = []
    noncommuting = False
    asymmetry_seen = False
    for h in (5, 6, 7, 8, 9, 11, 13):
        labels, coefficient = transform_matrix(h)
        J = (h - 1) // 2
        for fixture in range(6):
            E = {0: mscale(I, Fraction(3, (1, 2, 3)[fixture % 3]))}
            X = [[rng.randrange(-9, 10) for _ in range(size)] for _ in range(size)]
            E[1] = madd(X, mmul(r, mmul(X, r)))
            for j in range(2, J + 2):
                E[j] = [[Fraction(rng.randrange(-9, 10), (1, 2, 3)[fixture % 3])
                         for _ in range(size)] for _ in range(size)]
            O = {j: madd(mmul(r, mmul(E[j + 1], r)), mscale(E[j + 1], -1))
                 for j in range(1, J + 1)}
            operators = [E[j] if kind == "E" else O[j] for kind, j in labels]
            A = [msummation(((alpha(d, j) if kind == "E" else beta(d, j), operator)
                             for (kind, j), operator in zip(labels, operators)), size) for d in range(h)]
            for d in range(2, h):
                expected = msummation([((-1) ** d * comb(d - 1, k - 1), A[k]) for k in range(2, d + 1)], size)
                assert mmul(r, mmul(A[d], r)) == expected
            # Directly rebuild the complete original physical i-index sum.
            source = [msummation([((-1) ** h * choose(h + i - 1, 2 * h - d - 1), A[d])
                                  for d in range(h)], size) for i in range(2 * h + 1)]
            original = sum(trace(mmul(r, mmul(source[i], source[2 * h - i]))) for i in range(2 * h + 1))
            reduced = sum(coefficient[a][b] * trace(mmul(r, mmul(E[i], E[j])))
                          for a, (ki, i) in enumerate(labels) for b, (kj, j) in enumerate(labels)
                          if ki == kj == "E")
            assert original == reduced
            for j, odd in O.items():
                assert mmul(r, mmul(odd, r)) == mscale(odd, -1)
                assert trace(mmul(r, mmul(odd, odd))) == 0
                for even in E.values():
                    assert trace(mmul(r, madd(mmul(odd, even), mmul(even, odd)))) == 0
            if J >= 3:
                noncommuting |= mmul(E[2], E[3]) != mmul(E[3], E[2])
                asymmetry_seen |= trace(mmul(r, mmul(E[2], E[3]))) != trace(mmul(r, mmul(E[3], E[2])))
            checks += 1
            if fixture == 2:
                examples.append({"h": h, "ordinary_reflected_trace": rational_string(original),
                                 "reduced_ordered_sum": rational_string(reduced)})
    assert noncommuting and asymmetry_seen
    return {"original_compiler_noncommuting_rational_matrix_fixtures": checks,
            "noncommuting_even_coordinates_seen": noncommuting,
            "ordered_even_trace_asymmetry_seen": asymmetry_seen,
            "examples": examples,
            "warning": "formal matrix identities only, not holomorphic VOA examples"}


def check_state_residues():
    def word(x, y):
        return {(x, y): 1}

    def K(odd, y):
        return add(word(odd, y), scale(word(y, "r" + odd), -1))

    def product_with_Z(y, odd):
        return add(word(y, "r" + odd), word(y, odd))

    count = 0
    odd_residues = []
    for h in range(5, 25):
        labels, matrix = transform_matrix(h)
        names = [kind + str(j) for kind, j in labels]
        target, witness = {}, {}
        for a, (kind, _) in enumerate(labels):
            for b, (kind2, _) in enumerate(labels):
                if kind == "E" and kind2 == "E":
                    continue
                target = add(target, scale(word(names[a], names[b]), matrix[a][b]))
        for a, (kind, _) in enumerate(labels):
            if kind != "O":
                continue
            odd = names[a]
            q, residue = divmod(matrix[a][a], 2)
            witness = add(witness, scale(K(odd, odd), q), scale(product_with_Z(odd, odd), q),
                          scale(word(odd, odd), residue))
            if residue:
                odd_residues.append({"h": h, "label": odd, "coefficient_mod_2": residue})
            for b, (kind2, _) in enumerate(labels):
                if kind2 == "E" or (kind2 == "O" and a < b):
                    witness = add(witness, scale(K(odd, names[b]), matrix[a][b]),
                                  scale(product_with_Z(names[b], odd), matrix[a][b]))
        assert witness == target
        count += 1
    assert any(x == {"h": 7, "label": "O2", "coefficient_mod_2": 1} for x in odd_residues)
    return {"free_noncommuting_literal_state_comparisons": count,
            "undivided_odd_square_residues": odd_residues,
            "actual_augmented_source_record_change": {"sigma_1": 0, "sigma_2": 0},
            "source_tuple_policy": "physical-state comparison only; all other entries and marks fixed"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("integral-reflection-block-check.json"))
    args = parser.parse_args()
    record = {"status": "passed", "arithmetic": "exact integers and fractions; no dependencies",
              "original_source_sha": "adaae4f7dae63e75d0921576afbdae399a83a47b",
              "scope": "original complete physical-square block with both inputs < h; no claim for other blocks",
              "reflection": check_reflection(), "native_kernels": check_native_kernels(),
              "actual_coefficients": check_coefficients(), "ordinary_trace": check_matrix_traces(),
              "literal_comparison": check_state_residues()}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": record["status"], "output": str(args.output),
                      "all_weight_proof": "integral-reflection-block.md",
                      "L22_h7": next(x["L22"] for x in record["actual_coefficients"]["small_complete_blocks"] if x["h"] == 7),
                      "large_auxiliary_prime_coefficients": record["actual_coefficients"]["large_auxiliary_prime_coefficients"]}, indent=2))


if __name__ == "__main__":
    main()
