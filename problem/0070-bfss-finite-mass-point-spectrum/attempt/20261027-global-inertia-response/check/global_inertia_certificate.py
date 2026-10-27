"""Exact constants and scaling in the all-radius full-inertia theorem.

Run from this attempt:
    uv run --no-project check/global_inertia_certificate.py --output output/global-inertia-certificate.json

All decisions use exact rational arithmetic. This checks the displayed constants
and algebra, not the analytic form-domain proof or any physical eigenvalue.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json


def exp_upper(x: F, degree: int) -> F:
    assert 0 <= x < degree + 2
    total = sum((x**j / factorial(j) for j in range(degree + 1)), F(0))
    return total + x**(degree + 1) / factorial(degree + 1) / (1-x/(degree+2))


def certificate() -> dict:
    checks = {}

    def positive(name: str, margin: F) -> None:
        assert margin > 0, name
        checks[name] = {"passed": True, "exact_positive_margin": str(margin)}

    def identity(name: str, actual: F, expected: F) -> None:
        assert actual == expected, name
        checks[name] = {"passed": True, "exact_value": str(actual)}

    # Classical input pi < 4. The other two estimates have finite certificates.
    positive("e_less_than_3", F(3)-exp_upper(F(1), 12))
    positive("sqrt2_less_than_3_over_2", F(3, 2)**2-2)
    positive("flag_net_constant_less_than_2_power_9", F(2**9)-(1+64*F(4)))
    # K0^2=e(1+32 sqrt(2))/16 < 147/16 < 16, hence K0<4.
    identity("K0_squared_upper", F(3)*(1+32*F(3, 2))/16, F(147, 16))
    positive("K0_less_than_4", F(4)**2-F(147, 16))
    identity("tube_base_binary_exponent", F(9)+9*2-8*6, F(-21))

    # In the full-profile bound: theta^-5 eta^8 R^(11/2),
    # eta = 2^-6 theta^(5/8) R^-3/4 and theta=1/N.
    identity("theta_cancellation", F(-5)+8*F(5, 8), F(0))
    identity("shell_radius_exponent_per_q", F(11, 2)-8*F(3, 4), F(-1, 2))
    identity("gap_rank_exponent", -4*F(5, 8)-1, F(-7, 2))
    identity("gap_radius_exponent", -4*F(3, 4)-2, F(-5))
    identity("gap_constant", F(1, 64)**4/4, F(1, 2**26))

    # Nontrivial q >= 2N-2. For every N>=3, q-N >= N-2 >= 1.
    # This checks the constant and linear coefficients in 2N-2-N=N-2.
    identity("minimum_profile_minus_N_linear", F(2)-1, F(1))
    identity("minimum_profile_minus_N_constant", F(-2), F(-2))
    positive("minimum_profile_margin_at_N3", F(3)-2)

    # 4 * 2^(N-1) * (2^-21)^(2N-2) = 2^(43-41N).
    identity("profile_sum_binary_constant", F(2)-1+42, F(43))
    identity("profile_sum_binary_linear", F(1)-42, F(-41))
    identity("minimum_profile_radius_power_linear", -F(2)/2, F(-1))
    identity("minimum_profile_radius_power_constant", -F(-2)/2, F(1))

    # Dyadic sums are exact. The first is bounded uniformly by its N=3 value.
    positive("profile_geometric_series_less_than_2", F(2)-1/(1-F(1, 4)))
    identity("dyadic_energy_coefficient", 2/(1-F(1, 2)), F(4))
    identity("dyadic_IMS_coefficient_without_pi_squared", F(1, 8)/(1-F(1, 8)), F(1, 7))
    # 45-41N <= -20N iff 45<=21N, valid from N=3 onward.
    positive("binary_simplification_margin_at_N3", F(21)*3-45)

    delta_at_N3_upper = F(1, 2**60)+F(4)**2/(7*8**2)
    positive("delta_N_less_than_1_over_25_for_all_N_ge3", F(1, 25)-delta_at_N3_upper)
    identity("Dirichlet_gap_from_delta_1_over_25", (1-F(1, 25))/4, F(6, 25))
    identity("native_mass_window_rank_power", F(-2)-F(4, 3), F(-10, 3))
    identity("IMS_remainder_rank_power", F(-2)*2, F(-4))

    # Optimization of (b/s)^M exp[2(W+F)s^2/(h^2(M+8))]:
    # s^2=h^2 M(M+8)/(4(W+F)) makes the exponential exp(M/2).
    identity("optimized_exponential_coefficient_per_dimension", F(2)/4, F(1, 2))

    return {
        "status": "passed",
        "arithmetic": "Python standard-library fractions.Fraction only",
        "classical_input": "pi < 4",
        "check_count": len(checks),
        "check": checks,
        "rank_range": "Every N >= 3; coefficient inequalities and monotonicity are used, not finite-rank sampling.",
        "theorem": {
            "bad_gap_threshold": "2^-26 N^-7/2 max(1,|y|)^-5",
            "quadratic_form_bound": "1_bad <= 4 L_N + [2^-20N + pi^2/(7(N^2-1)^2)] I",
            "bad_domain_Dirichlet_gap": "> 6/25",
            "tube_width": "2^-6 N^-5/8 R^-3/4",
            "auxiliary_profile_observation": "2^(43-41N) R^-(N-1)",
        },
        "scope": "Exact constants and algebra only. No eigenvalue computation or full formal proof is asserted.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = certificate()
    rendered = json.dumps(result, indent=2, sort_keys=True)+"\n"
    args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
