#!/usr/bin/env python3
"""Exact coefficient and rank-power checks for the logarithmic inertia gate.

This verifies the algebra after the original weighted tail, Hardy inequality,
and explicit kappa_n bound have been supplied. It does not numerically estimate
a BFSS eigenvalue or replace those analytic inputs.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from pathlib import Path


def fs(value: F) -> str:
    return str(value.numerator) if value.denominator == 1 else str(value)


def poly_const(value):
    value = F(value)
    return {(): value} if value else {}


def poly_var(name):
    return {(name,): F(1)}


def poly_add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for monomial, coefficient in polynomial.items():
            result[monomial] = result.get(monomial, F(0)) + coefficient
    return {monomial: coefficient for monomial, coefficient in result.items() if coefficient}


def poly_scale(coefficient, polynomial):
    coefficient = F(coefficient)
    return {
        monomial: coefficient * value
        for monomial, value in polynomial.items()
        if coefficient * value
    }


def poly_sub(left, right):
    return poly_add(left, poly_scale(-1, right))


def poly_mul(left, right):
    result = {}
    for monomial_left, coefficient_left in left.items():
        for monomial_right, coefficient_right in right.items():
            monomial = tuple(sorted(monomial_left + monomial_right))
            result[monomial] = (
                result.get(monomial, F(0)) + coefficient_left * coefficient_right
            )
    return {monomial: coefficient for monomial, coefficient in result.items() if coefficient}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    checks = []

    def check(name: str, condition: bool, proof) -> None:
        if not condition:
            raise AssertionError(name)
        checks.append({"name": name, "passed": True, "proof": proof})

    check(
        "rank_lower_factorization",
        (2, -3, -2) == (2, 1 - 4, -2),
        "2(n^2-1)-3n=(2n+1)(n-2)>=0 for n>=2",
    )
    check(
        "uniform_delta_bound",
        F(1, 2**36) + F(128, 9) < 16,
        "pi<4 and log(2)>1/2 give c_chi<128; "
        "delta_tilde_n <= 2^-36+128/9 <16",
    )
    check(
        "uniform_H_norm_coefficient",
        8 * F(3, 2) + F(1, 18) < 13 and F(1, 18) < 8,
        "8<c0=8sqrt(2)+1/18<13; h_n^2/2<=1/18<c0",
    )
    check(
        "tail_to_H_bound",
        16 <= 8 * 8,
        "8q_L+delta_tilde||u||^2 <=8(q_L+c0||u||^2)",
    )
    check(
        "gradient_square_coefficients",
        F(1, 4) * 2 * 16 == 8 and F(1, 4) * 2 * 25 == F(25, 2),
        "|grad theta|^2 <= "
        "8pi^2 n/(K^2 sigma^4 g)+25pi^2/(2sigma^2)",
    )
    check(
        "Ward_radius_power",
        1 + 2 - 4 == -1,
        "sigma*r^2*sigma^-4 <= sigma^-1, paying the Hardy weight",
    )
    check(
        "Ward_second_factor_coefficients",
        F(1, 2) * 8 == 4 and F(25, 4) * 8 == 50,
        "second factor <= "
        "[4pi^2 n kappa/(K^2 h^2)+50pi^2sqrt(2)lambda]H[u]",
    )
    check(
        "Ward_gap_coefficient",
        F(3 * 4, 48) == F(1, 4),
        "K^2>=48pi^2 a^-2 kappa d^3 n^-2/3 makes "
        "the squared gap contribution <=a^2n^2/4",
    )
    check(
        "Ward_radial_coefficient",
        F(3 * 50, 600) == F(1, 4),
        "lambda=a^2n^2s^2h^2/(600pi^2sqrt(2)) makes "
        "the squared radial contribution exactly a^2n^2/4",
    )
    check(
        "intrinsic_K_power_identity",
        F(1) - F(1, 3) == F(2, 3) and 1 - 4 == -3,
        "n*s^2*h^4=d^-3 n^2/3, so its reciprocal is d^3 n^-2/3",
    )
    check(
        "explicit_K_coefficient_margin",
        48 * 2**14 < 2**20,
        {"required_to_chosen_ratio": fs(F(48 * 2**14, 2**20))},
    )
    check(
        "explicit_K_rank_exponent",
        8 + 6 - F(2, 3) == 2 * F(20, 3),
        "kappa<=2^14 n^8 and d^3<=n^6 require n^40/3 in K^2",
    )
    check(
        "lambda_is_a_valid_tail_parameter",
        F(4, 3) / 600 == F(1, 450) and F(1, 450) < 1,
        "n^2s^2h^2=n^5/3/d<=4/3; pi^2sqrt(2)>1 "
        "gives 0<lambda<a^2/450<=1",
    )
    check(
        "physical_charge_gap_coefficient",
        F(4, 48) == F(1, 12),
        "the gap part of the physical charge debit is <=a^2n^2h^2H/12",
    )
    check(
        "physical_charge_radial_coefficient",
        F(50, 600) == F(1, 12),
        "the radial part is a^2n^2h^2H/(12sqrt(2))",
    )
    check(
        "physical_charge_total_coefficient",
        F(1, 12) + F(1, 12) == F(1, 6),
        "1/sqrt(2)<1 implies total physical charge debit <=a^2n^2h^2H/6",
    )
    check(
        "global_charge_energy_coefficient",
        F(1, 6) * F(4, 9) * F(2, 3) == F(4, 81),
        "n^2h^2 alpha<=8/27 and the prefactor is 1/6",
    )
    check(
        "global_charge_norm_coefficient",
        F(1, 6) * F(2, 9) == F(1, 27) and F(13, 27) < 1,
        "sum_a n_a^2 h_a^2 <=(2/9)N; c0<13<27",
    )
    check(
        "product_Gram_loss_coefficients",
        8 * F(2, 3) <= 6 and F(16, 2) == 8,
        "alpha<=2/3, delta<16, and at most N/2 nontrivial children "
        "give a^2(6E0+8N||eta||^2)",
    )

    stress_count = 0
    for n in range(2, 1025):
        d = n * n - 1
        assert F(d) >= F(3, 2) * n
        assert F(n * n, d * d) <= F(4, 9)
        assert F(n, d * d) <= F(2, 9)
        alpha3 = F(8, d**3 * n)
        s2_cubed = F(d**3, n)
        assert alpha3 <= F(2, 3) ** 3
        assert n**3 * alpha3 <= 2**3
        assert F(n**6, d**6) * alpha3 <= F(8, 27) ** 3
        assert F(n**5, d**3) <= F(4, 3) ** 3
        assert F(1, d**6) / alpha3 == 1 / (8 * s2_cubed)
        explicit_K_margin = F(2**20 * n**6, 48 * 2**14 * d**3)
        assert explicit_K_margin >= F(4, 3)
        stress_count += 9
    check(
        "exact_rank_stress_checks",
        stress_count == 9207,
        {
            "ranks": [2, 1024],
            "exact_inequalities": stress_count,
            "fractional_power_method": "cubed to rational identities",
            "universal_argument": "the factorizations above apply to every n>=2",
        },
    )

    a_exp = -F(4)
    q_exp = -F(1, 2)
    ward_abs = a_exp + 1
    current_abs = 2 * a_exp + 1
    gram_exp = current_abs
    comm_norm = gram_exp / 2
    check(
        "all_rank_Ward_rate",
        ward_abs == -3 and ward_abs - q_exp == -F(5, 2),
        {"absolute": fs(ward_abs), "relative_to_q": fs(ward_abs - q_exp)},
    )
    check(
        "all_rank_current_rate",
        current_abs == -7 and current_abs - q_exp == -F(13, 2),
        {"absolute": fs(current_abs), "relative_to_q": fs(current_abs - q_exp)},
    )
    check(
        "product_source_rate",
        gram_exp == -7 and comm_norm == -F(7, 2)
        and comm_norm < -F(13, 4),
        {
            "Gram_loss": fs(gram_exp),
            "extra_source_norm": fs(comm_norm),
            "existing_source_floor_order": "-13/4",
            "extra_source_improvement": fs(comm_norm + F(13, 4)),
        },
    )
    one = poly_const(1)
    x, p, mass, energy, debit = map(poly_var, ("x", "p", "mass", "energy", "debit"))
    one_minus_x = poly_sub(one, x)
    one_minus_p = poly_sub(one, p)
    one_minus_px = poly_sub(one, poly_mul(p, x))
    product_identities = {
        "complement_square_difference": (
            poly_sub(poly_sub(one, poly_mul(x, x)), poly_mul(one_minus_x, one_minus_x))
            == poly_scale(2, poly_mul(x, one_minus_x))
        ),
        "union_telescoping_induction": (
            one_minus_px == poly_add(one_minus_p, poly_mul(p, one_minus_x))
        ),
        "union_inequality_margin": (
            poly_sub(poly_add(one_minus_p, one_minus_x), one_minus_px)
            == poly_mul(one_minus_p, one_minus_x)
        ),
        "partition_mass_induction": (
            poly_add(poly_mul(mass, x), poly_mul(mass, one_minus_x)) == mass
        ),
        "partition_IMS_induction": (
            poly_add(
                poly_mul(energy, x),
                poly_mul(energy, one_minus_x),
                poly_mul(poly_mul(mass, debit), poly_add(one_minus_x, x)),
            )
            == poly_add(energy, poly_mul(mass, debit))
        ),
    }
    check(
        "universal_symbolic_sine_cosine_product_identities",
        all(product_identities.values()),
        {
            "method": "exact multivariate polynomials with Fraction coefficients",
            "verified_identities": product_identities,
            "complement_bound": "1-x^2-(1-x)^2=2x(1-x)>=0 on [0,1]",
            "union_bound": (
                "1-px=(1-p)+p(1-x), and "
                "(1-p)+(1-x)-(1-px)=(1-p)(1-x)>=0"
            ),
            "universal_partition_induction": (
                "Start with empty-product mass=1 and IMS cost=0. "
                "Appending a sine/cosine pair with squared weights x and 1-x "
                "preserves mass and maps energy to energy+mass*debit. "
                "Thus every finite number of children has mass=1 and "
                "total IMS cost equal to the sum of the individual debits."
            ),
            "analytic_coordinate_input": (
                "Different children use disjoint physical coordinate blocks; "
                "|grad cos(theta)|^2+|grad sin(theta)|^2=|grad theta|^2."
            ),
        },
    )

    report = {
        "result": "passed",
        "source_sha": "104716666422a5bb310d009b335baf713fea58a5",
        "preceding_cache_sha": "a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d",
        "check_count": len(checks),
        "checks": checks,
        "analytic_inputs": [
            "original physical charge product rule and Lipschitz Ward form",
            "left scalar multiplication commutes with right Clifford action",
            "all-rank weighted inertia tail",
            "weighted first Hardy endpoint",
            "companion explicit geometric bound kappa_n<=2^14 n^8",
        ],
        "scope": [
            "locally Lipschitz masks, first physical form only",
            "original current uses unchanged noncommuting C_a eta",
            "joint-support product source need not retain support after C_a",
            "no q/3 assertion is transferred automatically to the new product source",
            "no boundedness of the unbounded primitive zeta B is inferred",
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "result": report["result"],
        "check_count": len(checks),
        "exact_rank_inequalities": stress_count,
        "output": str(args.output),
    }))


if __name__ == "__main__":
    main()
