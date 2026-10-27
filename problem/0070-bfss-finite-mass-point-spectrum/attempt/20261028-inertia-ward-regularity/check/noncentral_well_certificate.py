"""Exact constants for the full-nine noncentral near-balanced well.

Pure Python standard library. Run:
    uv run --offline --no-project noncentral_well_certificate.py

Checks rational limits and strict margins. It does not establish the imported
Haar expander theorem, certify a spatial low-energy state, or compute any BFSS
Hamiltonian eigenvalue.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from pathlib import Path
import json


def fs(x: F) -> str:
    return f"{x.numerator}/{x.denominator}"


def certificate() -> dict:
    checks = {}

    def equal(name: str, lhs: F, rhs: F) -> None:
        assert lhs == rhs, name
        checks[name] = {
            "passed": True, "comparison": "exact Fraction equality",
            "value": fs(lhs),
        }

    def positive(name: str, margin: F) -> None:
        assert margin > 0, name
        checks[name] = {
            "passed": True, "comparison": "strictly positive Fraction",
            "margin": fs(margin),
        }

    r = F(9, 5)
    t = F(1, 10)
    a2 = 1 - t / r**2
    old_u = F(3, 8) * r**4
    new_u = F(3, 8) * (r**2 - t)**2 + t * (r**2 - t)
    g0 = F(81, 40)
    gap = a2 * g0
    gram8 = (r**2 - t) / 8
    gram9 = t
    cap2 = r**2 + t
    jordan = r**4 + t**2 - (8 * gram8**2 + gram9**2) - new_u

    equal("eight_direction_scale_squared", a2, F(157, 162))
    equal("original_source_potential_limit", old_u, F(19683, 5000))
    equal("new_potential_limit", new_u, F(80227, 20000))
    equal("new_full_inertia_lower_bound", gap, F(157, 80))
    equal("eight_gram_eigenvalues", gram8, F(157, 400))
    equal("ninth_gram_eigenvalue", gram9, F(1, 10))
    equal("aggregate_cap_squared_limit", cap2, F(167, 50))
    positive("aggregate_cap_below_two", 4 - cap2)
    equal("jordan_defect_limit", jordan, F(26269, 5000))
    positive("jordan_defect_above_five", jordan - 5)

    # Ground magnitude of a Phi_old has lower limit 8 a r/sqrt(3).
    # Positive squared separation from 2U_* suffices for target occupancy.
    ground_squared_margin = F(64, 3) * a2 * r**2 - (2 * new_u)**2
    equal("target_occupation_squared_margin",
          ground_squared_margin, F(786885413, 300000000))
    positive("target_occupation_reachable", ground_squared_margin)

    # Exact full-field balance residual:
    # variance <=8t/d and occupation step <=8ar/d.
    equal("ninth_field_variance_coefficient", 8 * t, F(4, 5))
    equal("occupation_step_squared_coefficient",
          64 * a2 * r**2, F(5024, 25))

    # Joint optimized comparison at centers.
    dstar = 168 - (2 * new_u)**2 / r**2
    equal("joint_denominator_lower_limit",
          dstar, F(47995628471, 324000000))
    positive("joint_denominator_positive", dstar)
    center_bound = -2 * new_u + F(81, 4) / r**2 + (
        new_u**2 / (r**4 * dstar)
    )
    equal("center_joint_comparison_upper",
          center_bound, -F(9787717965396611, 5553779865930000))
    positive("center_upper_below_minus_seven_quarters",
             -F(7, 4) - center_bound)

    # Spatial determinant threshold: 1/(32sqrt(2)) < 1/32.
    fdet = r / (8 / gram8 + 1 / gram9)
    equal("center_harmonic_gram_product", fdet, F(157, 2650))
    positive("center_harmonic_product_above_one_over_32", fdet - F(1, 32))
    positive("all_profile_distance_above_49_over_50_squared",
             gap / 2 - F(49, 50)**2)

    # Uniform native operator-cap neighborhood.
    eps = F(1, 1000)
    b = 4 * eps + eps**2
    gram_error = 2 * r * eps + eps**2
    positive("sqrt_gap_below_three_halves_squared", F(3, 2)**2 - gap)
    positive("perturbed_inertia_above_39_over_20",
             gap - 6 * eps - F(39, 20))
    positive("cap_limit_below_183_over_100_squared", F(183, 100)**2 - cap2)
    positive("perturbed_cap_below_two", 2 - F(183, 100) - eps)
    positive("perturbed_radius_above_179_over_100", r - eps - F(179, 100))
    positive("radius_defect_above_9_over_100", t - b - F(9, 100))
    positive("eight_gram_eigenvalues_above_19_over_50",
             gram8 - gram_error - F(19, 50))
    positive("ninth_gram_eigenvalue_above_9_over_100",
             gram9 - gram_error - F(9, 100))
    positive("sqrt_jordan_limit_above_nine_quarters_squared",
             jordan - F(9, 4)**2)
    positive("perturbed_jordan_defect_above_five",
             (F(9, 4) - b)**2 - 5)

    neighborhood_fdet = F(179, 100) / (F(100, 9) + F(400, 19))
    equal("neighborhood_harmonic_product_lower",
          neighborhood_fdet, F(30609, 550000))
    positive("neighborhood_harmonic_product_above_one_over_32",
             neighborhood_fdet - F(1, 32))

    # Conservative endpoint constants used for every perturbation:
    # U_*>4, sqrt(U_*)<21/10, 2U_*<81/10, sqrt(2)<3/2.
    positive("potential_limit_above_four", new_u - 4)
    positive("square_root_potential_below_21_over_10_squared",
             F(21, 10)**2 - new_u)
    positive("absolute_field_mean_below_81_over_10",
             F(81, 10) - 2 * new_u)
    positive("sqrt2_below_three_halves_squared", F(3, 2)**2 - 2)

    neighborhood_bound = (
        -8 + F(42, 5) * b + 2 * b**2 + 12 * eps
        + F(81, 4) / (r - eps)**2
        + (F(81, 10) + 6 * eps)**2 / (544 * (r - eps)**4)
    )
    equal("neighborhood_joint_comparison_upper", neighborhood_bound,
          -F(3063187471168461443291967, 1816968922016500000000000))
    positive("neighborhood_upper_below_minus_five_thirds",
             -F(5, 3) - neighborhood_bound)
    equal("orbit_kinetic_upper_limit", 8 / gap, F(640, 157))

    # On a fixed nonzero-radius core, h^(1/2) is smaller than h^(5/12).
    positive("balance_residual_improves_existing_multiplier_power",
             F(1, 2) - F(5, 12))

    return {
        "status": "passed",
        "arithmetic": "Python standard-library fractions.Fraction only",
        "check_count": len(checks),
        "checks": checks,
        "limits": {
            "radius": "9/5",
            "cap_squared": "167/50",
            "full_inertia_lower": "157/80",
            "spatial_gram": "diag((157/400)*I_8, 1/10)",
            "matrix_radius_defect": "1/10",
            "jordan_defect": "26269/5000",
            "bosonic_potential": "80227/20000",
            "balance_residual_squared":
                "(4/5)*h + (5024/25)*h^2",
            "center_joint_comparison_upper": fs(center_bound),
            "neighborhood_joint_comparison_upper": fs(neighborhood_bound),
        },
        "rank_scope": (
            "All sufficiently large ranks divisible by four, selected from "
            "the accepted Haar/expander events. No explicit numerical rank "
            "onset is claimed."
        ),
        "scope": (
            "Rational constants and margins only. This is a full-Fock fiber "
            "obstruction, not a physical low-energy spatial source or a "
            "claim that every previously excluded parametrized tube is escaped."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    result = certificate()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()

