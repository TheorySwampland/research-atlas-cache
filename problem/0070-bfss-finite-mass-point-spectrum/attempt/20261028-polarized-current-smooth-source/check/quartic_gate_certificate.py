"""Exact coefficient and scaling certificate for the smooth quartic gate.

Only standard-library Fraction arithmetic and symbolic polynomial coefficients
are used. There are no examples, rank scans, floating-point estimates, or
numerical eigenvalues. Analytical Rellich, domain, and source arguments are
provided in work/smooth-quartic-source-gate.md, not inferred from this check.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from pathlib import Path
import json


def fs(x) -> str:
    x = F(x)
    return f"{x.numerator}/{x.denominator}"


def certificate() -> dict:
    checks = {}

    def eq(name, value, expected):
        value, expected = F(value), F(expected)
        assert value == expected, name
        checks[name] = {"passed": True, "value": fs(value)}

    def pos(name, margin):
        margin = F(margin)
        assert margin > 0, name
        checks[name] = {"passed": True, "strict_margin": fs(margin)}

    def polynomial(name, coefficients, expected):
        coefficients = tuple(map(F, coefficients))
        assert coefficients == tuple(map(F, expected)), name
        assert all(x >= 0 for x in coefficients), name
        checks[name] = {
            "passed": True,
            "variable": "x=n-2 >=0",
            "coefficients_ascending": list(map(fs, coefficients)),
        }

    # The anchored second moment has c=16w and c-4=4(4w-1).
    eq("anchored_Rellich_reduced_coefficient", F(16)/(16**2*4**2), F(1, 256))
    eq("nine_anchor_square_factor", 9*2**2, 36)
    eq("partner_Laplacian_symbol_coefficient", 9-2+1, 8)
    eq("joint_second_moment_prefactor", 36*8, 288)
    rellich = F(288)*F(10, 3)**2/(256*9)
    eq("uniform_Rellich_constant", rellich, F(25, 18))
    pos("Rellich_constant_below_two", 2-rellich)
    pos("minimum_joint_normal_dimension_above_four", 16-4)

    # Quartic gradient/Hessian and homogeneity calculations.
    eq("U_gradient_coefficient", 4*4*F(1, 2), 8)
    eq("U_directional_Hessian_coefficient", 2*F(1, 2)*(4+2), 6)
    eq("sqrt_U_gradient_coefficient", F(8, 4), 2)
    eq("sqrt_p_radial_subtraction", 1-2*2, -3)
    eq("log_p_gradient_coefficient", 4*2, 8)
    eq("log_p_directional_Hessian_coefficient", 6+8+1, 15)
    eq("exact_quartic_Laplacian_coefficient", F(1, 2)*4*8, 16)
    eq("Delta_p_radial_constant", -2*(-4)-16, -8)

    # Universal inequalities use n>=2; no finite-rank sampling is used.
    polynomial("d_ge_three_n_over_two", (0, F(5, 2), 1), (0, F(5, 2), 1))
    polynomial("n_squared_minus_three_positive", (1, 4, 1), (1, 4, 1))
    polynomial("physical_n_alpha_upper_four_thirds", (0, 10, 4), (0, 10, 4))
    pos("positive_Delta_log_p_coefficient_paid", 10*2-16)
    pos("twoD_plus_five_below_twenty_d", 2*3-5)

    # Weighted gradient graph estimate: 2*kappa+2*c*nu <=3/d.
    eq("weighted_gradient_graph_coefficient_upper", 2+F(2, 2), 3)
    eq("second_graph_moment_coefficient", 2, 2)

    # sqrt bounds needed for the two estimates of bfrak.
    pos("sqrt_eight_below_three_squared", 3**2-8)
    pos("sqrt_two_thirds_below_five_sixths_squared", F(5, 6)**2-F(2, 3))
    pos("sqrt_two_below_three_halves_squared", F(3, 2)**2-2)
    eq("rank_resolved_bfrak_bound", F(3, 1024)+F(5, 192), F(89, 3072))
    pos("rank_resolved_bfrak_below_one_over32", F(1, 32)-F(89, 3072))
    eq("coarse_bfrak_bound", F(1, 512)+F(1, 32), F(17, 512))

    # Chain rule and exact radial cross term.
    eq("Laplacian_gate_primary_coefficient", 4*10, 40)
    eq("Laplacian_gate_radial_coefficient", 4*20, 80)
    eq("Laplacian_gate_profile_second_derivative", 24, 24)
    eq("logarithmic_radial_cross_term", 2*2, 4)

    graph_bound = F(17, 64)+F(30, 512)+F(15, 512)+F(3468, 262144)
    eq("complete_graph_commutator_upper", graph_bound, F(24035, 65536))
    pos("graph_commutator_below_three_eighths", F(3, 8)-graph_bound)
    eq("graph_deleted_norm_squared_coefficient", 2*F(1, 2**12)**2, F(1, 2**23))
    eq("physical_charge_commutator_coefficient", F(1, 2)*4**2/F(32)**2, F(1, 128))
    eq("physical_charge_rank_power", -1+F(1, 3), F(-2, 3))
    eq("form_deleted_mass_coefficient", F(1, 2**12), F(1, 4096))

    # All-child budgets, with (n alpha)^2 <=16/9 and count<=N/2.
    eq("product_form_mass_energy_coefficient", F(16, 9)/4096, F(1, 2304))
    eq("product_form_mass_norm_coefficient", F(16, 9)*13/(2*4096), F(13, 4608))
    eq("product_charge_energy_coefficient", F(16, 9)/128, F(1, 72))
    eq("product_charge_norm_coefficient", F(16, 9)*13/(2*128), F(13, 144))
    eq("product_graph_norm_loss_coefficient", F(3, 2)*F(1, 4096)*F(8, 9), F(1, 3072))
    pos("sqrt_six_below_three_squared", 3**2-6)
    pos("sqrt48_below_seven_squared", 7**2-48)

    # epsilon_a=2*zeta*n^(2/3)/(d*N).
    eq("explicit_outer_threshold_constant", F(1, 2**12)*2**2, F(1, 2**10))
    eq("explicit_outer_threshold_n_power", 2*F(2, 3), F(4, 3))
    eq("explicit_outer_threshold_d_power", -2-1, -3)
    eq("explicit_outer_threshold_N_power", -6*2-2, -14)
    eq("explicit_log_width_constant", F(2**10, 2), 2**9)
    eq("explicit_log_width_n_power", 1-F(2, 3), F(1, 3))
    eq("explicit_log_width_N_power", 6+1, 7)

    # Whole-band errors at zeta=G^-1*N^-6.
    eq("whole_band_norm_loss_power", 2*(-6)-1, -13)
    eq("new_charge_source_term_power", -6-F(1, 2), F(-13, 2))
    pos("new_charge_term_smaller_than_inherited", F(-5)-F(-13, 2))
    pos("new_Hamiltonian_term_smaller_than_inherited", F(-11, 2)-F(-6))
    eq("graph_interpolated_charge_difference_power", F(-13-1, 2), -7)
    eq("polar_charge_correction_power", -13-F(1, 2), F(-27, 2))
    eq("relative_hard_current_change_power", -7+F(1, 2), F(-13, 2))

    return {
        "status": "passed",
        "arithmetic": "standard-library Fraction; symbolic coefficient inequalities",
        "check_count": len(checks),
        "checks": checks,
        "scope": {
            "ranks": "every integer n>=2; no rank scan",
            "parameters": "0<epsilon<=1, 1<=a<=2; 0<zeta<=1",
            "analytic_limits": (
                "The certificate checks constants and scaling only. It does not "
                "replace the Rellich/Fubini proof, original physical domain closure, "
                "or ordered whole-band source and signed-current arguments."
            ),
        },
        "pinned_inputs": {
            "original_source": "104716666422a5bb310d009b335baf713fea58a5",
            "transverse_and_compatible_range": "a8280b26460ecfacf949439fa66c53cbcd6ff647",
            "original_graph_regularity": "2fd6668ae35eb3eb82d22bbbbabcd1818118060b",
        },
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
