"""Exact arithmetic certificates for the half-canonical module and jet budget.

Install in this attempt's script/ directory and run:
  uv run --no-project python script/check_module_jet_budget.py

The default report is ../output/module-jet-budget-check.json, relative to
the installed script directory. A scratch copy can be checked with:
  uv run --no-project python /tmp/cy11-check-module-jet-budget.py \
    --output /tmp/cy11-module-jet-budget-check.json

Only the Python standard library is used. All coefficients are Fractions.
These are formal identities and coefficientwise inequality certificates,
not numerical sampling. They do not certify any geometric hypothesis,
cohomological theorem, actual minimum selector, or uniform volume bound.
"""

import argparse
import json
from fractions import Fraction
from math import comb
from pathlib import Path


# Sparse polynomials over Q. A monomial is a sorted tuple of (name, power).
def constant(value):
    value = Fraction(value)
    return {(): value} if value else {}


def variable(name):
    return {((name, 1),): Fraction(1)}


def add(*polys):
    result = {}
    for poly in polys:
        for monomial, coefficient in poly.items():
            result[monomial] = result.get(monomial, Fraction(0)) + coefficient
    return {m: c for m, c in result.items() if c}


def scale(poly, scalar):
    return {m: c * Fraction(scalar) for m, c in poly.items() if c * scalar}


def sub(left, right):
    return add(left, scale(right, -1))


def mul(*polys):
    result = constant(1)
    for poly in polys:
        product = {}
        for left, a in result.items():
            for right, b in poly.items():
                powers = dict(left)
                for name, power in right:
                    powers[name] = powers.get(name, 0) + power
                monomial = tuple(sorted(powers.items()))
                product[monomial] = product.get(monomial, Fraction(0)) + a * b
        result = {m: c for m, c in product.items() if c}
    return result


def power(poly, exponent):
    assert exponent >= 0
    return mul(*(poly for _ in range(exponent)))


def substitute(poly, replacements):
    terms = []
    for monomial, coefficient in poly.items():
        term = constant(coefficient)
        for name, exponent in monomial:
            term = mul(term, power(replacements.get(name, variable(name)), exponent))
        terms.append(term)
    return add(*terms)


def coefficients(poly):
    """JSON records explicitly retain every rational coefficient."""
    return [
        {"monomial": dict(monomial), "coefficient": str(coefficient)}
        for monomial, coefficient in sorted(poly.items())
    ]


def identity(name, left, right):
    residual = sub(left, right)
    assert not residual, (name, coefficients(residual))
    return {"name": name, "residual_coefficients": [], "verified": True}


