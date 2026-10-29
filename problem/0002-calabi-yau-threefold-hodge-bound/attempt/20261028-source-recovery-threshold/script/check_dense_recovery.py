#!/usr/bin/env python3
"""Exact arithmetic certificates for the dense even-surface continuation.

Universal claims are proved by polynomial identities and positive coefficients
after m=51+t, t>=0. Finite examples are labeled separately and do not certify
geometric hypotheses or actual Calabi--Yau realization. Standard library only.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import comb
from pathlib import Path


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(*polys):
    out = [0] * max(map(len, polys))
    for p in polys:
        for i, c in enumerate(p):
            out[i] += c
    return trim(out)


def scale(p, a):
    return trim([a * c for c in p])


def mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)


def power(p, n):
    out = [1]
    for _ in range(n):
        out = mul(out, p)
    return out


def shifted(p, b=51):
    """Exact ascending coefficients of p(b+t), using the binomial theorem."""
    return trim([
        sum(p[i] * comb(i, j) * b ** (i - j)
            for i in range(j, len(p)))
        for j in range(len(p))
    ])


def least_integer(predicate, lower=0):
    """For the monotone integer predicates explicitly used below."""
    if predicate(lower):
        return lower
    lo, hi = lower, max(1, lower + 1)
    while not predicate(hi):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if predicate(mid):
            hi = mid
        else:
            lo = mid
    return hi


def floor_cube_root_ratio(n, d):
    assert n >= 0 and d > 0
    return least_integer(lambda z: d * z ** 3 > n) - 1


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "output" / "dense-recovery-check.json")
    args = parser.parse_args()

    checks = []
    identities = []

    def positive(name, p, claim):
        coeffs = shifted(p)
        assert coeffs[0] > 0 and all(c >= 0 for c in coeffs), (name, coeffs)
        checks.append({
            "name": name,
            "polynomial_m_coefficients_ascending": trim(p),
            "after_m_equals_51_plus_t_coefficients_ascending": coeffs,
            "all_coefficients_nonnegative": True,
            "constant_coefficient_positive": True,
            "conclusion_for_every_real_m_at_least_51": claim,
        })

    def identity(name, actual, expected):
        assert trim(actual) == trim(expected), name
        identities.append({
            "name": name,
            "both_sides_coefficients_ascending": trim(actual),
            "exact": True,
        })

    m = [0, 1]
    one = [1]
    mp1 = [1, 1]
    mp2 = [2, 1]
    D = mul(mul(m, mp1), mp2)

    identity("D_m", D, [0, 2, 3, 1])
    positive(
        "dense_floor_lower_N_ge_m_minus_3",
        add(power(m, 4), [-36], scale(mul([-3, 1], D), -1)),
        "m^4-36-(m-3)D_m>0, so N0>=m-3 when V>=m^4.",
    )
    positive(
        "dense_floor_upper_N_le_m_plus_1",
        add(mul(mp2, D), scale(power(mp1, 4), -1), [36]),
        "(m+2)D_m-((m+1)^4-36)>0, so N0<=m+1 when V<(m+1)^4.",
    )
    positive(
        "positive_unmarked_cube_margin",
        add(D, scale(power(m, 3), -1)),
        "D_m-m^3>0. With N0<=(V-36)/D_m this implies V-N0*m^3>0.",
    )
    positive(
        "dense_nef_input_scalar_margin",
        [32, 32, -15, 1],
        "m^3-15m^2+32m+32>0; arithmetic margin in the inherited dense-point nef estimate.",
    )
    positive(
        "single_point_two_point_scalar_margin",
        add(power(m, 4), scale(power([5, 1], 3), -27)),
        "m^4>27(m+5)^3, hence V^(1/3)/3>m+5 for V>=m^4.",
    )

    envelopes = []
    for j, a, B in [(1, 6, 7), (2, 9, 10)]:
        k = [-j, 1]
        diff = add(D, scale(power(k, 3), -1))
        expected = [j ** 3, 2 - 3 * j * j, 3 + 3 * j]
        identity(f"D_m_minus_(m-{j})^3", diff, expected)
        positive(
            f"volume_envelope_j{j}_quadratic_majorant",
            add(scale(power(m, 2), a), scale(diff, -1)),
            f"D_m-(m-{j})^3 < {a}m^2.",
        )
        positive(
            f"volume_envelope_j{j}_final_denominator_numerator",
            add(scale(mul(m, mp1), 2 * a), [-36]),
            f"{a}m/(m+2)+1+36/D_m < {B}.",
        )
        positive(
            f"quadratic_point_contribution_j{j}",
            add(mul(m, mp2), scale(power(k, 2), -1)),
            f"(m-{j})^2/[m(m+2)]<1.",
        )
        envelopes.append({
            "j": j,
            "k": f"m-{j}",
            "volume_envelope": f"0<V-N0*k^3<{B}*V^(3/4)",
            "point_square_envelope": "N0*k^2<V^(3/4)",
            "proof_chain": [
                "N0>(V-36)/D_m-1",
                "(V-N0*k^3)/x^3 < x*(D_m-k^3)/D_m +(k/x)^3*(1+36/D_m)",
                f"previous expression < {a}*m/(m+2)+1+36/D_m < {B}",
                "N0*k^2/x^3 < x*k^2/D_m < k^2/[m(m+2)] < 1",
            ],
        })

    constants = []
    for q, B, very_ample_multiple, expected in [
        (2, 10, 6, (92, -37, 1048, -722)),
        (4, 7, 16, (336, -73, 2976, -1874)),
    ]:
        hodge_difference_c_coefficient = 3 * very_ample_multiple
        rho_lead = Fraction(q ** 3 * B + 2 * q * q + 48 * q, 2)
        rho_const = Fraction(-36 * q - 2, 2)
        sum_lead = q ** 3 * B + 2 * q * q + 48 * (
            q + hodge_difference_c_coefficient
        )
        sum_const = -36 * (q + hodge_difference_c_coefficient) - 2
        actual = (rho_lead, rho_const, sum_lead, sum_const)
        assert actual == expected
        assert rho_lead.denominator == rho_const.denominator == 1
        constants.append({
            "q": q,
            "k": "m-2" if q == 2 else "m-1",
            "very_ample_multiple_on_original_target": very_ample_multiple,
            "chern_e_plus_coefficient_c": 6 * very_ample_multiple,
            "rho_plus_N0": {
                "V_three_quarters_coefficient": int(rho_lead),
                "constant_term": int(rho_const),
                "strict": True,
            },
            "hodge_sum": {
                "V_three_quarters_coefficient": sum_lead,
                "N0_coefficient": -2,
                "constant_term": sum_const,
                "strict": True,
            },
        })

    # Exact radical arithmetic for the rationalized primitive-quartic bound.
    # (a,b) denotes a+b*sqrt(51).
    def radical_mul(z, w):
        a, b = z
        c, d = w
        return (a * c + 51 * b * d, a * d + b * c)

    constant = (Fraction(51), Fraction(-5))
    denominator = (Fraction(1), Fraction(5, 51))
    assert radical_mul(constant, denominator) == (Fraction(26), Fraction(0))
    assert 51 ** 2 > 25 * 51
    # (1-y)(1+y)=1-y^2 proves the symbolic rationalization.
    identity("one_minus_y_times_one_plus_y", mul([1, -1], [1, 1]), [1, 0, -1])
    positive(
        "strict_binomial_cube_slack",
        add(power([2, 1], 3), scale(mul(mul(m, mp1), mp2), -1)),
        "(q+2)^3-6*binom(q+2,3)=3q^2+10q+8>0 for q>=51; the raw coefficients also prove it for q>=0.",
    )
    assert all(c > 0 for c in [8, 10, 3])
    quartic = {
        "assumptions": [
            "0<=Delta<V",
            "q4<=V-sqrt(V*(V-Delta))",
            "Delta<26*m^3, m=floor(V^(1/4))>=51",
        ],
        "identity": "V-sqrt(V*(V-Delta))=Delta/(1+sqrt(1-Delta/V))",
        "ratio_bound": "Delta/V<26/m<=26/51",
        "square_root_lower_bound": "sqrt(1-Delta/V)>5/sqrt(51)",
        "exact_constant": "26/(1+5/sqrt(51))=51-5*sqrt(51)",
        "positive_constant_certificate": "51^2>25*51",
        "radical_product_certificate": "(51-5*sqrt(51))*(1+5*sqrt(51)/51)=26",
        "conclusion": "q4<(51-5*sqrt(51))*V^(3/4)",
        "asymptotic_conclusion": "q4<=(13+o(1))*V^(3/4) if V tends to infinity",
        "geometric_q4_bound_is_an_input_not_computationally_proved": True,
    }

    # These examples test only the exact integer rounding and implications in
    # signed-adjoint-source-barrier.md. They are deliberately not called universal certificates.
    input_pairs = []
    for Delta in [1, 7, 53]:
        for n in [8, 9, 17, 64]:
            for offset in [-1, 0, 1]:
                V = 2 * Delta * n ** 3 + offset
                if V >= 2 * Delta * 8 ** 3:
                    input_pairs.append((V, Delta))
    for mm in [10 ** 6, 2 * 10 ** 9]:
        input_pairs.append((mm ** 4, 26 * mm ** 3 - 1))

    critical_records = []
    small_volume_records = []
    for V, Delta in input_pairs:
        assert Delta > 0 and V >= 2 * Delta * 8 ** 3
        floor_t = floor_cube_root_ratio(V, 2 * Delta)
        rr = (floor_t - 3) // 2
        q = 2 * rr + 1
        assert q >= 1 and q % 2 == 1
        assert 2 * Delta * (q + 2) ** 3 <= V
        assert V < 2 * Delta * (q + 4) ** 3
        assert V < 2 * Delta * (2 * q) ** 3
        assert 12 * Delta * comb(q + 2, 3) <= V
        assert 2 * Delta * q ** 3 < V
        assert Delta ** 4 < 26 ** 4 * V ** 3
        critical_records.append({
            "V": V, "Delta": Delta, "floor_t": floor_t, "r": rr, "q": q,
        })

        q_min = least_integer(
            lambda z: 12 * Delta * (comb(z + 2, 3) - 1) >= V,
            lower=1,
        )
        assert 2 * Delta * (q_min + 2) ** 3 > V
        assert 2 * Delta * (2 * q_min) ** 3 > V
        if q_min > 1:
            assert 12 * Delta * (comb(q_min + 1, 3) - 1) < V
        small_volume_records.append({
            "V": V, "Delta": Delta,
            "least_q_satisfying_section_loss_at_least_V_over_12": q_min,
        })

    fixed_divisor_records = []
    fixed_inputs = [
        (1024, 1), (1458, 1), (2 * 7 * 17 ** 3 + 1, 7),
        (2 * 53 * 64 ** 3 - 1, 53),
        (10 ** 24, 26 * 10 ** 18 - 1),
    ]
    for V, Delta in fixed_inputs:
        for p in [1, 2, 7, 31]:
            def fixed_premise(rr):
                q = p + 2 * rr
                s = (q + p - 1) // p
                return 6 * Delta * (comb(s + 2, 3) - 1) >= V - 6

            rr = least_integer(fixed_premise)
            q = p + 2 * rr
            s = (q + p - 1) // p
            assert s * p >= q and (s - 1) * p < q
            assert Delta * (s + 2) ** 3 > V
            assert Delta * (4 * p + 2 * rr) ** 3 > V * p ** 3
            if rr > 0:
                assert not fixed_premise(rr - 1)
            fixed_divisor_records.append({
                "V": V, "Delta": Delta, "p": p,
                "least_r_satisfying_numeric_necessary_condition": rr,
                "q": q, "s": s,
            })

    report = {
        "status": "PASS",
        "purpose": "Exact arithmetic audit, not a geometric verification.",
        "universal_algebraic_certificates": {
            "method": "Exact integer polynomial identities and nonnegative coefficients after m=51+t with positive constant term, t>=0.",
            "domain": {
                "V": "positive integer",
                "m": "floor(V^(1/4))>=51",
                "N0": "floor((V-36)/(m*(m+1)*(m+2)))",
                "x": "positive real fourth root of V",
            },
            "identities": identities,
            "positive_polynomials": checks,
            "floor_envelopes": envelopes,
            "hodge_coefficients": constants,
            "primitive_quartic_rationalization": quartic,
        },
        "sampled_exact_integer_checks": {
            "warning": "Finite arithmetic instances only. They prove no geometric realization, no source minimality, no image dimension, and no threshold estimate for the old normal-closure branch.",
            "critical_rounding": {
                "sample_count": len(critical_records),
                "verified_integer_formulas": [
                    "2*Delta*(q+2)^3<=V<2*Delta*(q+4)^3",
                    "q=2*floor((t-3)/2)+1 with t=(V/(2*Delta))^(1/3), established by the exact cube bracket",
                    "2*Delta*(2*q)^3>V, hence 2/q<4/t",
                    "12*Delta*binom(q+2,3)<=V",
                    "2*Delta*q^3<V",
                    "Delta^4<26^4*V^3",
                ],
                "records": critical_records,
            },
            "small_volume_necessary_condition": {
                "sample_count": len(small_volume_records),
                "premise": "12*Delta*(binom(q+2,3)-1)>=V",
                "conclusions": [
                    "2*Delta*(q+2)^3>V",
                    "2*Delta*(2*q)^3>V for these t>=8 (the mathematical argument only needs t>=4)",
                ],
                "records": small_volume_records,
            },
            "higher_degree_fixed_divisor_necessary_condition": {
                "sample_count": len(fixed_divisor_records),
                "premise": "6*Delta*(binom(s+2,3)-1)>=V-6, q=p+2r, s=ceil(q/p)",
                "conclusions": [
                    "Delta*(s+2)^3>V",
                    "Delta*(4p+2r)^3>V*p^3, equivalent to r/p>(((V/Delta)^(1/3))-4)/2",
                ],
                "records": fixed_divisor_records,
            },
        },
        "not_certified": [
            "Actual multipoint nefness or the adopted positivity input",
            "Incidence geometry and source minimality",
            "Perverse restriction, torsion cancellation, or the singular-Chern theorem",
            "The internal all-Chern Du Val and quartic-generation inputs",
            "Existence of a minimum-selector CY with nonempty curvilinear base",
            "A uniform source volume bound or a lower bound for the old quartic MMP threshold",
        ],
    }
    args.output.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps({
        "status": report["status"],
        "universal_positive_polynomial_certificates": len(checks),
        "universal_polynomial_identities": len(identities),
        "critical_rounding_samples": len(critical_records),
        "small_volume_necessary_condition_samples": len(small_volume_records),
        "higher_degree_necessary_condition_samples": len(fixed_divisor_records),
        "output": str(args.output),
    }))


if __name__ == "__main__":
    main()

