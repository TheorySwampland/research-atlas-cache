#!/usr/bin/env python3
"""Reproducible normalization checks for the confinement proof.

Run: uv run --no-project --offline python script/check_confinement.py

These are exact-rational constant checks and solvable-oscillator calibration.
They do not simulate BFSS or certify the adopted global heat theorem.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction as Q


def log_sinh(x: float) -> float:
    assert x > 0
    return x - math.log(2.0) + math.log(-math.expm1(-2.0 * x))


def rational_check() -> dict:
    beta_grid = [Q(1, 1000), Q(1, 20), Q(1, 2), Q(1), Q(3),
                 Q(16, 3), Q(10), Q(100)]
    mass_grid = [Q(1, 10**6), Q(1, 100), Q(1, 10), Q(1, 2), Q(1)]
    count = 0
    max_ratio = Q(0)
    for beta in beta_grid:
        for mass in mass_grid:
            for reserve, divisor in [(2, 16), (4, 32)]:
                a = min(Q(1), 3 * beta / divisor)
                theta = a * mass / 2
                delta = 4 * theta / ((1 - theta * theta) * mass)
                assert 0 < theta <= Q(1, 2)
                assert delta <= beta / reserve
                max_ratio = max(max_ratio, delta * reserve / beta)
                count += 1
    return {
        "cases": count,
        "arithmetic": "fractions.Fraction, exact",
        "maximum_fraction_of_allowed_temperature_loss": str(max_ratio),
    }


def oscillator_check() -> dict:
    # H0 = -Delta/(2N) + N*w^2*r^2/2 - D*w/2 >= 0.
    # Hm adds N*m^2*r^2/2, so its frequency is Omega=hypot(w,m).
    # This includes a negative scalar potential while H0 stays nonnegative.
    beta_grid = [0.05, 0.1, 0.5, 1.0, 3.0, 16.0 / 3.0, 10.0, 30.0]
    mass_grid = [1e-4, 0.01, 0.1, 0.5, 1.0]
    omega_grid = [0.0, 0.2, 1.0, 5.0]
    rank_grid = [2, 3, 8, 32]
    ground_count = thermal_count = 0
    min_ground_slack = math.inf
    min_thermal_slack = math.inf
    for rank in rank_grid:
        dim = 9 * (rank * rank - 1)
        for mass in mass_grid:
            for omega in omega_grid:
                total_frequency = math.hypot(omega, mass)
                # Rationalized difference avoids cancellation for small mass.
                frequency_shift = mass * mass / (total_frequency + omega)
                ground_energy = dim * frequency_shift / 2
                for theta in [0.01, 0.1, 0.5, 0.9]:
                    lhs = -dim * math.log1p(-theta * mass / total_frequency) / 2
                    delta = 4 * theta / ((1 - theta * theta) * mass)
                    rhs = math.log(2.0) + delta * ground_energy
                    slack = rhs - lhs
                    assert slack >= -1e-10 * (1 + abs(rhs))
                    min_ground_slack = min(min_ground_slack, slack)
                    ground_count += 1
                for beta in beta_grid:
                    a = min(1.0, 3 * beta / 16)
                    theta = a * mass / 2
                    delta = 4 * theta / ((1 - theta * theta) * mass)
                    z = (theta * mass / total_frequency) / math.tanh(
                        beta * total_frequency / 2
                    )
                    assert 0 < z < 1
                    log_moment = -dim * math.log1p(-z) / 2
                    log_ratio = dim * (
                        log_sinh(beta * total_frequency / 2)
                        - log_sinh((beta - delta) * total_frequency / 2)
                        - delta * omega / 2
                    )
                    slack = math.log(2.0) + log_ratio - log_moment
                    assert slack >= -1e-10 * (1 + abs(log_ratio))
                    min_thermal_slack = min(min_thermal_slack, slack)
                    thermal_count += 1
    return {
        "model": "D-dimensional oscillator with nonnegative shifted H0",
        "ground_state_cases": ground_count,
        "exact_thermal_trace_cases": thermal_count,
        "minimum_logarithmic_ground_bound_slack": min_ground_slack,
        "minimum_logarithmic_thermal_bound_slack": min_thermal_slack,
        "role": "factor, mass scaling, and negative-potential calibration only",
    }


def gaussian_kernel_check() -> dict:
    # For the frequency-one Gaussian at rank M,
    # 2M|X|^2 ~ chi-square_{9(M^2-1)}.
    # The cutoff starts at |X|^2=9M, i.e. chi-square threshold 18M^2.
    asymptotic_rate = 4.5 * (1 - math.log(2.0))
    result = []
    for rank in [3, 4, 8, 16, 32, 64, 128]:
        dim = 9 * (rank * rank - 1)
        threshold = 18 * rank * rank
        rate = (threshold - dim - dim * math.log(threshold / dim)) / 2
        assert rate / (rank * rank) >= asymptotic_rate - 1e-12
        result.append({"rank": rank, "chernoff_rate_per_rank_squared": rate / rank**2})
    return {"cases": len(result), "limiting_rate": asymptotic_rate, "sample": result}


def mass_window_check() -> dict:
    # Check only dimensionless exponent accounting. K is an arbitrary adopted
    # nonnegative heat constant, not a computed BFSS heat constant.
    cases = 0
    for rank in [2, 3, 8, 32]:
        for eta in [Q(0), Q(1, 100), Q(1), Q(5)]:
            for margin in [Q(1, 10), Q(1), Q(10)]:
                K = Q(7, 3)
                # a*R^2/8 = K + 9*eta + 2*c.
                radius_cost = K + 9 * eta + 2 * margin
                # Worst mass in the finite-rank window: log(1/m)=eta*N.
                exponent_without_log2 = rank**2 * (K - radius_cost)
                exponent_without_log2 += 9 * (rank - 1) * eta * rank
                assert exponent_without_log2 <= -2 * margin * rank**2
                # Polynomial U tail at U=R^2/2 with epsilon=1/2.
                polynomial_exponent = K + 9 * eta - 2 * radius_cost
                assert polynomial_exponent <= -4 * margin
                cases += 1
    return {"cases": cases, "arithmetic": "fractions.Fraction, exact"}


def main() -> None:
    result = {
        "status": "pass",
        "scope": (
            "Exact-rational constants and solvable-model calibration; "
            "not BFSS numerical evidence, proof certification, or a planar-limit computation."
        ),
        "temperature_loss": rational_check(),
        "oscillator": oscillator_check(),
        "interior_kernel_gaussian": gaussian_kernel_check(),
        "mass_window": mass_window_check(),
    }
    result["total_cases"] = (
        result["temperature_loss"]["cases"]
        + result["oscillator"]["ground_state_cases"]
        + result["oscillator"]["exact_thermal_trace_cases"]
        + result["interior_kernel_gaussian"]["cases"]
        + result["mass_window"]["cases"]
    )
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
