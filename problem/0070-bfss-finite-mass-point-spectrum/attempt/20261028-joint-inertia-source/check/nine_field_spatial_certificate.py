"""Exact finite-rank constants for spatial exclusion of the nine-field family.

Run with:
    uv run --offline --no-project nine_field_spatial_certificate.py

All comparisons use Fraction arithmetic. This checks the orbit/net dimension
coefficients, all-rank entropy margins, actual gap constants and current powers.
It does not certify the geodesic-cover proof or compute BFSS eigenvalues.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json


def exp_lower(x: F, degree: int) -> F:
    assert x >= 0
    return sum((x**j / factorial(j) for j in range(degree + 1)), F(0))


def exp_upper(x: F, degree: int) -> F:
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

    # N=4m+j, j in {0,1,2,3}. Orbit dimension:
    # q=10m^2+4jm and (5/8)N^2-q=jm+(5/8)j^2 >=0.
    orbit_remainders = {}
    for j in range(4):
        orbit_remainders[str(j)] = {
            "coefficient_of_m": j,
            "constant": fs(F(5, 8) * j*j),
        }
        assert j >= 0 and F(5, 8)*j*j >= 0
    equal("total_matrix_parameter_exponent", F(4) + F(5, 8), F(37, 8))
    positive("rounded_spectrum_operator_bound_at_m100",
             F(17, 8) - (2 + F(3, 200)))
    lip_squared = F(9, 5)**2 + (4*F(17, 8)-1)*F(1, 10)
    equal("combined_parameter_lipschitz_squared_upper",
          lip_squared, F(399, 100))
    positive("combined_parameter_lipschitz_below2_squared", 4-lip_squared)
    positive("spatial_rotation_output_mesh",
             F(1, 2)-F(9, 5)/4)
    positive("amplitude_net_cardinality_subsumed",
             F(24)-F(36, 5))
    equal("subextensive_parameter_power", F(81)+2, F(83))

    pi_upper = F(22, 7)
    k = F(37, 8)
    d400 = F(400**2-1)

    # Narrow epsilon=1/1000.
    positive("log1000_greater_than_69_over10",
             1000-exp_upper(F(69, 10), 70))
    positive("log_1_plus_4000pi_less_than_236_over25",
             exp_lower(F(236, 25), 70)-(1+4000*pi_upper))
    positive("log9600001_less_than17",
             exp_lower(F(17), 90)-9600001)
    narrow_limit_lower = 9*F(69, 10)-k*F(236, 25)
    narrow_correction = (
        k*F(236, 25)+83*17
    )/d400+F(9, 800)
    narrow_all_rank_lower = narrow_limit_lower-narrow_correction
    equal("narrow_all_rank_entropy_lower",
          narrow_all_rank_lower, F(2357701529, 127999200))
    positive("narrow_entropy_greater_than_92_over5",
             narrow_all_rank_lower-F(92, 5))

    # Wider epsilon=1/500.
    positive("log500_greater_than_621_over100",
             500-exp_upper(F(621, 100), 70))
    positive("log_1_plus_2000pi_less_than_35_over4",
             exp_lower(F(35, 4), 70)-(1+2000*pi_upper))
    positive("log4800001_less_than16",
             exp_lower(F(16), 90)-4800001)
    wide_limit_lower = 9*F(621, 100)-k*F(35, 4)
    wide_correction = (
        k*F(35, 4)+83*16
    )/d400+F(9, 800)
    wide_all_rank_lower = wide_limit_lower-wide_correction
    equal("wide_all_rank_entropy_lower",
          wide_all_rank_lower, F(657124299, 42666400))
    positive("wide_entropy_greater_than_77_over5",
             wide_all_rank_lower-F(77, 5))

    # For c=24/epsilon and n>=400, the derivative numerator of
    # log(1+cn)/(n^2-1) is < n[1-2log(1+cn)] <0.
    positive("exp_half_less_than_two",
             2-exp_upper(F(1, 2), 25))
    positive("all_rank_log_argument_above_two",
             F(4800001)-2)

    # Actual native Dirichlet gaps at R=2:
    # 81/(4e^2)*exp(2kappa/9)-16sqrt2.
    positive("sqrt2_below_17_over12_squared", F(17, 12)**2-2)
    equal("narrow_gap_exponent",
          2*F(92, 5)/9-2, F(94, 45))
    equal("wide_gap_exponent",
          2*F(77, 5)/9-2, F(64, 45))
    narrow_gap_lower = F(81, 4)*exp_lower(F(94, 45), 16)-F(68, 3)
    wide_gap_lower = F(81, 4)*exp_lower(F(64, 45), 16)-F(68, 3)
    positive("actual_narrow_Dirichlet_gap_above140", narrow_gap_lower-140)
    positive("actual_wide_Dirichlet_gap_above60", wide_gap_lower-60)
    equal("inner_margin", F(1, 500)-F(1, 1000), F(1, 1000))
    equal("gap_above_observed_energy50", F(60)-50, F(10))

    # Actual whole-space volume observer and compact response.
    equal("narrow_observer_gain",
          F(92, 5)-F(103, 8), F(221, 40))
    equal("wide_observer_gain",
          F(77, 5)-F(103, 8), F(101, 40))

    # m >= 2sqrt(log N) in the original source/current estimate.
    equal("current_low_rank_power",
          F(3, 2)-F(101, 40)*4, -F(43, 5))
    equal("current_logarithm_power", F(1, 2)*F(2, 3), F(1, 3))
    equal("original_residual_power",
          F(19, 6)+2*(-F(13, 4)), -F(10, 3))

    return {
        "status": "passed",
        "arithmetic": "Python standard-library fractions.Fraction only",
        "classical_input": "pi < 22/7",
        "check_count": len(checks),
        "checks": checks,
        "orbit_dimension_remainders_for_N_4m_plus_j": orbit_remainders,
        "exact_constants": {
            "matrix_parameter_exponent": "37/8*N^2",
            "subextensive_parameter_exponent": "83",
            "narrow_width": "1/1000",
            "wide_width": "1/500",
            "narrow_entropy_lower": fs(narrow_all_rank_lower),
            "narrow_entropy_slack_above_92_over5":
                fs(narrow_all_rank_lower-F(92, 5)),
            "wide_entropy_lower": fs(wide_all_rank_lower),
            "wide_entropy_slack_above_77_over5":
                fs(wide_all_rank_lower-F(77, 5)),
            "narrow_native_Dirichlet_gap": ">140",
            "wide_native_Dirichlet_gap": ">60",
            "narrow_low_projection_squared_exponent": "221/40",
            "wide_low_projection_squared_exponent": "101/40",
            "current_low_power": "-43/5",
            "current_source_residual_power": "-10/3",
        },
        "rank_scope": "Every integer N >= 400",
        "scope": (
            "Exact constants and rank powers only. No simulated or numerical "
            "BFSS eigenvalue; analytical cover, observer and source/current "
            "interfaces are justified in the accompanying note."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    result = certificate()
    rendered = json.dumps(result, indent=2, sort_keys=True)+"\n"
    args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()

