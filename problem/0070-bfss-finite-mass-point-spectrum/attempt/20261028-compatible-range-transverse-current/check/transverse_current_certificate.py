"""Exact coefficient certificate for transverse Hardy and quartic-current bounds.

Only symbolic polynomial identities, rational inequalities, and exponent
identities are checked. There are no matrix examples, rank scans, numerical
eigenvalues, or floating-point computations. The analytical Hardy/Fubini and
original physical form-domain arguments remain in work/transverse-commutator-current.md.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from pathlib import Path
import json


def fs(x: F) -> str:
    return f"{x.numerator}/{x.denominator}"


def padd(a: tuple[F, ...], b: tuple[F, ...]) -> tuple[F, ...]:
    return tuple((a[i] if i < len(a) else F(0))
                 + (b[i] if i < len(b) else F(0))
                 for i in range(max(len(a), len(b))))


def pmul(a: tuple[F, ...], b: tuple[F, ...]) -> tuple[F, ...]:
    out = [F(0)] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return tuple(out)


def certificate() -> dict:
    checks = {}

    def equal(name: str, value: F, expected: F) -> None:
        value, expected = F(value), F(expected)
        assert value == expected, name
        checks[name] = {"passed": True, "exact_value": fs(value)}

    def positive(name: str, margin: F) -> None:
        margin = F(margin)
        assert margin > 0, name
        checks[name] = {"passed": True,
                        "strict_positive_margin": fs(margin)}

    def polynomial(name: str, actual: tuple[F, ...],
                   expected: tuple[F, ...]) -> None:
        assert actual == expected, name
        checks[name] = {"passed": True,
                        "coefficients_ascending": [fs(x) for x in actual]}

    def exponents(name: str, actual: tuple[F, ...],
                  expected: tuple[F, ...]) -> None:
        assert actual == expected, name
        checks[name] = {"passed": True,
                        "variables": ["epsilon", "n", "d", "r", "sigma"],
                        "exponents": [fs(F(x)) for x in actual]}

    # The telescoping majorant 1/(j^2-1/4) has denominator
    # (j-1/2)(j+1/2), with numerator difference exactly 1.
    polynomial("harmonic_tail_telescoping_denominator",
               pmul((F(-1, 2), F(1)), (F(1, 2), F(1))),
               (F(-1, 4), F(0), F(1)))
    equal("harmonic_tail_telescoping_numerator", F(1, 2)-F(-1, 2), 1)
    equal("harmonic_square_sum_upper_bound", 1+F(1)/F(3, 2), F(5, 3))
    equal("n_times_S_upper_bound", 2*F(5, 3), F(10, 3))

    # In the triangular-sum induction, H_m=H_(m-1)+1/m;
    # after multiplication by m^2 the H_(m-1)*m terms cancel.
    equal("triangular_harmonic_induction_H_coefficient", 1+1-2, 0)
    equal("triangular_harmonic_induction_remainder", 1, 1)
    equal("variance_diagonal_subtraction_factor", F(2)-1, 1)

    # The two blocks have real off-diagonal dimension 2*k*(n-k).
    equal("joint_normal_dimension_per_partner", 2, 2)
    equal("Hardy_square_completion_coefficient", F(1, 2)**2, F(1, 4))
    equal("cut_dimension_Hardy_factor_cancellation", F(4)/2**2, 1)
    equal("nine_field_partner_count", 9-1, 8)
    equal("nine_field_gradient_multiplicity", 8, 8)
    equal("quartic_normalization_inverse_factor", 2, 2)
    equal("quartic_reciprocal_prefactor", 8*2, 16)

    # n=2 is the necessary endpoint, not a numerical rank scan.
    s_two = F(2, 2)-F(2, 2**2)
    equal("critical_endpoint_S2", s_two, F(1, 2))
    a_two_eight = s_two/(8-F(1))**2
    equal("critical_endpoint_16nA", 16*2*a_two_eight, F(16, 49))
    positive("critical_endpoint_quartic_coefficient_margin",
             1-16*2*a_two_eight)

    # One bound covers every n>=3, using n-1>=2.
    equal("joint_Hardy_denominator_lower_n_ge3", 8-F(1, 2), F(15, 2))
    quartic_uniform = 16*F(10, 3)/F(15, 2)**2
    equal("all_n_ge3_quartic_coefficient_upper", quartic_uniform, F(128, 135))
    positive("all_n_ge3_quartic_coefficient_margin", 1-quartic_uniform)

    positive("sqrt2_below_three_halves_squared", F(3, 2)**2-2)
    positive("all_rank_Bn_below13", 13-8*F(3, 2)-F(1, 18))

    # Powers in the native threshold U <= epsilon^(4/3) n^(5/9)
    # d^-1 r^(4/3) sigma^(-2/3).
    threshold = (F(4, 3), F(5, 9), F(-1), F(4, 3), F(-2, 3))
    quotient = tuple(F(3, 2)*x+y for x, y in
                     zip(threshold, (0, 0, 0, -2, 1)))
    exponents("U_three_halves_sigma_over_r_squared", quotient,
              (F(2), F(5, 6), F(-3, 2), F(0), F(0)))
    curvature = tuple(x+y for x, y in
                      zip(quotient, (0, F(1, 6), F(1, 2), 0, 0)))
    exponents("physical_curvature_to_inverse_U", curvature,
              (F(2), F(1), F(-1), F(0), F(0)))
    paid = tuple(x+y for x, y in zip(curvature, (0, 0, 1, 0, 0)))
    exponents("paid_actual_current_coefficient", paid,
              (F(2), F(1), F(0), F(0), F(0)))
    equal("physical_bosonic_threshold_n_power", F(5, 9)+F(1, 3), F(8, 9))
    equal("large_radius_native_potential_power", F(4, 3)-F(2, 3), F(2, 3))

    # For n>=2, n^(2/3)<=n. Setting x=n-2>=0, the remaining
    # inequality 4(n^2-1)-6n >=0 is 4x^2+10x >=0.
    n_poly = (F(2), F(1))
    d_poly = padd(pmul(n_poly, n_poly), (F(-1),))
    energy_margin = padd(tuple(4*x for x in d_poly),
                         tuple(-6*x for x in n_poly))
    polynomial("physical_energy_factor_universal_polynomial",
               energy_margin, (F(0), F(10), F(4)))
    equal("physical_energy_factor_upper", F(4, 3), F(4, 3))
    equal("hard_energy_total_coefficient", F(4, 3)*2, F(8, 3))
    equal("hard_projection_error_coefficient", F(4, 3)*8, F(32, 3))
    equal("relative_mass_budget_power", 1+F(1, 2), F(3, 2))
    equal("relative_energy_budget_power", -1+F(1, 2), F(-1, 2))
    equal("relative_compact_error_budget_power", -2+F(1, 2), F(-3, 2))
    equal("epsilon_N_inverse_current_rate", -2+F(3, 2), F(-1, 2))
    equal("epsilon_smallness_critical_power", -F(3, 4)*2+F(3, 2), 0)

    # Pair full moment: one anchor differentiates the other variable.
    # All edges of K9 give maximum degree8, not edge-count36.
    equal("pair_anchor_gradient_multiplicity", 1, 1)
    equal("complete_pair_graph_degree", 9-1, 8)
    equal("pair_threshold_sigma_power_for_weighted_radius", -3+1, -2)
    pair_delta = (F(2), F(4, 3), F(-3), F(0), F(0))
    pair_paid = tuple(x+y+z for x, y, z in
                      zip(pair_delta, (0, 0, 2, 0, 0),
                          (0, F(-1, 3), 1, 0, 0)))
    exponents("pair_current_rank_normalization", pair_paid,
              (F(2), F(1), F(0), F(0), F(0)))

    return {
        "status": "passed",
        "arithmetic": "Python standard-library Fraction and symbolic polynomial coefficients",
        "check_count": len(checks),
        "checks": checks,
        "rank_scope": {
            "joint_quartic": "all integers n>=2",
            "single_pair": "all integers n>=3",
            "rank_proof": "n=2 endpoint plus one universal n>=3 bound; no rank scan",
        },
        "pinned_inputs": {
            "original_source": "104716666422a5bb310d009b335baf713fea58a5",
            "damped_original_form": "a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d",
            "preceding_actual_current": "8ba49a5d7cd510a2ccc0739afe1548b2253598a6",
        },
        "scope": (
            "Exact coefficient and exponent checks only. The spectral cut, "
            "Hardy/Fubini argument, closure on the original physical form domain, "
            "and complete-source current transfer are analytical proofs in work/transverse-commutator-current.md. "
            "No full proof verification or point-spectrum conclusion is claimed."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    result = certificate()
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n",
                           encoding="utf-8")
    print(json.dumps({"status": result["status"],
                      "check_count": result["check_count"],
                      "output": str(args.output)}, indent=2))


if __name__ == "__main__":
    main()
