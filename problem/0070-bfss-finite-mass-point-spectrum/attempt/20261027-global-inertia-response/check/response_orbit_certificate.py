"""Exact rational constant certificate for the compact-response/orbit batch.

Pure Python standard library. Run, for example:
    uv run --offline --no-project response_orbit_certificate.py

All decisions use Fraction comparisons. This checks constants and powers, not
the analytical proofs or any BFSS eigenvalue. The classical bound pi < 22/7
is an explicitly recorded input.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json


def exp_lower(x: F, degree: int) -> F:
    """Positive Taylor partial sum, a lower bound for exp(x), x >= 0."""
    assert x >= 0
    return sum((x**j / factorial(j) for j in range(degree + 1)), F(0))


def exp_upper(x: F, degree: int) -> F:
    """Taylor sum plus a geometric majorant for the positive tail."""
    assert 0 <= x < degree + 2
    first_omitted = x ** (degree + 1) / factorial(degree + 1)
    tail = first_omitted / (1 - x / (degree + 2))
    return exp_lower(x, degree) + tail


def fraction_string(x: F) -> str:
    return f"{x.numerator}/{x.denominator}"


def certificate() -> dict:
    check = {}

    def positive(name: str, margin: F) -> None:
        assert isinstance(margin, F)
        assert margin > 0, name
        check[name] = {"passed": True, "comparison": "strictly positive Fraction"}

    def equal(name: str, lhs: F, rhs: F) -> None:
        assert lhs == rhs, name
        check[name] = {
            "passed": True,
            "comparison": "exact Fraction equality",
            "value": fraction_string(lhs),
        }

    # Observer cost:
    # log(8/3) < 983/1000 follows from this finite exponential lower bound.
    positive(
        "log_8_over_3_less_than_983_over_1000",
        exp_lower(F(983, 1000), 5) - F(8, 3),
    )
    positive("sqrt2_less_than_17_over_12", F(17, 12) ** 2 - 2)
    observer_upper = 9 * F(983, 1000) + F(193, 48)
    positive("observer_cost_less_than_103_over_8", F(103, 8) - observer_upper)
    equal(
        "observer_cost_rational_slack",
        F(103, 8) - observer_upper,
        F(43, 6000),
    )

    # Gauge Ward calibration on r >= 3/2, native cap M = 2, s = 3/4.
    # N >= 3 implies d/N^2 >= 8/9, so 1+64d/N^2 >= 521/9.
    positive("exp4_less_than_521_over_9", F(521, 9) - exp_upper(F(4), 40))
    equal("ward_base_at_N3", 1 + 64 * F(8, 9), F(521, 9))
    ward_gain = F(3, 2) ** 2 / 4
    equal("annular_ward_gain_at_least_9_over_16", ward_gain, F(9, 16))
    equal(
        "gauge_observer_cost_197_over_16",
        F(103, 8) - ward_gain,
        F(197, 16),
    )

    # Compact-response condition. alpha_n = 2/[(n^2-1)n^(1/3)].
    # n >= 4 gives n^2-1 >= 15 and n^(1/3) >= 3/2, since (3/2)^3 < 4.
    # Using only n^(1/3) >= 1 would not suffice at n=4.
    pi_upper = F(22, 7)
    beta_upper = F(81, 32) + pi_upper**2 / 8
    positive("cube_root_n_at_least_3_over_2_for_n_ge4", F(4) - F(3, 2) ** 3)
    response_upper = 4 * beta_upper / (15 * F(3, 2))
    positive("two_alpha_n_beta_less_than_one_for_n_ge4", 1 - response_upper)

    # Source batch-100 wider family: epsilon = 1/100, A = 1+360*pi.
    # kappa_infinity = 9 log(100) - 4 log(A).
    # The following conservative bounds give kappa_infinity > 66/5.
    positive("log100_greater_than_23_over_5", F(100) - exp_upper(F(23, 5), 50))
    positive(
        "log_1_plus_360pi_less_than_141_over_20",
        exp_lower(F(141, 20), 60) - (1 + 360 * pi_upper),
    )
    positive("log480001_less_than14", exp_lower(F(14), 70) - 480001)
    equal(
        "source_kappa_infinity_lower_bound",
        9 * F(23, 5) - 4 * F(141, 20),
        F(66, 5),
    )

    # Monotonicity needed for all n >= 400, not just a sampled rank:
    # f(x)=log(1+1200x)/(x^2-1).
    # Its derivative numerator is
    #   1200(x^2-1)/(1+1200x) - 2x log(1+1200x)
    # < x[1-2 log(1+1200x)] < 0.
    # The last inequality follows from 1+1200x >= 480001 > 2 > exp(1/2).
    positive("exp_half_less_than2", F(2) - exp_upper(F(1, 2), 20))
    positive("monotonicity_argument_above2_at400", F(480001) - 2)

    # Also log(1+1/(2n)) < 1/(2n), and 1/(n^2-1) decreases.
    # Therefore the finite-rank correction is at most the following value
    # for every n >= 400.
    finite_correction_upper = (
        (4 * F(141, 20) + 81 * 14) / 159999 + F(9, 800)
    )
    kappa_all_rank_lower = F(66, 5) - finite_correction_upper
    positive("source_wide_kappa_n_greater_than13_for_all_n_ge400",
             kappa_all_rank_lower - 13)

    # Current exponents. m >= 4 sqrt(log N) gives
    # exp[-m^2/8] <= N^-2. The harmless exp(1/8) is constant.
    equal(
        "current_low_rank_power_minus_one_half",
        F(3, 2) - F(4) ** 2 / 8,
        -F(1, 2),
    )
    equal(
        "current_logarithm_power_one_third",
        F(1, 2) * F(2, 3),
        F(1, 3),
    )
    equal(
        "current_original_source_power_minus_ten_thirds",
        F(19, 6) + 2 * (-F(13, 4)),
        -F(10, 3),
    )
    equal(
        "full_nine_response_observation_rate",
        F(31, 2)-F(103, 8),
        F(21, 8),
    )
    equal(
        "full_nine_current_low_rank_power_minus_nine_eighths",
        F(3, 2)-F(21, 8),
        -F(9, 8),
    )

    return {
        "status": "passed",
        "arithmetic": "Python standard-library fractions.Fraction only",
        "classical_input": "pi < 22/7",
        "check_count": len(check),
        "check": check,
        "exact_constant": {
            "observer_cost_upper": fraction_string(observer_upper),
            "observer_cost_slack_below_103_over_8": "43/6000",
            "annular_ward_gain": "9/16",
            "gauge_observer_cost": "197/16",
            "compact_response_beta_upper": fraction_string(beta_upper),
            "two_alpha_beta_upper_for_n_ge4": fraction_string(response_upper),
            "source_wide_kappa_lower_for_all_n_ge400":
                fraction_string(kappa_all_rank_lower),
            "source_wide_kappa_slack_above13":
                fraction_string(kappa_all_rank_lower - 13),
        },
        "rank_range": {
            "gauge_orbit_calibration": "N >= 3",
            "compact_response_condition": "n >= 4",
            "source_wider_family_volume_rate": "n >= 400",
        },
        "scope": (
            "Constant and rank-power certificate only; it does not certify "
            "the full analytical proofs or assert any numerical BFSS eigenvalue."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_suffix(".json"),
        help="Write the complete JSON certificate here.",
    )
    args = parser.parse_args()
    result = certificate()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
