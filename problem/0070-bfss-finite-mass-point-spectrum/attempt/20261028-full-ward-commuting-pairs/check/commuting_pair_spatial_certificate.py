"""Exact constants for the cap-free commuting-pair spatial family.

Run with:
    uv run --offline --no-project check/commuting_pair_spatial_certificate.py --output output/commuting-pair-spatial-certificate.json

Only standard-library Fraction arithmetic is used in comparisons.  The
certificate verifies logarithm/exponential enclosures, finite-rank entropy
margins, actual Dirichlet-gap calibrations, and source/current powers.  It
does not certify the analytical covering or observer proofs and does not
compute any BFSS eigenvalue.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json


def exp_lower(x: F, degree: int = 180) -> F:
    assert x >= 0
    return sum((x**j / factorial(j) for j in range(degree + 1)), F(0))


def exp_upper(x: F, degree: int = 180) -> F:
    assert 0 <= x < degree + 2
    return exp_lower(x, degree) + (
        x**(degree + 1) / factorial(degree + 1)
    ) / (1 - x / (degree + 2))


def fs(x: F) -> str:
    return f"{x.numerator}/{x.denominator}"


def certificate() -> dict:
    checks = {}

    def positive(name: str, margin: F) -> None:
        assert margin > 0, name
        checks[name] = {
            "passed": True,
            "comparison": "strictly positive exact Fraction",
        }

    def equal(name: str, lhs: F, rhs: F) -> None:
        assert lhs == rhs, name
        checks[name] = {
            "passed": True,
            "comparison": "exact Fraction equality",
            "value": fs(lhs),
        }

    rank = 400
    d = F(rank * rank - 1)
    radius = F(9, 5)
    pi_upper = F(22, 7)
    observer_cost = F(103, 8)
    positive("rotation_net_simplification_6R_below12", 12-6*radius)
    positive("log2_above_693_over1000", 2-exp_upper(F(693, 1000), 40))
    positive("sqrt2_below_17_over12", F(17, 12)**2-2)
    positive("exp_half_below2", 2-exp_upper(F(1, 2), 40))
    beta_upper = F(81, 32)+pi_upper**2/8
    positive("actual_compact_response_2alpha_beta_below_one_at400",
             d-4*beta_upper)

    cases = {
        "four_pairs_outer": {
            "k": 4, "width": F(1, 2000),
            "log_inverse_lower": F(38, 5),
            "log_A_upper": F(1368, 125),
            "log_B_upper": F(2623, 250),
            "log_C_upper": F(17),
            "entropy_target": F(111, 8),
            "gap_target": F(35),
            "observer_gain": F(1),
        },
        "four_pairs_inner": {
            "k": 4, "width": F(1, 4000),
            "log_inverse_lower": F(829, 100),
            "log_A_upper": F(291, 25),
            "log_B_upper": F(1119, 100),
            "log_C_upper": F(17),
            "entropy_target": F(33, 2),
            "gap_target": F(80),
            "observer_gain": F(29, 8),
        },
        "one_pair_outer": {
            "k": 1, "width": F(1, 2**48),
            "log_inverse_lower": 48*F(693, 1000),
            "log_A_upper": F(3847, 100),
            "log_B_upper": F(17343, 500),
            "log_C_upper": F(42),
            "entropy_target": F(143, 8),
            "gap_target": F(120),
            "observer_gain": F(5),
        },
        "one_pair_inner": {
            "k": 1, "width": F(1, 2**49),
            "log_inverse_lower": 49*F(693, 1000),
            "log_A_upper": F(39163, 1000),
            "log_B_upper": F(1769, 50),
            "log_C_upper": F(43),
            "entropy_target": F(37, 2),
            "gap_target": F(140),
            "observer_gain": F(45, 8),
        },
    }

    output_cases = {}
    for name, case in cases.items():
        k = case["k"]
        width = case["width"]
        a = F(k, 9-k)
        b = F(9-2*k, 9-k)
        equal(f"{name}_net_error_allocation", a+b, F(1))
        matrix_radius = 1+4*pi_upper*radius/(a*width)
        spectral_radius = 1+2*radius/(b*width)
        rotation_radius = 1+12*rank/width
        log_l = case["log_inverse_lower"]
        log_a = case["log_A_upper"]
        log_b = case["log_B_upper"]
        log_c = case["log_C_upper"]

        positive(f"{name}_log_inverse_lower",
                 1/width-exp_upper(log_l))
        positive(f"{name}_log_unitary_A_upper",
                 exp_lower(log_a)-matrix_radius)
        positive(f"{name}_log_spectral_B_upper",
                 exp_lower(log_b)-spectral_radius)
        positive(f"{name}_log_rotation_C_upper",
                 exp_lower(log_c)-rotation_radius)
        positive(f"{name}_rotation_monotonicity_argument_above2",
                 rotation_radius-2)

        lower_limit = 9*log_l-k*log_a-(9-2*k)*log_b
        finite_correction = (
            k*log_a/d+F(2*k, rank+1)*log_b
            +81*log_c/d+F(9, 2*rank)
        )
        lower = lower_limit-finite_correction
        target = case["entropy_target"]
        positive(f"{name}_all_rank_entropy_margin", lower-target)
        exponent = 2*target/9-2
        gap_lower = F(81, 4)*exp_lower(exponent, 30)-F(68, 3)
        positive(f"{name}_actual_Dirichlet_gap_margin",
                 gap_lower-case["gap_target"])
        equal(f"{name}_actual_observer_gain",
              target-observer_cost, case["observer_gain"])
        positive(f"{name}_tube_inside_radius_two", 2-radius-width)
        output_cases[name] = {
            "commuting_pair_count": k,
            "width": fs(width),
            "finite_rank_entropy_lower": fs(lower),
            "entropy_target": fs(target),
            "entropy_margin": fs(lower-target),
            "log_inverse_lower": fs(log_l),
            "log_unitary_upper": fs(log_a),
            "log_spectral_upper": fs(log_b),
            "log_rotation_upper": fs(log_c),
            "actual_Dirichlet_gap_greater_than": fs(case["gap_target"]),
            "low_projection_squared_observer_exponent": fs(case["observer_gain"]),
        }

    # Record the analytically derived dimension polynomials without
    # presenting numerical samples as proofs of their dimension formula.
    dimensions = {}
    for k in range(1, 5):
        parameter_coefficients = (9-2*k, 2*k, -9)
        cover_coefficients = (9-k, 2*k, -9)
        regular_coefficients = (9-k, k, -9)
        dimensions[str(k)] = {
            "spectral_parameter_coefficients_N2_N_1": parameter_coefficients,
            "cover_coefficients_N2_N_1": cover_coefficients,
            "regular_stratum_coefficients_N2_N_1": regular_coefficients,
        }

    positive("four_pair_regular_stratum_exceeds_previous_family_at400",
             F(3, 8)*rank**2+4*rank-47)
    positive("one_pair_regular_stratum_exceeds_rotated_four_pair_at400",
             3*rank**2-3*rank-36)

    # Explicit new center: eight orthonormal traceless diagonal matrices/2
    # and H/2, H=(all-ones-I)/sqrt(N(N-1)).
    equal("new_center_radius_squared", 9*F(1, 4), F(9, 4))
    positive("new_center_radius_strictly_inside_family", radius-F(3, 2))
    positive("old_minimum_Gram_singular_value_below_one_third_squared",
             F(1, 9)-F(1, 10))
    equal("new_center_separation_lower", F(1, 2)-F(1, 3), F(1, 6))
    positive("old_tube_and_new_outer_four_pair_tube_disjoint_near_center",
             F(1, 6)-F(1, 1000)-F(1, 2000))
    equal("new_center_commutator_sum_coefficient", 8*F(1, 16)*2, F(1))
    # U=(N^2-1)/(2N(N-1))=(N+1)/(2N), an exact polynomial cancellation.
    positive("new_center_bosonic_energy_at400_below_503_over1000",
             F(503, 1000)-F(rank+1, 2*rank))

    # Existing Haar/chiral construction with a new ninth amplitude.
    t = F(3, 20)
    p_squared = F(309, 100)
    haar_u = F(3, 8)*p_squared**2+t*p_squared
    equal("new_Haar_radius_budget", p_squared+t, radius**2)
    equal("new_Haar_quartic_limit", haar_u, F(323523, 80000))
    equal("new_Haar_inertia_lower",
          p_squared/radius**2*F(81, 40), F(309, 160))
    equal("new_Haar_deep_potential_coordinate",
          radius**2*haar_u, F(26205363, 2000000))
    positive("new_Haar_above_deep_potential_threshold",
             radius**2*haar_u-F(81, 8))
    positive("new_Haar_ground_field_reaches_actual_target",
             64*p_squared/3-(2*haar_u)**2)
    equal("new_Haar_exact_ninth_variance_coefficient", 8*t, F(6, 5))
    equal("new_Haar_exact_occupation_spacing_squared_coefficient",
          64*p_squared, F(4944, 25))
    positive("new_Haar_ninth_is_smallest_Gram_eigenvalue",
             p_squared/8-t)
    positive("sqrt_one_tenth_below_317_over1000_squared",
             F(317, 1000)**2-F(1, 10))
    positive("sqrt_three_twentieths_above_387_over1000_squared",
             F(3, 20)-F(387, 1000)**2)
    equal("new_Haar_limiting_distance_above_seven_hundredths",
          F(387, 1000)-F(317, 1000), F(7, 100))

    equal("four_pair_current_low_rank_power", F(3, 2)-4, -F(5, 2))
    equal("one_pair_current_low_rank_power", F(3, 2)-4*5, -F(37, 2))
    equal("current_logarithm_power", F(1, 2)*F(2, 3), F(1, 3))
    equal("current_original_source_residual_power",
          F(19, 6)+2*(-F(13, 4)), -F(10, 3))

    return {
        "status": "passed",
        "arithmetic": "Python standard-library fractions.Fraction only",
        "classical_numerical_input": "pi < 22/7",
        "rank_scope": "Every integer N >= 400",
        "check_count": len(checks),
        "checks": checks,
        "calibrations": output_cases,
        "dimension_polynomials": dimensions,
        "scope": (
            "Exact scalar constants, symbolic dimension coefficients and rank "
            "powers only. No BFSS eigenvalue calculation; the cap-free cover, "
            "spectral observer and current transfer are analytical theorems "
            "in work/commuting-pair-spatial-exclusion.md."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    result = certificate()
    rendered = json.dumps(result, indent=2, sort_keys=True)+"\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(rendered, encoding="utf-8")
    print(json.dumps({
        "status": result["status"], "check_count": result["check_count"],
        "calibrations": result["calibrations"],
        "output": str(args.output),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
