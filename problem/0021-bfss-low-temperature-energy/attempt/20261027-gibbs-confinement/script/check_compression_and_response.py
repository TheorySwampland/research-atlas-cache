#!/usr/bin/env python3
"""Independent small-Fock and oscillator normalization calibrations.

Run: uv run --no-project --offline python script/check_compression_and_response.py

Only Python's standard library is used. These checks do not simulate BFSS,
certify infinite-dimensional proofs, or test the claimed low-temperature law.
"""

from __future__ import annotations

import itertools
import json
import random
from decimal import Decimal as D, localcontext


def zero(n: int) -> list[list[complex]]:
    return [[0j for _ in range(n)] for _ in range(n)]


def product(a: list[list[complex]], b: list[list[complex]]) -> list[list[complex]]:
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n))
             for j in range(n)] for i in range(n)]


def majoranas(modes: int) -> list[list[list[complex]]]:
    # gamma = sqrt(2) psi, so {gamma_i,gamma_j}=2 delta_ij.
    # Entries are exactly representable 0,+/-1,+/-i.
    size = 1 << modes
    result = []
    for mode in range(modes):
        gx, gy = zero(size), zero(size)
        for col in range(size):
            occupied = (col >> mode) & 1
            sign = -1 if (col & ((1 << mode) - 1)).bit_count() % 2 else 1
            row = col ^ (1 << mode)
            gx[row][col] = sign
            gy[row][col] = (1j if not occupied else -1j) * sign
        result.extend([gx, gy])
    return result


def gram(columns: list[list[complex]]) -> list[list[complex]]:
    return [[sum(x.conjugate() * y for x, y in zip(a, b))
             for b in columns] for a in columns]


def determinant(a: list[list[complex]]) -> complex:
    # Sizes at most four; the division-free formula preserves dyadic exactness.
    total = 0j
    for perm in itertools.permutations(range(len(a))):
        inversions = sum(perm[i] > perm[j]
                         for i in range(len(a)) for j in range(i + 1, len(a)))
        term = complex(-1 if inversions % 2 else 1)
        for row, col in enumerate(perm):
            term *= a[row][col]
        total += term
    return total


def car_check() -> dict:
    rng = random.Random(20261028)
    gamma = majoranas(4)
    retained_gamma = majoranas(2)
    products = {(i, j): product(gamma[i], gamma[j])
                for i in range(8) for j in range(i + 1, 8)}
    cases = 0
    principal_minors = 0
    maximum_residual = 0.0
    for _ in range(20):
        h = zero(8)
        for i in range(8):
            for j in range(i + 1, 8):
                h[i][j] = 1j * rng.randint(-3, 3)
                h[j][i] = -h[i][j]
        fermion_operator = zero(16)
        # F = (1/2) psi^T h psi = (1/4) gamma^T h gamma.
        for (i, j), gij in products.items():
            for row in range(16):
                for col in range(16):
                    fermion_operator[row][col] += h[i][j] * gij[row][col] / 2
        dd = sum(abs(h[i][j]) ** 2 for i in range(4) for j in range(4))
        dr = sum(abs(h[i][j]) ** 2 for i in range(4) for j in range(4, 8))
        bound = dr / 2 + dd / 4
        for occupation, phase in [(0, 1j), (3, -1j)]:
            selected = [i for i in range(16) if i & 3 == occupation]
            outside = [i for i in range(16) if i & 3 != occupation]
            columns = [[fermion_operator[row][col] for row in outside]
                       for col in selected]
            actual = gram(columns)
            predicted = zero(4)
            for color in range(2):
                lu, lv = 2 * color, 2 * color + 1
                linear = zero(4)
                for retained in range(4):
                    coefficient = (h[lu][retained + 4]
                                   + phase * h[lv][retained + 4]) / 2
                    for row in range(4):
                        for col in range(4):
                            linear[row][col] += (
                                coefficient * retained_gamma[retained][row][col]
                            )
                term = gram([[linear[row][col] for row in range(4)]
                             for col in range(4)])
                for row in range(4):
                    for col in range(4):
                        predicted[row][col] += term[row][col]
            # Delta = U_phase^T h_DD U_phase; only one pair for two colors.
            delta01 = (h[0][2] + phase * h[0][3] + phase * h[1][2]
                       + phase * phase * h[1][3]) / 2
            pair_norm = abs(delta01) ** 2
            for row in range(4):
                predicted[row][row] += pair_norm
            residual = max(abs(actual[i][j] - predicted[i][j])
                           for i in range(4) for j in range(4))
            maximum_residual = max(maximum_residual, residual)
            assert residual < 1e-12
            margin = [[(bound if i == j else 0) - actual[i][j]
                       for j in range(4)] for i in range(4)]
            for count in range(1, 5):
                for subset in itertools.combinations(range(4), count):
                    minor = determinant([[margin[i][j] for j in subset]
                                         for i in subset])
                    assert abs(minor.imag) < 1e-12
                    assert minor.real >= -1e-9
                    principal_minors += 1
            cases += 1
    return {
        "cases": cases,
        "model": "four complex modes, two extreme and two retained, exact Fock matrices",
        "coefficient_ensemble": "20 deterministic imaginary-skew integer matrices",
        "maximum_CAR_channel_identity_residual": maximum_residual,
        "positive_semidefinite_principal_minors_checked": principal_minors,
        "role": "independent finite-Fock normalization of equation (9), not BFSS rank data",
    }


