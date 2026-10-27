"""Exact constants for the global Jordan-defect/inertia comparison.

Pure standard-library arithmetic. Run with:
    uv run --offline --no-project jordan_certificate.py

This verifies the finite combinatorial constants, threshold powers and
inherited current powers. It is not a
formal proof of the matrix inequalities or a numerical BFSS spectrum.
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
            "passed": True,
            "comparison": "exact Fraction equality",
            "value": fs(lhs),
        }

    def nonnegative(name: str, margin: F) -> None:
        assert margin >= 0, name
        checks[name] = {
            "passed": True,
            "comparison": "nonnegative exact Fraction",
        }

    def positive(name: str, margin: F) -> None:
        assert margin > 0, name
        checks[name] = {
            "passed": True,
            "comparison": "strictly positive exact Fraction",
        }

    # A sum of three sign-error terms each carrying coefficient two:
    # (2(a+b+c))^2 <=12(a^2+b^2+c^2).
    equal("sign_pair_square_coefficient", F(2) ** 2 * 3, F(12))

    # There are at most nine active directions, in decreasing Gram order.
    # The outer telescope Cauchy factor is k-1 and diagonal multiplicity
    # in the unordered pair sum is k-1. The off-diagonal contribution is
    # smaller because J sums both orientations.
    active_bounds = {}
    for k in range(1, 10):
        active = 2 * 12 * (k - 1) ** 2 + 4
        assert active <= 1540
        active_bounds[str(k)] = active
    equal("largest_active_numerator_coefficient",
          F(2 * 12 * 8 ** 2 + 4), F(1540))
    equal("inactive_numerator_coefficient", F(2 * 9), F(18))

    # Ordered averaging over all 2^k subwords gives denominator n^2/2^k-1.
    equal("largest_word_count", F(2) ** 9, F(512))
    positive("first_integer_rank_above_square_root_512", F(23 ** 2 - 512))
    nonnegative("previous_rank_not_above_square_root_512", F(512 - 22 ** 2))

    # tau = 8 sqrt(J), with no numerical optimization.
    tau_scale = F(8)
    numerator_factor = F(1540) / tau_scale + 18 * tau_scale
    equal("optimized_rational_numerator", numerator_factor, F(673, 2))
    exact_rank_factor = 512 * numerator_factor
    equal("rank_dependent_coefficient", exact_rank_factor, F(172288))

    # n>=32 gives n^2>=1024=2*512, so n^2/(n^2-512)<=2.
    equal("uniform_rank_threshold", F(32 ** 2), F(2 * 512))
    uniform_before_rounding = 2 * exact_rank_factor
    equal("uniform_coefficient_before_rounding",
          uniform_before_rounding, F(344576))
    cj = F(2 ** 19)
    positive("uniform_coefficient_less_than_2_to_19",
             cj - uniform_before_rounding)
    equal("squared_inertia_to_jordan_coefficient", 1 / cj ** 2, F(1, 2 ** 38))

    # Gamma_w = 2^-14 n^-9/4 rho^-3 and Delta_w=(Gamma_w/Cj)^2.
    equal("weighted_threshold_dyadic_exponent",
          2 * (-F(14) - F(19)), -F(66))
    equal("weighted_threshold_rank_exponent",
          2 * (-F(9, 4)), -F(9, 2))
    equal("weighted_threshold_radius_exponent", 2 * (-F(3)), -F(6))

    # The inherited beta_n lower bound is 16/19.
    # The Jordan exponent halves it; p=1/4 corresponds exactly to the
    # old inverse-inertia exponent 1/2.
    beta_lower = F(16, 19)
    jp = F(1, 4)
    positive("quarter_power_is_admissible", beta_lower / 2 - jp)
    moment_factor = jp / (beta_lower / 2 - jp)
    equal("quarter_moment_coefficient", moment_factor, F(19, 13))
    equal("full_singular_weight_coefficient", 1 + moment_factor, F(32, 13))
    equal("native_energy_weight_coefficient",
          8 * (1 + moment_factor), F(256, 13))
    equal("original_curvature_energy_coefficient",
          2 * 8 * (1 + moment_factor), F(512, 13))

    # Actual unchanged original current at m >= sqrt(N).
    equal("first_current_power_at_sqrt_parent_rank",
          -F(1, 2) - F(1, 2) * F(2, 3), -F(5, 6))
    equal("second_current_power_at_sqrt_parent_rank",
          F(3, 2) - F(1, 2) * F(10, 3), -F(1, 6))

    # Primary all-child fifth-power profile: m=ceil(N^(2/3)).
    equal("adaptive_current_energy_power",
          -F(1, 2) - F(2, 3) * F(2, 3), -F(17, 18))
    equal("adaptive_current_norm_power",
          F(3, 2) - F(2, 3) * F(10, 3), -F(13, 18))
    equal("adaptive_gram_energy_power",
          -F(1) - F(2, 3) * F(7, 3), -F(23, 9))
    equal("adaptive_gram_norm_power",
          F(1) - F(2, 3) * 5, -F(7, 3))
    positive("adaptive_gram_is_smaller_than_h_N",
             F(7, 3) - 2)

    # Exact rank-16 exception, using Pauli words on four qubits.
    # A word is represented by binary (X,Z) masks; the symplectic parity
    # determines whether two Hermitian Pauli words anticommute. These
    # are the eight Jordan-Wigner generators and the all-Z generator.
    gamma_words = []
    for j in range(4):
        gamma_words.append((1 << j, (1 << j) - 1))
        gamma_words.append((1 << j, (1 << (j + 1)) - 1))
    gamma_words.append((0, 15))

    def anticommutes(a: tuple[int, int], b: tuple[int, int]) -> int:
        return ((a[0] & b[1]).bit_count()
                + (a[1] & b[0]).bit_count()) % 2

    pair_count = sum(anticommutes(gamma_words[i], gamma_words[j])
                     for i in range(9) for j in range(i))
    equal("clifford_16_all_generator_pairs_anticommute",
          F(pair_count), F(36))
    characters = [sum(anticommutes((x, z), gamma)
                      for gamma in gamma_words)
                  for x in range(16) for z in range(16)]
    equal("clifford_16_only_identity_in_common_commutant",
          F(characters.count(0)), F(1))
    equal("clifford_16_smallest_nontrivial_negative_sign_count",
          F(min(c for c in characters if c)), F(2))
    equal("clifford_16_full_inertia_gap_at_unit_radius",
          F(4, 9) * min(c for c in characters if c), F(8, 9))
    clifford_k = F(36) * F(4, 81)
    clifford_u = F(16 ** 2 - 1, 2 * 16 ** 2) * clifford_k
    equal("clifford_16_quartic_normalization",
          clifford_u, F(85, 96))
    equal("clifford_16_exact_jordan_defect",
          1 - F(1, 9) - F(16 ** 2, 16 ** 2 - 1) * clifford_u,
          F(0))

    return {
        "status": "passed",
        "arithmetic": "Python standard-library fractions.Fraction and exact integer bit arithmetic",
        "check_count": len(checks),
        "checks": checks,
        "finite_active_direction_bounds": active_bounds,
        "clifford_16_inertia_sign_multiplicities": {
            str(count): characters.count(count)
            for count in sorted(set(characters))
        },
        "exact_constants": {
            "rank_dependent_inertia_coefficient":
                "172288*n^2/(n^2-512)",
            "rank_dependent_onset": "n >= 23",
            "uniform_inertia_coefficient": "524288 = 2^19",
            "uniform_onset": "n >= 32",
            "quartic_ceiling_deficit": "2^-38*g_n^2",
            "weighted_jordan_threshold": "2^-66*n^(-9/2)*rho^(-6)",
            "inverse_jordan_exponent": "1/4",
            "inverse_jordan_moment_coefficient": "19/13",
            "curvature_energy_coefficient": "512/13",
            "earlier_large_child_current_at_m_sqrt_N": "O(N^(-1/6))",
            "primary_all_child_current_at_m_N_two_thirds":
                "O(N^(-13/18))",
            "primary_direct_sum_gram_at_m_N_two_thirds":
                "O(N^(-7/3)) = o(h_N)",
        },
        "scope": (
            "Exact constants and algebraic powers only. The tracefree real "
            "superoperator argument and clipped-sign estimates are proved "
            "in the accompanying note. No numerical BFSS eigenvalue is used."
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

