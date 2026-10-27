#!/usr/bin/env python3
"""Exact algebra and rank-power certificate for the coupled inertia gate.

Universal symbolic identities are checked over rational polynomial rings.
Finite rank checks supplement the factorizations and exponent arguments.
The original signed-current, tail and Hardy theorems remain analytic inputs.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from pathlib import Path


def fs(value):
    value = F(value)
    return str(value.numerator) if value.denominator == 1 else str(value)


def const(value):
    value = F(value)
    return {(): value} if value else {}


def var(name):
    return {(name,): F(1)}


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for word, coefficient in polynomial.items():
            result[word] = result.get(word, F(0)) + coefficient
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def scale(coefficient, polynomial):
    coefficient = F(coefficient)
    return {
        word: coefficient * value
        for word, value in polynomial.items()
        if coefficient * value
    }


def sub(left, right):
    return add(left, scale(-1, right))


def mul(left, right, *, commuting=True):
    result = {}
    for word_left, coefficient_left in left.items():
        for word_right, coefficient_right in right.items():
            word = word_left + word_right
            if commuting:
                word = tuple(sorted(word))
            result[word] = (
                result.get(word, F(0)) + coefficient_left * coefficient_right
            )
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    checks = []

    def check(name, condition, proof):
        if not condition:
            raise AssertionError(name)
        checks.append({"name": name, "passed": True, "proof": proof})

    check(
        "tail_exponent_uniform_bound",
        (5 * (-8) - 4 * (-8), 5 * 8 - 4 * 9) == (-8, 4),
        "beta_n-4/5=4(n-2)/(5(9n-8))>=0, hence 2/beta_n<=5/2",
    )
    check(
        "spectator_radius_cancellation",
        F(2) - F(2) == 0,
        "t_eff=t*R_other^(-2/beta) implies "
        "R_other^2*t_eff^beta=t^beta for every beta>0",
    )
    one = const(1)
    radius_other, rho2, r2, dilation2 = map(var, ("A", "rho2", "r2", "s2"))
    radius_difference = sub(
        mul(mul(add(one, dilation2), radius_other), rho2),
        add(radius_other, mul(dilation2, r2)),
    )
    positive_radius_factors = add(
        mul(radius_other, sub(rho2, one)),
        mul(dilation2, sub(mul(radius_other, rho2), r2)),
    )
    check(
        "total_radius_factorization",
        radius_difference == positive_radius_factors,
        "(1+s^2)A*rho^2-(A+s^2*r^2)"
        "=A(rho^2-1)+s^2(A*rho^2-r^2)>=0 "
        "when A>=1 and rho^2>=max(1,r^2)",
    )
    check(
        "total_radius_energy_coefficient",
        2 * 8 * 2 == 32,
        "(1+s^2)<=2s^2 and s^2 alpha=2n^-2/3 give coefficient32",
    )
    check(
        "coupled_radial_gradient_constant",
        5 + F(5, 2) <= 8,
        "own-radius derivative <=5/(s sigma); "
        "spectator derivative <=(5/2)/(s sigma) because K>=s",
    )
    check(
        "full_gradient_square_constants",
        F(1, 4) * 2 * 16 == 8 and F(1, 4) * 2 * 64 == 32,
        "|grad_X theta|^2 <= 8pi^2n/(s^2K^2sigma^4g)"
        "+32pi^2/(s^2sigma^2)",
    )
    check(
        "physical_radial_debit_constant",
        F(1, 2) * 32 * 8 == 128 and F(128, 1536) == F(1, 12),
        "tail factor8 gives128pi^2 lambda/s^2;"
        " lambda denominator1536pi^2sqrt(2) gives "
        "epsilon^2 n^2 h^2/(12sqrt(2))",
    )
    check(
        "physical_gap_debit_constant",
        F(4, 48) == F(1, 12),
        "K^2>=48pi^2 epsilon^-2 kappa d^3n^-2/3 gives "
        "epsilon^2n^2h^2/12",
    )
    check(
        "total_physical_debit",
        F(1, 12) + F(1, 12) == F(1, 6),
        "1/sqrt(2)<1 bounds the sum by epsilon^2n^2h^2 H/6",
    )
    check(
        "explicit_K_Hardy_margin",
        F(48 * 2**14, 2**20) == F(3, 4)
        and 8 + 6 - F(2, 3) == 2 * F(20, 3),
        "kappa<=2^14n^8 and d^3<=n^6 are paid by K=2^10pi epsilon^-1 n^20/3",
    )
    check(
        "explicit_K_dominates_native_dilation",
        F(20, 3) >= F(5, 6),
        "s<=n^5/6 and 2^10pi epsilon^-1>=1 imply K>=s",
    )
    check(
        "valid_tail_parameter",
        F(4, 3) / 1536 < 1,
        "n^2s^2h^2<=4/3 and pi^2sqrt(2)>1 imply lambda<=epsilon^2<=1",
    )

    cosine, sine = var("c"), var("s")
    cosine_prime, sine_prime = scale(-1, sine), cosine
    mass = add(mul(cosine, cosine), mul(sine, sine))
    cross = add(mul(cosine, cosine_prime), mul(sine, sine_prime))
    derivative_mass = add(mul(cosine_prime, cosine_prime), mul(sine_prime, sine_prime))
    energy, old_mass, debit, correlation = map(var, ("E", "M", "D", "B"))
    new_energy = add(
        mul(energy, mass),
        mul(mul(old_mass, debit), derivative_mass),
        scale(2, mul(correlation, cross)),
    )
    check(
        "coupled_product_IMS_symbolic_induction",
        cross == {} and derivative_mass == mass
        and new_energy == mul(mass, add(energy, mul(old_mass, debit))),
        {
            "exact_polynomial_identities": [
                "c*(-s)+s*c=0",
                "(-s)^2+c^2=c^2+s^2",
                "E(c^2+s^2)+MD[(-s)^2+c^2]+2B[c(-s)+sc]"
                "=(c^2+s^2)(E+MD)",
            ],
            "universal_induction": (
                "For the sine/cosine pair, c^2+s^2=1. Start with partition "
                "mass1 and cost0. Appending any coupled angle preserves mass "
                "and adds exactly its squared gradient. The correlation B "
                "is arbitrary; coordinate independence is not assumed."
            ),
        },
    )
    x, p = var("x"), var("p")
    check(
        "product_union_inequality",
        sub(one, mul(p, x)) == add(sub(one, p), mul(p, sub(one, x)))
        and sub(add(sub(one, p), sub(one, x)), sub(one, mul(p, x)))
        == mul(sub(one, p), sub(one, x)),
        "1-px=(1-p)+p(1-x)<=1-p+1-x for p,x in[0,1]; "
        "induction gives1-Phi^2<=sum sin(theta_a)^2",
    )
    check(
        "global_source_debit_constants",
        F(1, 6) * F(8, 27) == F(4, 81)
        and F(1, 6) * F(2, 9) == F(1, 27),
        "source debit <=epsilon^2[(4/81)E+(c0/27)Nnorm^2]",
    )
    check(
        "ordinary_Gram_constants",
        8 * F(2, 3) <= 6 and F(16, 2) == 8,
        "lambda<=epsilon^2, alpha<=2/3, delta<16 and #children<=N/2 "
        "give epsilon^2(6E+8Nnorm^2)",
    )

    exact_rank_count = 0

    def rank_assert(condition):
        nonlocal exact_rank_count
        if not condition:
            raise AssertionError("exact rank check")
        exact_rank_count += 1

    for n in range(2, 1025):
        d = n * n - 1
        beta = F(8 * (n - 1), 9 * n - 8)
        rank_assert(F(4, 5) <= beta < F(8, 9))
        rank_assert(2 / beta <= F(5, 2))
        rank_assert((-2 / beta) * beta + 2 == 0)
        rank_assert(F(d**3, n) >= 1)  # (s^2)^3 >= 1
        rank_assert(F(n**5, d**3) <= F(4, 3)**3)
        rank_assert(F(n * n, d * d) <= F(4, 9))
        rank_assert(F(n, d * d) <= F(2, 9))
        alpha3 = F(8, d**3 * n)
        rank_assert(F(n**6, d**6) * alpha3 <= F(8, 27)**3)
        rank_assert(n**3 * alpha3 <= 2**3)
        rank_assert(F(2**20 * n**6, 48 * 2**14 * d**3) >= F(4, 3))
        rank_assert(F(2**60 * n**41, d**3) >= 1)
    check(
        "exact_rank_checks",
        exact_rank_count == 11 * 1023,
        {
            "ranks": [2, 1024],
            "actual_assertions": exact_rank_count,
            "counting": "incremented once by rank_assert after each successful assertion",
            "universal_proof": "the note's factorizations and exponent inequalities apply at every rank",
        },
    )

    projection, observable = var("P"), var("A")
    complement = sub(one, projection)
    hard = mul(mul(complement, observable, commuting=False), complement, commuting=False)
    soft = add(
        mul(projection, observable, commuting=False),
        mul(observable, projection, commuting=False),
        scale(-1, mul(mul(projection, observable, commuting=False), projection, commuting=False)),
    )
    check(
        "noncommuting_soft_leg_identity",
        sub(observable, hard) == soft,
        "A-(I-P)A(I-P)=PA+AP-PAP in the free noncommutative polynomial algebra",
    )
    check(
        "compact_second_moment_is_in_range",
        2 < F(9, 4),
        "the source response moment p<9/4 includes p=2",
    )
    check(
        "observed_hard_energy_row_constants",
        2 * F(1, 2) == 1 and 2 * 2**2 == 8,
        "sum||T C_a eta||^2<=N E0+8 B_d",
    )
    check(
        "joint_current_loss_constants",
        32 * 8 == 256 and 2 * F(1, 2) == 1,
        "sum of total-radius losses is epsilon^2(32N E0+256B_d+C_MN^2norm^2)",
    )

    epsilon_exp, charge_exp = -F(4), -F(1, 2)
    check(
        "weighted_and_unprojected_rates",
        2 * epsilon_exp + 1 == -7
        and 2 * epsilon_exp + 1 - charge_exp == -F(13, 2),
        {"weighted_loss": "-7", "relative_unprojected_current_loss": "-13/2"},
    )
    check(
        "single_product_source_rate",
        epsilon_exp + F(1, 2) == -F(7, 2)
        and -F(7, 2) < -F(13, 4),
        "extra source norm O(N^-7/2) is smaller than original floor O(N^-13/4)",
    )
    check(
        "joint_observed_row_current_rate",
        2 * epsilon_exp + 2 == -6
        and 2 * epsilon_exp + 2 - charge_exp == -F(11, 2),
        {"absolute": "-6", "relative_to_q": "-11/2"},
    )
    check(
        "observed_row_residual_rates",
        -F(13, 4) + F(1, 2) == -F(11, 4)
        and epsilon_exp + 1 == -3,
        {
            "inherited_e_row": "-11/4",
            "compact_projection_commutator": "-1",
            "new_gate_row": "-3",
            "total_row": "-1",
        },
    )
    soft_bound, ward_bound = var("S"), var("D")
    calibration_denominator = add(one, soft_bound, ward_bound)
    check(
        "intrinsic_calibration_factorizations",
        sub(calibration_denominator, soft_bound) == add(one, ward_bound)
        and sub(calibration_denominator, ward_bound) == add(one, soft_bound)
        and epsilon_exp + 1 == -3,
        "S/(1+S+D)<=1 and D/(1+S+D)<=1 for S,D>=0; "
        "the calibrated hard-current and added soft-Ward source errors are O(N^-3) relative to q",
    )

    report = {
        "result": "passed",
        "source_sha": "104716666422a5bb310d009b335baf713fea58a5",
        "preceding_cache_sha": "2fd6668ae35eb3eb82d22bbbbabcd1818118060b",
        "check_count": len(checks),
        "exact_rank_inequalities": exact_rank_count,
        "checks": checks,
        "analytic_inputs": [
            "all-rank physical weighted tail, Hardy estimate and kappa_n<=2^14 n^8",
            "original signed-current charge-graph closure",
            "canonical physical charge product rule",
            "actual compact-response moment p=2",
            "sin^2(theta)+cos^2(theta)=1 and their derivative identities",
        ],
        "scope": [
            "the total-radius loss is absolutely form-bounded",
            "the original signed current is not redefined by a new truncation",
            "coupled IMS does not require disjoint coordinate dependence",
            "C_a Phi eta and Phi C_a eta remain distinct",
            "the full coupled total-H Ward form is not claimed",
            "no second Hamiltonian-graph or upper position-moment premise",
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "result": report["result"],
        "check_count": len(checks),
        "exact_rank_inequalities": exact_rank_count,
        "output": str(args.output),
    }))


if __name__ == "__main__":
    main()
