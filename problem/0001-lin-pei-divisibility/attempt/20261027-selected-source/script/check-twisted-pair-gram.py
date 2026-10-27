#!/usr/bin/env python3
"""Exact adjunction coefficients and one original source cross coefficient.

These are formal-coordinate and original-compiler checks. They do not assign
values to VOA observations, assume a seed self-dual lattice, or scan VOA families.
"""

from fractions import Fraction as F
from functools import lru_cache
from math import comb
from pathlib import Path
import argparse
import importlib.util
import json
import sys

sys.dont_write_bytecode = True


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    out = importlib.util.module_from_spec(spec)
    sys.modules[name] = out
    spec.loader.exec_module(out)
    return out


def choose(a, k):
    if k < 0:
        return F(0)
    value = F(1)
    for i in range(k):
        value *= F(a - i, i + 1)
    return value


def clean(p):
    return {k: v for k, v in p.items() if v}


def add(a, b, scale=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, F(0)) + scale * v
    return clean(out)


def mul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, F(0)) + x * y
    return clean(out)


def binomial_polynomial(order, sign=1):
    """binom(sign*u, order), as a rational polynomial in an indeterminate u."""
    out = {0: F(1)}
    for j in range(order):
        out = {k: v / (j + 1) for k, v in mul(out, {1: F(sign), 0: F(-j)}).items()}
    return clean(out)


def check_coordinate_inversion(order=12):
    # The local cover is f_u(x)=(1+x)^u-1. Check both compositions with
    # I(x)=-x/(1+x), as polynomial identities for arbitrary u, not samples.
    cover = [binomial_polynomial(k) for k in range(order + 1)]
    inverse_cover = [{0: F(1)}]
    comparisons = 0
    for k in range(1, order + 1):
        left = {}
        for r in range(1, k + 1):
            left = add(left, cover[r], (-1)**r * choose(-r, k - r))
        expected = binomial_polynomial(k, -1)
        assert left == expected, (k, left, expected)
        recursive = {}
        for r in range(1, k + 1):
            recursive = add(recursive, mul(cover[r], inverse_cover[k - r]), -1)
        inverse_cover.append(recursive)
        assert recursive == expected, (k, recursive, expected)
        comparisons += 2
    return {"formal_orders": order, "polynomial_identities_in_cover_exponent": comparisons,
            "scope": "commuting cover/inversion chart identity; no chosen VOA or numerical cover exponent"}


def check_casimir_adjunction():
    comparisons = 0
    for d in range(1, 17):
        for delta in range(-12, 13):
            for e in range(d + 1):
                literal = sum((-1)**b * comb(d - 1, b)
                              * choose(d - b + delta - 1, d - b - e)
                              for b in range(d))
                assert literal == choose(delta, d - e), (d, delta, e)
                assert literal.denominator == 1
                comparisons += 1
    return {"complete_integer_convolution_coefficients": comparisons,
            "retained_terms": "all positive L1 components and all Hasse reflection descendants, including vacuum boundary"}


def polynomial_power(p, n):
    out = {0: 1}
    for _ in range(n):
        out = mul(out, p)
    return out


def check_pair_and_section_adjunction():
    collision_checks = mode_checks = section_checks = 0
    cases = []
    # These are entire monomial bases of polynomial carriers, not VOA examples.
    for n, m, kappa, p in [(1, 5, 1, 2), (1, 7, 1, 3), (2, 5, 2, 3)]:
        h, alpha, N = n*m, 1 - F(n, m), 2*n*m
        common = polynomial_power(dict.fromkeys(range(p), F(1)), N)
        for l, j in [(0, 0), (p, 0), (0, p), (p, 2*p)]:
            Lj, Ll = 2*h+j-kappa-1, 2*h+l-kappa-1
            degree = 3*h+j+l-kappa-1
            a_j, a_l = (2*h+j-p-2)//p, (2*h+l-p-2)//p
            residue = p-kappa
            assert (Lj-1) % p == (Ll-1) % p == residue
            M = ((2*p+1)*h+j+l-1)//p-1
            for r in range(degree+1):
                # P=t^r. Compare the complete collision coefficients after
                # the new Casimir-adjoint convolution, from either endpoint.
                other = [choose(r-alpha-Ll, e) for e in range(degree+3)]
                for d in range(degree+3):
                    got = sum(choose(l-j, d-e)*other[e] for e in range(d+1))
                    assert got == choose(r-alpha-Lj, d)
                    collision_checks += 1
                for k in range(-N, degree+N+1):
                    v = k+1+r-Lj-N
                    reverse_v = (k+l-j)+1+r-Ll-N
                    assert reverse_v == v
                    value = comb(N+v-1, v) if v >= 0 else 0
                    reversed_value = comb(N+reverse_v-1, reverse_v) if reverse_v >= 0 else 0
                    assert value == reversed_value
                    mode_checks += 1
                for s in range(M+1):
                    left = common.get(residue+p*s-r, 0)
                    right = common.get((Ll-1) % p+p*s-r, 0)
                    assert left == right
                    # The two section prefactors encode exactly the mode shift.
                    assert a_l-a_j == (l-j)//p
                    section_checks += 1
            cases.append({"n": n, "m": m, "kappa": kappa, "prime": p,
                          "output_l": l, "input_j": j,
                          "complete_polynomial_basis_size": degree+1,
                          "section_rows": M+1})
    return {"scope": "all monomial coefficients in the stated formal carriers; no independent observation values",
            "collision_adjoint_comparisons": collision_checks,
            "literal_mode_shift_comparisons": mode_checks,
            "finite_section_adjoint_coefficients": section_checks,
            "cases": cases}


