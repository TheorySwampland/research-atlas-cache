"""Exact rational certificates for the full-nine polynomial-family gap.

The proof uses rational inequalities exclusively. Decimal output is explanatory.
Run with: uv run --no-project gap_certificate.py
"""

from fractions import Fraction as F
from math import factorial
import json


def exp_lower(x: F, degree: int) -> F:
    return sum((x**j / factorial(j) for j in range(degree + 1)), F(0))


def exp_upper(x: F, degree: int) -> F:
    assert 0 <= x < degree + 2
    remainder = x ** (degree + 1) / factorial(degree + 1)
    remainder /= 1 - x / (degree + 2)
    return exp_lower(x, degree) + remainder


def main() -> None:
    checks = {
        # pi < 22/7 implies 1 + 4800 pi < 105607/7.
        "log_1000_gt_6907_over_1000":
            F(1000) - exp_upper(F(6907, 1000), 60),
        "log_1_plus_4800pi_lt_4811_over_500":
            exp_lower(F(4811, 500), 70) - F(105607, 7),
        "log_14400001_lt_17":
            exp_lower(F(17), 80) - F(14400001),
        # The three rank corrections decrease for N >= 400.
        "kappa_N_gt_473_over_20_for_N_ge_400":
            F(947, 40)
            - (4 * F(4811, 500) + 83 * 17) / 159999
            - F(9, 800)
            - F(473, 20),
        # sqrt(2) < 99/70 and exp lower bound.
        "physical_Dirichlet_gap_gt_500":
            F(81, 4) * exp_lower(F(293, 90), 25)
            - 16 * F(99, 70)
            - 500,
        "radius_bound_below_19_over_10":
            F(19, 10) ** 2 - F(18, 5),
        "theta_derivative_bound_at_extreme":
            F(1, 4) - F(17, 1) / F(9, 2) ** 3,
        "log_200_gt_5298_over_1000":
            F(200) - exp_upper(F(5298, 1000), 50),
        "log_1_plus_960pi_lt_8013_over_1000":
            exp_lower(F(8013, 1000), 60) - F(21127, 7),
        "log_2880001_lt_15":
            exp_lower(F(15), 75) - F(2880001),
        "wide_kappa_N_gt_31_over_2_for_N_ge_400":
            F(1563, 100)
            - (4 * F(8013, 1000) + 83 * 15) / 159999
            - F(9, 800)
            - F(31, 2),
        "wide_physical_Dirichlet_gap_gt_60":
            F(81, 4) * exp_lower(F(13, 9), 18)
            - 16 * F(99, 70)
            - 60,
        "wide_whole_tube_observation_rate":
            F(31, 2) - F(103, 8),
    }
    for label, difference in checks.items():
        assert difference > 0, label
    result = {
        "exact_rational_check": "passed",
        "rank_onset": 400,
        "tube_width": "1/1000",
        "strict_gap": 500,
        "wide_tube_width": "1/200",
        "wide_strict_gap": 60,
        "wide_whole_tube_squared_observation_rate": "21/8",
        "positive_margin_decimal": {
            label: float(difference) for label, difference in checks.items()
        },
        "scope": "Constant certificate; no numerical BFSS eigenvalue claim.",
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
