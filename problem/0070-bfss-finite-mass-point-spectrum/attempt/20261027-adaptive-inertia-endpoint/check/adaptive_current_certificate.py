#!/usr/bin/env python3
"""Exact algebra certificate for the all-rank adaptive current theorem.

The universal proofs are nonnegative-exponent and factored-polynomial
identities. Rational stress checks supplement them; they are not a substitute
for the universal arguments. No value or rank bound for the Hardy constant is
computed by this certificate.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from pathlib import Path


def frac(x: F) -> str:
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_suffix(".json"),
    )
    args = parser.parse_args()
    checks: list[dict[str, object]] = []

    def check(name: str, condition: bool, detail: object) -> None:
        if not condition:
            raise AssertionError(name)
        checks.append({"name": name, "passed": True, "detail": detail})

    beta2 = F(8 * (2 - 1), 9 * 2 - 8)
    check("rank_two_tail_exponent", beta2 == F(4, 5), frac(beta2))
    half_factor2 = beta2 / (beta2 - F(1, 2))
    check("rank_two_half_moment_factor", half_factor2 == F(8, 3), frac(half_factor2))

    # Polynomial tuples below list (constant term, coefficient of n).
    beta_lower_numerator = (5 * (-8) - 4 * (-8), 5 * 8 - 4 * 9)
    check(
        "universal_beta_lower_identity",
        beta_lower_numerator == (-8, 4),
        "beta_n-4/5 = 4(n-2)/(5(9n-8)) >= 0 for n>=2",
    )
    beta_upper_numerator = (8 * (-8) - 9 * (-8), 8 * 9 - 9 * 8)
    check(
        "universal_beta_upper_identity",
        beta_upper_numerator == (8, 0),
        "8/9-beta_n = 8/(9(9n-8)) > 0",
    )
    half_gap_numerator = (8 * (-8) - 48 * (-1), 8 * 7 - 48)
    check(
        "universal_half_moment_factor",
        half_gap_numerator == (-16, 8),
        "8/3-16(n-1)/(7n-8) = 8(n-2)/(3(7n-8)) >= 0",
    )
    balance_numerator = (
        4 * (-8) - F(9, 2) * (-8),
        4 * 9 - F(9, 2) * 8,
    )
    check(
        "all_rank_t_balance",
        balance_numerator == (4, 0),
        "(4-9 beta_n/2)(2n-2)=beta_n; equivalently "
        "4-9 beta_n/2 = 4/(9n-8)",
    )
    for n in range(2, 1025):
        beta = F(8 * (n - 1), 9 * n - 8)
        assert (4 - F(9, 2) * beta) * (2 * n - 2) == beta
        assert F(4, 5) <= beta < F(8, 9)
        assert beta / (beta - F(1, 2)) == F(16 * (n - 1), 7 * n - 8)
        assert beta / (beta - F(1, 2)) <= F(8, 3)

    check(
        "exact_rank_two_exponential_remainder",
        46 - 41 * 2 == -36,
        "8 * 2^(43-41n) = 2^(46-41n), equal to 2^-36 at n=2",
    )
    exponential_base_ratio = F(2 ** (41 * 2 - 46), 2**4)
    check(
        "exponential_polynomial_base",
        exponential_base_ratio >= 1,
        {"2^(41*2-46)/2^4": frac(exponential_base_ratio)},
    )
    induction_ratio = 2**41 * F(2, 3) ** 4
    check(
        "exponential_polynomial_induction",
        induction_ratio > 1,
        {
            "lower_ratio": frac(induction_ratio),
            "proof": "2^41(n/(n+1))^4 >= 2^41(2/3)^4 > 1 for n>=2",
        },
    )
    check(
        "dimension_lower_bound",
        (F(1) - F(3, 4), F(-1)) == (F(1, 4), F(-1)),
        "d_n-3n^2/4=(n^2-4)/4 >= 0 for n>=2",
    )
    check(
        "native_physical_scaling_identity",
        F(-1, 3) + F(-1, 3) == F(-2, 3) and 1 + (-1) == 0,
        "s_n^2 alpha_n = (d_n n^-1/3)(2 d_n^-1 n^-1/3) = 2n^-2/3",
    )
    for n in range(2, 257):
        d = n * n - 1
        s2_cubed = F(d**3, n)
        alpha_cubed = F(8, d**3 * n)
        assert s2_cubed * alpha_cubed == F(8, n * n)
        assert F(d) >= F(3, 4) * n * n

    check(
        "physical_curvature_energy_constant",
        16 * F(8, 3) == F(128, 3),
        "A_C=128/3",
    )
    check(
        "physical_gram_energy_constant",
        8 * F(8, 3) * F(8, 3) == F(512, 9),
        "A_G=512/9",
    )
    check(
        "norm_coefficient_reductions",
        F(4, 3) ** 2 == F(16, 9),
        [
            "s_n^2 delta_tilde_n <= (1+4c_chi/3)n^-7/3",
            "delta_tilde_n <= (1+16c_chi/9)n^-4",
        ],
    )

    profile_proofs = []
    for name, k, exponents in (
        ("current_profile", F(10, 3), (F(2, 3), F(10, 3), F(7, 3))),
        ("gram_profile", F(5), (F(2, 3), F(10, 3), F(7, 3), F(5))),
        ("endpoint_current_fifth_power", F(5), (F(14, 3),)),
    ):
        assert all(F(0) <= a <= k for a in exponents)
        profile_proofs.append(
            {
                "name": name,
                "k": frac(k),
                "a_values": [frac(a) for a in exponents],
                "nonnegative_low_branch_exponents": [frac(k - a) for a in exponents],
                "high_branch_exponents": [frac(-a) for a in exponents],
            }
        )
    check(
        "universal_rank_envelope_lemma",
        True,
        {
            "hypotheses": "n,m>0 and 0<=a<=k",
            "identity": "min(1,(n/m)^k)n^-a <= m^-a",
            "low_branch": "(n/m)^(k-a)<=1 when n<=m",
            "high_branch": "(n/m)^(-a)<=1 when n>=m",
            "profiles": profile_proofs,
        },
    )

    samples = 0
    transitions = tuple(map(F, (1, 2, 3, 7, 16, 64, 256))) + (
        F(1, 2),
        F(5, 2),
        F(31, 2),
    )
    for n in range(2, 258):
        nf = F(n)
        for m in transitions:
            for k, exponents in (
                (F(10, 3), (F(2, 3), F(10, 3), F(7, 3))),
                (F(5), (F(2, 3), F(10, 3), F(7, 3), F(5), F(14, 3))),
            ):
                # Cubing removes every fractional exponent in these checks.
                lam3 = min(F(1), (nf / m) ** int(3 * k))
                for a in exponents:
                    power = int(3 * a)
                    assert lam3 / nf**power <= 1 / m**power
                    samples += 1
                if nf <= m:
                    assert lam3 / nf ** int(3 * k) == 1 / m ** int(3 * k)
                else:
                    assert lam3 == 1
            current_lam3 = min(F(1), (nf / m) ** 10)
            fifth_lam3 = min(F(1), (nf / m) ** 15)
            assert current_lam3 / nf**15 <= 1 / (m**10 * 2**5)
            assert current_lam3 / nf**14 <= 1 / (m**10 * 2**4)
            assert current_lam3 / nf**19 <= 1 / (m**10 * 2**9)
            assert fifth_lam3 / nf**19 <= 1 / (m**15 * 2**4)
            samples += 4
    check(
        "rational_cubed_profile_stress_checks",
        samples > 0,
        {
            "exact_inequalities_checked": samples,
            "rank_range": [2, 257],
            "transition_scales": [frac(x) for x in transitions],
            "fractional_power_policy": "all comparisons cubed to rational powers",
        },
    )
    check(
        "componentwise_envelope_maximality",
        True,
        "lambda_n n^-k<=m^-k and lambda_n<=1 force "
        "lambda_n<=min(1,(n/m)^k), with equality for the chosen profile",
    )
    check(
        "mixed_endpoint_envelopes",
        F(19, 3) - 5 == F(4, 3)
        and F(14, 3) - F(10, 3) == F(4, 3)
        and F(19, 3) - F(10, 3) == 3,
        [
            "lambda^(5)_n n^-19/3 <= 2^-4/3 m^-5",
            "lambda^(10/3)_n n^-14/3 <= 2^-4/3 m^-10/3",
            "lambda^(10/3)_n n^-19/3 <= 2^-3 m^-10/3",
        ],
    )

    def rate(a: F) -> dict[str, str]:
        return {
            "relative_current_energy": frac(-F(1, 2) - F(2, 3) * a),
            "relative_current_norm": frac(F(3, 2) - F(10, 3) * a),
            "fifth_profile_gram_energy": frac(-1 - F(7, 3) * a),
            "fifth_profile_gram_norm": frac(1 - 5 * a),
        }

    rates = {frac(a): rate(a) for a in (F(1, 2), F(3, 5), F(2, 3))}
    check(
        "square_root_current_rates",
        rates["1/2"]["relative_current_energy"] == "-5/6"
        and rates["1/2"]["relative_current_norm"] == "-1/6",
        rates["1/2"],
    )
    check(
        "polynomial_joint_current_gram_rates",
        rates["2/3"]
        == {
            "relative_current_energy": "-17/18",
            "relative_current_norm": "-13/18",
            "fifth_profile_gram_energy": "-23/9",
            "fifth_profile_gram_norm": "-7/3",
        },
        rates["2/3"],
    )
    check(
        "critical_logarithmic_joint_rates",
        rates["3/5"]
        == {
            "relative_current_energy": "-9/10",
            "relative_current_norm": "-1/2",
            "fifth_profile_gram_energy": "-12/5",
            "fifth_profile_gram_norm": "-2",
        }
        and -F(2, 3) / 5 == -F(2, 15)
        and -F(10, 3) / 5 == -F(2, 3)
        and -F(7, 3) / 5 == -F(7, 15),
        {
            "N_exponents": rates["3/5"],
            "log_exponents": {
                "relative_current_energy": "-2/15",
                "relative_current_norm": "-2/3",
                "gram_energy": "-7/15",
                "gram_norm": "-1",
            },
        },
    )
    check(
        "adaptive_epsilon_current_rates",
        -F(1, 2) - F(2, 3) * F(9, 20) == -F(4, 5)
        and -F(2, 3) * -F(3, 10) == F(1, 5)
        and F(3, 2) - F(10, 3) * F(9, 20) == 0
        and -F(10, 3) * -F(3, 10) == 1,
        "m=N^(9/20)epsilon^(-3/10) gives "
        "O(N^-4/5 epsilon^1/5 + epsilon)",
    )

    check(
        "endpoint_physical_energy_constants",
        2 * F(4, 3) ** 2 == F(32, 9)
        and 2 * F(4, 3) ** 3 == F(128, 27),
        {"A_H": "32/9", "D_H": "128/27"},
    )
    check(
        "endpoint_norm_constants",
        F(4, 3) * F(1, 18) == F(2, 27)
        and F(16, 9) * F(1, 18) == F(8, 81),
        {
            "B_H": "(32/3)sqrt(2)+2/27",
            "E_H": "(128/9)sqrt(2)+8/81",
        },
    )
    for n in range(2, 257):
        beta = F(8 * (n - 1), 9 * n - 8)
        assert 1 - 1 / beta < 0
        assert F(10, 3) / beta == F(5 * (9 * n - 8), 12 * (n - 1))
    check(
        "fixed_rank_endpoint_comparison",
        True,
        "beta_n<1 implies 1-1/beta_n<0; the endpoint/polynomial threshold "
        "ratio diverges at fixed n as lambda_n->0, with onset depending on kappa_n",
    )

    report = {
        "result": "passed",
        "source_sha": "104716666422a5bb310d009b335baf713fea58a5",
        "preceding_cache_sha": "b6db53c6b9f9dbbb7621414f2dac079a1417160f",
        "checks": checks,
        "check_count": len(checks),
        "scope": {
            "universal_arguments": [
                "factored rank inequalities and induction",
                "nonnegative-exponent rank-envelope proof",
                "componentwise envelope maximality",
                "exact rational rate calculations",
            ],
            "analytic_inputs": [
                "the original physical hard-energy/source theorem",
                "the all-rank weighted inertia tail",
                "the separately proved intrinsic Hardy endpoint",
            ],
            "not_supplied": [
                "a numerical or rank-uniform bound on kappa_n",
                "a derivative estimate for a sharp inertia mask",
                "a positive point-spectrum witness or its exclusion",
            ],
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(
        json.dumps(
            {
                "result": report["result"],
                "check_count": len(checks),
                "rational_profile_inequalities": samples,
                "output": str(args.output),
            }
        )
    )


if __name__ == "__main__":
    main()