def nonnegative(name, poly, domain, positive_constant=False):
    assert all(c >= 0 for c in poly.values()), (name, coefficients(poly))
    if positive_constant:
        assert poly.get((), Fraction(0)) > 0, name
    return {
        "name": name,
        "domain": domain,
        "coefficients": coefficients(poly),
        "nonnegative_coefficients": True,
        "strictly_positive_constant": positive_constant,
        "verified": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parents[1]
        / "output"
        / "module-jet-budget-check.json",
    )
    args = parser.parse_args()
    n, V, c, Delta, r, d, j, k, a, u, b, t, x = (
        variable(name)
        for name in ("n", "V", "c", "Delta", "r", "d", "j", "k", "a", "u", "b", "t", "x")
    )
    one = constant(1)
    certificates = []

    # Full RR minus the exact length of the (n-1)-st ideal thickening.
    rr = add(scale(mul(V, power(n, 3)), Fraction(1, 6)),
             scale(mul(c, n), Fraction(1, 12)))
    fat_length = scale(mul(Delta, add(n, one), n, sub(n, one)), Fraction(1, 6))
    half_rr = add(scale(mul(sub(V, Delta), power(n, 3)), Fraction(1, 6)),
                  scale(mul(add(c, scale(Delta, 2)), n), Fraction(1, 12)))
    certificates.append(identity("halfcanonical_RR_subtraction", sub(rr, fat_length), half_rr))

    # r=V/6+c/12 and d=V-Delta give a Hilbert polynomial in r,d.
    h = add(scale(mul(d, sub(power(n, 3), n)), Fraction(1, 6)), mul(r, n))
    rd = {"r": add(scale(V, Fraction(1, 6)), scale(c, Fraction(1, 12))),
          "d": sub(V, Delta)}
    certificates.append(identity("RR_rewrite_in_r_and_d", substitute(h, rd), half_rr))

    # h^0(N_0)=1 is retained separately from the cubic Hilbert polynomial.
    values = [one] + [substitute(h, {"n": constant(index)}) for index in range(1, 5)]
    expected = [one, sub(r, constant(4)), add(d, scale(r, -2), constant(6)),
                sub(r, constant(4)), one]
    numerator_records = []
    for degree in range(5):
        actual = add(*(scale(values[degree - offset], (-1) ** offset * comb(4, offset))
                       for offset in range(degree + 1)))
        certificates.append(identity(f"Hilbert_numerator_degree_{degree}", actual, expected[degree]))
        numerator_records.append({"degree": degree, "coefficients": coefficients(actual)})
    fourth_difference = add(*(
        scale(substitute(h, {"n": sub(n, constant(offset))}), (-1) ** offset * comb(4, offset))
        for offset in range(5)
    ))
    certificates.append(identity("cubic_fourth_difference_zero_for_all_n", fourth_difference, {}))

    # The codimension of an order-j point in degree j+1 on P^2.
    fat_codim = scale(sub(mul(add(j, constant(3)), add(j, constant(2))),
                         mul(add(j, one), j)), Fraction(1, 2))
    certificates.append(identity("fat_point_codimension", fat_codim, add(scale(j, 2), constant(3))))
    jet_sum = add(power(j, 2), scale(j, 2))
    certificates.append(identity("jet_sum_initial_value", substitute(jet_sum, {"j": constant(0)}), {}))
    certificates.append(identity("jet_sum_telescope", sub(substitute(jet_sum, {"j": add(j, one)}), jet_sum),
                                 add(scale(j, 2), constant(3))))

    # x=sqrt(r/Delta), k=floor(x)>=6, j=k-2, x=k+u, 0<=u<1.
    # The substitutions k=6+a and Delta=1+b certify the full domain
    # r/Delta>=36 with integral Delta>=1; there is no endpoint sampling.
    j_in_k = sub(k, constant(2))
    x_in_ku = add(k, u)
    budget_gap = sub(power(x_in_ku, 2), substitute(jet_sum, {"j": j_in_k}))
    expected_gap = add(scale(k, 2), scale(mul(k, u), 2), power(u, 2))
    certificates.append(identity("normalized_budget_gap", budget_gap, expected_gap))
    shifted_gap = substitute(budget_gap, {"k": add(constant(6), a)})
    certificates.append(nonnegative("normalized_budget_gap_at_least_12",
                                     sub(shifted_gap, constant(12)), "a>=0, u>=0"))
    section_gap_minus_two = sub(mul(add(one, b), shifted_gap), constant(2))
    certificates.append(nonnegative("r_minus_Delta_times_jet_cost_exceeds_2",
                                     section_gap_minus_two, "a>=0, u>=0, b=Delta-1>=0", True))
    certificates.append(identity("j_at_least_4", substitute(j_in_k, {"k": add(constant(6), a)}),
                                 add(constant(4), a)))
    twice_j_minus_x = sub(scale(j_in_k, 2), x_in_ku)
    shifted_comparison = substitute(twice_j_minus_x,
                                     {"k": add(constant(6), a), "u": sub(one, t)})
    certificates.append(identity("twice_j_minus_x_identity", shifted_comparison, add(one, a, t)))
    certificates.append(nonnegative("j_greater_than_x_over_2", shifted_comparison,
                                     "a>=0, t=1-u>0", True))
    certificates.append(identity("positive_square_comparison_factorization",
                                 sub(scale(power(j, 2), 4), power(x, 2)),
                                 mul(sub(scale(j, 2), x), add(scale(j, 2), x))))
    # With V>0, Delta>0 and r>0, the preceding certificate gives
    # V/j^2 <= 4V Delta/r. The remaining inequality uses c>=0 only.
    final_degree_gap = sub(scale(mul(r, Delta), 24), scale(mul(V, Delta), 4))
    certificates.append(identity("r_times_24Delta_minus_4VDelta_over_r",
                                 substitute(final_degree_gap, rd), scale(mul(c, Delta), 2)))

    # These are index checks only, not a machine proof of local duality.
    index_records = []
    for cotangent_i, positive_weight, expected_omega_i, expected_symbolic_i in (
        (2, 3, 2, 3), (3, 4, 1, 2), (4, 5, 0, 1)
    ):
        omega_i = 4 - cotangent_i
        symbolic_i = omega_i + 1
        assert (omega_i, symbolic_i) == (expected_omega_i, expected_symbolic_i)
        assert symbolic_i == 5 - cotangent_i
        index_records.append({
            "cotangent_index": cotangent_i,
            "cotangent_weight": -positive_weight,
            "Omega_local_cohomology_index": omega_i,
            "symbolic_thickening_local_cohomology_index": symbolic_i,
            "positive_internal_degree": positive_weight,
            "polynomial_ring_Ext_index": f"N-{symbolic_i}",
            "polynomial_ring_Ext_internal_degree": -positive_weight,
            "polynomial_ring_canonical_module": "P(-sigma)",
            "verified": True,
        })

    report = {
        "status": "all exact arithmetic certificates passed",
        "method": "Fraction polynomial identities; coefficientwise positivity; no sampling",
        "scope": "Arithmetic only. No geometric theorem or actual-selector existence is certified; no uniform V-bound follows.",
        "halfcanonical_RR": "(V-Delta)n^3/6+(c+2Delta)n/12",
        "Hilbert_numerator_coefficients": numerator_records,
        "Hilbert_tail_reason": "For n>=5 all five Hilbert values are cubic-polynomial values; their fourth difference is identically zero.",
        "jet_bound_assumptions": [
            "V>0, c>=0, r=V/6+c/12, integral Delta>=1",
            "r/Delta>=36, x=sqrt(r/Delta), k=floor(x), j=k-2",
            "k=6+a with a>=0; x=k+u with 0<=u<1; Delta=1+b with b>=0",
            "The geometric subbranch must separately supply dim(W_j)>=r-Delta(j^2+2j) and source-curve degree<=V/j^2.",
        ],
        "jet_bound_conclusions": [
            "j>=4; r-Delta(j^2+2j)>=12Delta>=12>2",
            "j>=sqrt(r/Delta)/2",
            "V/j^2<=4VDelta/r<=24Delta",
            "The last expression bounds the stated source-curve degrees only, not a source-divisor volume.",
        ],
        "certificates": certificates,
        "symbolic_local_dual_indices": index_records,
        "index_check_limitation": "The cotangent comparison, symbolic-ideal identification and local-duality theorems remain mathematical inputs.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(args.output), "status": report["status"],
                      "polynomial_certificates": len(certificates), "index_checks": len(index_records)}))


if __name__ == "__main__":
    main()
