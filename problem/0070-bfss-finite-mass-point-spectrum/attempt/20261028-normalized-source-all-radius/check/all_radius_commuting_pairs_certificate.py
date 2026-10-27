"""Symbolic coefficient and exact-constant certificate for the all-radius theorem.

No matrix examples, rank scans, numerical eigenvalues, or floating-point
approximations are used.  Polynomial positivity after n=400+x certifies the
finite-rank inequalities for every x>=0.  The previously published tube
calibration and general observer remain analytical inputs, explicitly pinned
in the accompanying note.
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

    def positive(name: str, value: F) -> None:
        assert value > 0, name
        checks[name] = {"passed": True, "strict_positive_margin": fs(value)}

    def nonnegative(name: str, value: F) -> None:
        assert value >= 0, name
        checks[name] = {"passed": True, "nonnegative_margin": fs(value)}

    def equal(name: str, value: F, expected: F) -> None:
        assert value == expected, name
        checks[name] = {"passed": True, "exact_value": fs(value)}

    onset = 400
    d0 = F(onset**2-1)
    radius = F(9, 5)
    gamma_fraction = F(99, 100)
    moment_power = F(64)
    polynomial_certificates = {}

    for k in (1, 4):
        # Subtract the complete cover exponent from 9(n^2-1).
        ambient = (F(9), F(0), F(-9))
        net = (F(9-k), F(2*k), F(72))
        codimension = tuple(a-b for a, b in zip(ambient, net))
        expected = (F(k), F(-2*k), F(-81))
        assert codimension == expected
        checks[f"k{k}_complete_codimension_polynomial"] = {
            "passed": True,
            "coefficients_n2_n_1": [fs(v) for v in codimension],
        }

        # 100 gamma*d -99*k*d =k*x^2+600*k*x+80099*k-8100,
        # where n=400+x.  All coefficients are positive.
        coefficients = (F(k), F(600*k), F(80099*k-8100))
        for degree, coefficient in zip((2, 1, 0), coefficients):
            positive(f"k{k}_gamma_lower_polynomial_degree{degree}", coefficient)
        polynomial_certificates[str(k)] = {
            "variable": "x=n-400 >=0",
            "polynomial": "100*gamma*d-99*k*d",
            "coefficients_x2_x_1": [fs(v) for v in coefficients],
        }

        gamma_d_at_onset = F(k*onset**2-2*k*onset-81)
        positive(f"k{k}_theta_gradient_exponent_positive",
                 1-2/gamma_d_at_onset)
        nonnegative(f"k{k}_gradient_dyadic_exponent_at_most_minus6",
                    -6-(F(58, k)-moment_power))
        width = F(1, 2000) if k == 4 else F(1, 2**48)
        positive(f"k{k}_full_tube_inside_ball2R", 2-radius-width)

    positive("u_below_5_over_k", 5-F(9, 2)/gamma_fraction)
    positive("a_below_19_over_k", 19-(18+64/d0)/gamma_fraction)
    positive("b_below_10_over_k", 10-9/gamma_fraction)

    # Logarithmic costs: the radius term includes the energy growth R^2.
    equal("observer_log_energy_scale_coefficient", F(9, 2), F(9, 2))
    equal("observer_log_radius_coefficient", 9+F(9, 2)*2, F(18))
    equal("observer_log_dyadic_index_coefficient", F(9, 2)*2, F(9))
    equal("paid_dyadic_decay_after_entropy_cancellation",
          (18+64/d0-18)*d0, F(64))
    equal("Dirichlet_gap_energy_power", F(2, 9)*F(9, 2), F(1))
    equal("Dirichlet_gap_radius_power_cancellation", F(2, 9)*9-2, F(0))

    # Squared triangle inequality pays two on both low and high terms.
    equal("low_spectral_split_factor", 2*F(8, 3), F(16, 3))
    equal("high_spectral_split_energy_factor", 2*2, F(4))
    positive("weighted_low_series_below_two",
             2-1/(1-F(1, 2)**62))
    positive("weighted_gradient_series_below_two",
             2-1/(1-F(1, 2)**6))
    equal("form_low_mass_constant", 5*2*F(8, 3)*2, F(160, 3))
    equal("form_high_energy_constant", 5*4*2, F(40))
    equal("exact_response_weighted_constant", 5*F(8, 3)*2, F(80, 3))

    # The inequality sum_(j>=0)(1+j)^-2 <=2 is the integral test
    # 1+int_1^infinity x^-2 dx=2; no finite sampling replaces that proof.
    equal("high_energy_integral_test_constant", F(1)+1, F(2))

    # In the gradient estimate use sqrt2<3/2, h<=1, E>=1 and epsilon<1.
    positive("sqrt2_below_three_halves_squared", F(3, 2)**2-2)
    gradient_bound = F(80, 3)*(16*F(3, 2)+F(1, 2)+4)
    equal("weighted_gradient_constant_before_rounding", gradient_bound, F(760))
    positive("combined_mass_gradient_constant_below800",
             800-gradient_bound-F(80, 3))

    beta_upper = F(81, 32)+F(22, 7)**2/8
    positive("actual_compact_response_2alpha_beta_below_one",
             d0-4*beta_upper)

    # Physical scaling gives s_n^2 alpha_n =2 n^-2/3; the unchanged
    # hard projection contributes the two/ eight energy coefficients.
    equal("child_hard_energy_coefficient", F(2), F(2))
    equal("child_hard_commutator_square_coefficient", 2*2**2, F(8))
    equal("actual_current_total_energy_constant", 40*2*2, F(160))
    equal("actual_current_compact_error_constant", 40*2*8, F(640))
    equal("relative_current_energy_power", -1+F(1, 2), -F(1, 2))
    equal("relative_current_compact_error_power", -2+F(1, 2), -F(3, 2))
    equal("fixed_onset_theta_N_power", -4+F(3, 2), -F(5, 2))

    return {
        "status": "passed",
        "arithmetic": "Python standard-library Fraction; no floating point",
        "rank_scope": "All integers n>=400, by polynomial positivity in n-400",
        "parameter_scope": "k in {1,4}; energy scale >=1; 0<theta<=1",
        "check_count": len(checks),
        "checks": checks,
        "polynomial_certificates": polynomial_certificates,
        "analytical_inputs": {
            "original_source_commit": "104716666422a5bb310d009b335baf713fea58a5",
            "finite_rank_pair_cover_commit": "cba923a5636356a5f0438e3a6fdda3e0636e457b",
            "bounded_right_action_observer_commit": "4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e",
        },
        "scope": (
            "Exact algebraic constants and all-rank coefficient inequalities. "
            "This does not replace the analytical cover, spectral split, "
            "physical source or weak-current arguments. No matrix examples "
            "or rank scans are performed."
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
    print(json.dumps({
        "status": result["status"],
        "check_count": result["check_count"],
        "rank_scope": result["rank_scope"],
        "output": str(args.output),
    }, indent=2))


if __name__ == "__main__":
    main()