def oscillator_response_check() -> dict:
    with localcontext() as context:
        context.prec = 80
        cases = 0
        max_ratio = D(0)
        max_derivative_relative_error = D(0)

        def log_partition(beta: D, square_mass: D) -> D:
            z = beta * square_mass.sqrt() / 2
            return -((z.exp() - (-z).exp()).ln())

        for beta_text in [".01", ".1", "1", "10", "100"]:
            for mass_text in [".001", ".1", "1"]:
                beta, mass = D(beta_text), D(mass_text)
                exponential = (beta * mass).exp()
                coth = (exponential + 1) / (exponential - 1)
                csch_squared = coth * coth - 1
                measured_variance = coth * coth / (8 * mass * mass)
                duhamel = (coth / (8 * beta * mass ** 3)
                           + csch_squared / (16 * mass * mass))
                mean = coth / (4 * mass)
                contact = beta * mean / 6
                difference = measured_variance - duhamel
                assert 0 <= difference <= contact
                max_ratio = max(max_ratio, difference / contact)

                square_mass = mass * mass
                step = square_mass * D("1e-8")
                numerical_second = (
                    log_partition(beta, square_mass + step)
                    - 2 * log_partition(beta, square_mass)
                    + log_partition(beta, square_mass - step)
                ) / (step * step)
                relative_error = abs(numerical_second / (beta * beta * duhamel) - 1)
                assert relative_error < D("1e-12")
                max_derivative_relative_error = max(
                    max_derivative_relative_error, relative_error
                )
                cases += 1
        return {
            "cases": cases,
            "arithmetic": "decimal.Decimal, 80 digits",
            "model": "one scalar oscillator, W=x^2/2",
            "maximum_Harris_gap_over_contact": str(max_ratio),
            "maximum_mass_second_derivative_relative_error": str(
                max_derivative_relative_error
            ),
            "role": "ordinary versus Duhamel variance and radial contact normalization",
        }


def main() -> None:
    result = {
        "status": "pass",
        "scope": (
            "Finite-Fock CAR and solvable-oscillator response calibration; "
            "not interacting BFSS data, proof certification, or low-temperature evidence."
        ),
        "fermion_CAR": car_check(),
        "oscillator_response": oscillator_response_check(),
    }
    result["total_model_cases"] = (
        result["fermion_CAR"]["cases"] + result["oscillator_response"]["cases"]
    )
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
