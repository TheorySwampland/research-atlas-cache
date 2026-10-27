"""Exact constants for the intrinsic matrix-radius restriction.

Run:
    uv run --offline --no-project matrix_radius_certificate.py

Every decision uses Python's standard-library Fraction arithmetic. This checks
the stated scalar inequalities and current powers, not the Fourier/inversion
proof, physical source identities, or any numerical BFSS eigenvalue.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json


def exp_lower(x: F, degree: int) -> F:
    assert x >= 0
    return sum((x ** j / factorial(j) for j in range(degree + 1)), F(0))


def exp_upper(x: F, degree: int) -> F:
    assert 0 <= x < degree + 2
    return exp_lower(x, degree) + (
        x ** (degree + 1) / factorial(degree + 1)
    ) / (1 - x / (degree + 2))


def fraction_string(x: F) -> str:
    return f"{x.numerator}/{x.denominator}"


def certificate() -> dict:
    checks = {}

    def positive(name: str, margin: F) -> None:
        assert isinstance(margin, F) and margin > 0, name
        checks[name] = {
            "passed": True,
            "comparison": "strictly positive exact Fraction",
        }

    def equal(name: str, lhs: F, rhs: F) -> None:
        assert lhs == rhs, name
        checks[name] = {
            "passed": True,
            "comparison": "exact Fraction equality",
            "value": fraction_string(lhs),
        }

    # Nine traceless Gaussian fields. alpha_n = 9n/8 - 9/2 >= n at n >= 36.
    equal("fourier_integrability_threshold_at_36",
          F(9, 8) * 36 - F(9, 2) - 36, F(0))
    positive("fourier_integrability_excess_is_increasing", F(9, 8) - 1)

    # The final density/ball coefficient is e^(3/2)/sqrt(2) < 4.
    positive("e_less_than_3", F(3) - exp_upper(F(1), 20))
    positive("e_greater_than_2", exp_lower(F(1), 2) - 2)
    positive("small_ball_coefficient_less_than_4_squared", F(16) - F(27, 2))
    positive("pi_upper_less_than_4", F(4) - F(22, 7))

    # The matched-Gaussian volume factor is < 5 sqrt(D/2) < 4 sqrt(D).
    positive("one_over_sqrt2_less_than_three_quarters_squared",
             F(3, 4) ** 2 - F(1, 2))
    positive("five_over_sqrt2_less_than_four_squared", F(16) - F(25, 2))

    # For n >= 36: 36(1-n^-2)(1+1/(2n)) < 36(1+1/72) < 37.
    positive("target_net_coefficient_less_than_37",
             F(37) - 36 * (1 + F(1, 72)))

    # delta = 2^-26. a = 26 log(2)-log(37) > 358/25.
    positive("log2_greater_than_69_over_100",
             F(2) - exp_upper(F(69, 100), 24))
    positive("log2_less_than_7_over_10",
             exp_lower(F(7, 10), 8) - 2)
    positive("log37_less_than_181_over_50",
             exp_lower(F(181, 50), 25) - 37)
    positive("log24_less_than4", exp_lower(F(4), 8) - 24)
    equal("asymptotic_entropy_lower",
          26 * F(69, 100) - F(181, 50), F(358, 25))

    # At n=400, 2 log n < 12 < n/10. Its comparison derivative is
    # 1/10-2/n > 0 for n>=400, so this logarithm bound holds at all ranks.
    positive("log400_less_than6", exp_lower(F(6), 25) - 400)
    positive("two_log_n_upper_at400", F(400, 10) - 12)
    positive("two_log_n_comparison_derivative_at400", F(1, 10) - F(2, 400))

    # log(24 n^2 / delta) < n/10+111/5.
    equal("prefactor_constant_upper", F(4) + 26 * F(7, 10), F(111, 5))

    # To prove the volume entropy >=14(n^2-1), it suffices that
    #   f(n) = (8/25)n^2 - n/10 -41/5 > 0.
    # f increases on n>=400 because f'(n) =16n/25-1/10 >0.
    finite_slack = F(8, 25) * 400 ** 2 - F(400, 10) - F(41, 5)
    positive("all_rank_entropy_calibration_slack_at400", finite_slack)
    positive("all_rank_entropy_calibration_derivative_at400",
             F(16, 25) * 400 - F(1, 10))

    # Recheck the inherited actual observer cost without decimal arithmetic.
    positive("log_8_over_3_less_than_983_over_1000",
             exp_lower(F(983, 1000), 5) - F(8, 3))
    positive("sqrt2_less_than_17_over_12_squared", F(17, 12) ** 2 - 2)
    observer_upper = 9 * F(983, 1000) + F(193, 48)
    positive("observer_cost_less_than_103_over_8",
             F(103, 8) - observer_upper)
    equal("intrinsic_relation_observer_gain", F(14) - F(103, 8), F(9, 8))

    # Existing exact compact-response condition:
    # n>=4 gives d_n>=15, n^(1/3)>=3/2, and pi<22/7.
    beta_upper = F(81, 32) + F(22, 7) ** 2 / 8
    positive("cube_root_lower_at4", F(4) - F(3, 2) ** 3)
    response_upper = 4 * beta_upper / (15 * F(3, 2))
    positive("two_alpha_beta_less_than_one_for_n_ge4", 1 - response_upper)

    # Original forced-current weights with m >= 2 sqrt(log N):
    # N^(3/2) m^(2/3) exp[-(9/8)(m^2-1)].
    equal("current_low_power_minus3",
          F(3, 2) - F(9, 8) * 2 ** 2, F(-3))
    equal("current_logarithm_power_one_third",
          F(1, 2) * F(2, 3), F(1, 3))
    equal("original_source_residual_power_minus_ten_thirds",
          F(19, 6) + 2 * (-F(13, 4)), -F(10, 3))

    return {
        "status": "passed",
        "arithmetic": "Python standard-library fractions.Fraction only",
        "classical_input": "pi < 22/7",
        "check_count": len(checks),
        "checks": checks,
        "exact_constants": {
            "delta": "1/67108864",
            "small_ball_coefficient": "4",
            "volume_prefactor": "24*N^2/delta",
            "volume_base": "37*delta",
            "asymptotic_entropy_lower": "358/25",
            "certified_all_rank_entropy": "14",
            "all_rank_entropy_calibration_slack_at400":
                fraction_string(finite_slack),
            "observer_gain": "9/8",
            "observer_cost_upper": fraction_string(observer_upper),
            "compact_response_condition_upper":
                fraction_string(response_upper),
        },
        "rank_ranges": {
            "gaussian_small_ball_and_geometric_volume": "N >= 36",
            "displayed_actual_observation_and_current_calibration": "N >= 400",
        },
        "scope": (
            "Checks scalar constants and powers only. Does not certify the "
            "analytical Fourier proof or prove any BFSS point-spectrum claim."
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