def original_cross_coefficient(cc, cg, sp):
    h, beta, kappa, p, middle = 5, F(1, 5), 1, 2, 16
    source = cc.full_H(h, beta, kappa)
    grouped = {}
    for (a, q, qp), value in source.items():
        grouped.setdefault((q, qp), []).append((a, comb(h-1, a-h)*value))
    ordered = {}
    contribution_rows = []
    for q, qp in [(4, 8), (8, 4)]:
        weighted = grouped.get((q, qp), [])
        value = cc.source_polynomial(h, beta, weighted, q, qp).get(middle, F(0))
        pieces = []
        for a, coefficient in weighted:
            piece = cc.source_polynomial(h, beta, [(a, coefficient)], q, qp).get(middle, F(0))
            pieces.append({"a": a, "word_coefficient": str(piece), "residue_mod2": cg.residue(piece, 2)})
        assert sum(F(x["word_coefficient"]) for x in pieces) == value
        ordered[q, qp] = value
        contribution_rows.append({"q": q, "q_prime": qp,
                                  "complete_word_coefficient": str(value),
                                  "residue_mod2": cg.residue(value, 2), "all_original_a_contributions": pieces})
    assert ordered[4, 8] == 0 and cg.residue(ordered[8, 4], 2) == 1

    def b(q, s):
        v = s-2*h+(q-middle-h+p+1)//p
        assert (q-middle-h+p+1) % p == 0
        return comb(2*h+v-1, v) if v >= 0 else 0

    # Keep every possible original sparse outer row at this middle grade.
    # J0=q+q'+2 <= middle; no row with larger sum can contribute.
    candidates = []
    exact_cross = F(0)
    odd_contributors = []
    for q in range(0, middle-1, p):
        for qp in range(0, middle-1-q, p):
            factor = b(q, 15)*b(qp, 17)+b(q, 17)*b(qp, 15)
            value = cc.source_polynomial(h, beta, grouped.get((q, qp), []), q, qp).get(middle, F(0))
            exact_cross -= factor*value
            if factor:
                candidates.append({"q": q, "q_prime": qp, "section_cross_coefficient": factor,
                                   "word_residue_mod2": cg.residue(value, 2)})
            if factor % p and cg.residue(value, p):
                odd_contributors.append([q, qp])
    assert odd_contributors == [[8, 4]]
    assert cg.residue(exact_cross, 2) == 1

    # The whole already-established h=5 modular source provides a useful
    # independent coefficient-collection check. It is an original compiler,
    # not a family of arbitrarily assigned Gram entries.
    modular = cg.modular_weighted_H(h, beta, kappa, p)
    groups = {}
    for (a, q, qp), value in modular.items():
        groups.setdefault((q, qp), []).append((a, value))
    matrix_entry = 0
    for (q, qp), weighted in groups.items():
        if q % p or qp % p:
            continue
        p0 = h+qp+beta
        normal = [sum(value*cg.binom_mod(-p0, r-(2*h-a-1), p)
                      for a, value in weighted) % p for r in range(2*h)]
        word = sp.newton_to_words(normal, q+qp+2)
        if middle in word:
            matrix_entry -= word[middle]*(b(q, 15)*b(qp, 17)+b(q, 17)*b(qp, 15))
    assert matrix_entry % p == cg.residue(exact_cross, p)
    return {"scope": "one retained original coefficient obstruction; no claim about its actual Gram value or VOA realization",
            "configuration": {"n": 1, "m": 5, "kappa": 1, "prime": 2, "middle_j": 16},
            "original_word_rows": contribution_rows,
            "all_nonzero_section_candidate_coefficients": candidates,
            "odd_contributing_original_pairs": odd_contributors,
            "collected_section_coordinates": [15, 17],
            "exact_collected_cross_coefficient": str(exact_cross),
            "collected_cross_residue_mod2": cg.residue(exact_cross, p),
            "primitive_scope": "retained at j=0; cannot affect this j=16 coefficient",
            "highest_vacuum_scope": "no top row extracted or discarded in this original word comparison"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--support-dir", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cc = module("pair_gram_complete_compiler", args.support_dir/"check-complete-compiler.py")
    cg = module("pair_gram_complete_congruences", args.support_dir/"check-complete-source-congruences.py")
    sp = module("pair_gram_prime_section", args.support_dir/"check-prime-spaced-observations.py")
    result = {"status": "passed", "arithmetic": "exact rational/integer and rational polynomials; standard library only",
              "coordinate_inversion": check_coordinate_inversion(),
              "casimir_adjunction": check_casimir_adjunction(),
              "pair_and_section_adjunction": check_pair_and_section_adjunction(),
              "retained_source_cross_coefficient": original_cross_coefficient(cc, cg, sp),
              "limits": "no universal Gram valuation, reflection-only endpoint equality, seed self-duality, or holomorphic VOA example is asserted"}
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"status": "passed", "output": str(args.output),
                      "coordinate_polynomial_identities": result["coordinate_inversion"]["polynomial_identities_in_cover_exponent"],
                      "integer_adjunction_coefficients": result["casimir_adjunction"]["complete_integer_convolution_coefficients"],
                      "source_cross_residue_mod2": result["retained_source_cross_coefficient"]["collected_cross_residue_mod2"]}, indent=2))


if __name__ == "__main__":
    main()
