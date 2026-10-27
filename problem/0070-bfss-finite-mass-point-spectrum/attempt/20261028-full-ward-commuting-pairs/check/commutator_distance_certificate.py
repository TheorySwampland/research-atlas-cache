#!/usr/bin/env python3
"""Exact arithmetic checks for the spectral-bin commuting approximation.

The finite matrix cases verify the construction and integrated shift formula;
the universal theorem is proved in work/algebraic-commutator-observation.md.
No floating-point eigenvalue or random sample is used.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from pathlib import Path


def main() -> None:
    checks: list[dict] = []
    assertion_count = 0

    def require(condition: bool, label: str) -> None:
        nonlocal assertion_count
        if not condition:
            raise AssertionError(label)
        assertion_count += 1

    def record(name: str, detail: str) -> None:
        checks.append({"name": name, "status": "passed", "detail": detail})

    # The minimum after Delta=(2bc)^(1/3)u follows by multiplying by u.
    def multiply(a: list[F], b: list[F]) -> list[F]:
        out = [F(0)] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                out[i + j] += x * y
        return out

    require(multiply([F(1), F(-2), F(1)], [F(2), F(1)])
            == [F(2), F(-3), F(0), F(1)],
            "u^3 - 3u + 2 = (u-1)^2(u+2)")
    record("optimal_width_identity",
           "Exact polynomial identity for u^2+2/u>=3 at every positive u.")

    require(F(3) ** 3 / (F(2) ** 4 * 2) == F(27, 32),
            "cubed pair constant and disjoint-pair radius budget")
    require(F(27, 32) < 1, "strict tube containment")
    record("dimension_free_distance_constant",
           "The squared cubed-distance coefficient is exactly 27/32<1.")

    require(F(1, 2) + F(1, 3) == F(5, 6), "physical commutator exponent")
    require(2 * F(5, 6) == F(5, 3), "squared physical conversion exponent")
    record("physical_native_normalization",
           "sqrt(n)/s_n^2=n^(5/6)/(n^2-1), with s_n^2=(n^2-1)n^(-1/3).")

    radius = F(9, 5)
    inner_1, inner_4 = F(1, 2**49), F(1, 4000)
    require(inner_1**3 / radius == F(5, 9 * 2**147),
            "one-pair inner commutator threshold")
    require(inner_4**3 / (2 * radius) == F(1, 230400000000),
            "four-pair inner commutator threshold")
    require(F(37, 2) - F(103, 8) == F(45, 8),
            "one-pair inner observation exponent")
    require(F(33, 2) - F(103, 8) == F(29, 8),
            "four-pair inner observation exponent")
    require(F(3, 2) - 4 * 5 == F(-37, 2),
            "one-pair parent low-current exponent")
    require(F(3, 2) - 4 == F(-5, 2),
            "four-pair parent low-current exponent")
    record("certified_width_and_source_calibration",
           "Checks both inner thresholds, observer subtraction and parent exponents.")

    def matrix_norm_squared(matrix: list[list[F]]) -> F:
        n = len(matrix)
        return sum((entry * entry for row in matrix for entry in row), F(0)) / n

    cases = 0
    shift_intervals = 0
    matrix_assertions_start = assertion_count
    widths = [F(1, 7), F(1, 2), F(1), F(3, 2), F(4)]
    for n in range(2, 13):
        raw_spectra = [
            [F(i, 3) for i in range(n)],
            [F(i // 2, 2) for i in range(n)],
            [F((i * i + 3 * i) % 13, 5) for i in range(n)],
        ]
        matrix = [[F(((i + 1) * (j + 1) + (i + j)**2) % 11 - 5, n + 3)
                   for j in range(n)] for i in range(n)]
        trace_mean = sum((matrix[i][i] for i in range(n)), F(0)) / n
        for i in range(n):
            matrix[i][i] -= trace_mean
        norm_b = matrix_norm_squared(matrix)
        require(sum((matrix[i][i] for i in range(n)), F(0)) == 0,
                "input B traceless")
        require(all(matrix[i][j] == matrix[j][i] for i in range(n) for j in range(n)),
                "input B symmetric")
        for raw in raw_spectra:
            mean = sum(raw, F(0)) / n
            spectrum = [x - mean for x in raw]
            norm_a = sum((x * x for x in spectrum), F(0)) / n
            commutator_squared = sum(
                ((spectrum[i] - spectrum[j])**2 * matrix[i][j]**2
                 for i in range(n) for j in range(n)), F(0)) / n
            for width in widths:
                endpoints = sorted({F(0), width, *(x % width for x in spectrum)})
                integrated_b_error = F(0)
                errors: list[tuple[F, F]] = []
                for left, right in zip(endpoints, endpoints[1:]):
                    if right == left:
                        continue
                    shift_intervals += 1
                    shift = (left + right) / 2
                    blocks = [(x - shift) // width for x in spectrum]
                    block_values: dict[int, list[F]] = {}
                    for block, x in zip(blocks, spectrum):
                        block_values.setdefault(block, []).append(x)
                    means = {block: sum(values, F(0)) / len(values)
                             for block, values in block_values.items()}
                    approx_a = [means[block] for block in blocks]
                    approx_b = [[matrix[i][j] if blocks[i] == blocks[j] else F(0)
                                 for j in range(n)] for i in range(n)]
                    a_error = sum(((x - z)**2 for x, z in zip(spectrum, approx_a)), F(0)) / n
                    b_error = matrix_norm_squared([
                        [matrix[i][j] - approx_b[i][j] for j in range(n)]
                        for i in range(n)])
                    norm_approx_a = sum((x * x for x in approx_a), F(0)) / n
                    norm_approx_b = matrix_norm_squared(approx_b)
                    require(sum(approx_a, F(0)) == 0, "block-average trace")
                    require(sum((approx_b[i][i] for i in range(n)), F(0)) == 0,
                            "pinching trace")
                    require(all((approx_a[i] - approx_a[j]) * approx_b[i][j] == 0
                                for i in range(n) for j in range(n)),
                            "approximants commute exactly")
                    require(norm_approx_a + a_error == norm_a,
                            "orthogonal projection identity for A")
                    require(norm_approx_b + b_error == norm_b,
                            "orthogonal projection identity for B")
                    require(a_error <= width**2 / 4, "spectral-bin midpoint error")
                    integrated_b_error += (right - left) / width * b_error
                    errors.append((a_error, b_error))
                separation_formula = sum(
                    (matrix[i][j]**2 * min(F(1), abs(spectrum[i] - spectrum[j]) / width)
                     for i in range(n) for j in range(n)), F(0)) / n
                require(integrated_b_error == separation_formula,
                        "exact integrated separation probability")
                require((width * integrated_b_error)**2 <= commutator_squared * norm_b,
                        "weighted Cauchy commutator bound")
                require(min(b for _, b in errors) <= integrated_b_error,
                        "existence of a shift no worse than the mean")
                require(min(a + b for a, b in errors)
                        <= width**2 / 4 + integrated_b_error,
                        "total approximation error for an actual shift")
                cases += 1
    require(cases == 165, "all intended rational matrix cases were executed")
    require(shift_intervals > cases, "nontrivial exact shift integration executed")
    record("rational_spectral_bin_construction",
           f"{cases} matrix/width cases, {shift_intervals} exact shift intervals; "
           f"{assertion_count - matrix_assertions_start} successful assertions.")

    # A zero spatial coordinate does not force all commutators to vanish.
    pauli_a = [[F(1, 2), F(0)], [F(0), F(-1, 2)]]
    pauli_b = [[F(0), F(1, 2)], [F(1, 2), F(0)]]
    comm = [[sum((pauli_a[i][l] * pauli_b[l][j]
                  - pauli_b[i][l] * pauli_a[l][j] for l in range(2)), F(0))
             for j in range(2)] for i in range(2)]
    comm_hs_squared = sum((x*x for row in comm for x in row), F(0))
    radius_squared = 2 * (matrix_norm_squared(pauli_a) + matrix_norm_squared(pauli_b))
    require(radius_squared == 1, "positive-potential example within the native ball")
    require(comm_hs_squared == F(1, 2), "remaining pair has positive commutator")
    record("paired_condition_is_not_total_potential_smallness",
           "A zero first spatial direction coexists with a nonzero Pauli commutator.")

    report = {
        "status": "passed",
        "arithmetic": "fractions.Fraction; no floating-point operations",
        "check_count": len(checks),
        "successful_assertions": assertion_count,
        "matrix_cases": cases,
        "shift_intervals": shift_intervals,
        "checks": checks,
        "scope": "Exact certificates for work/algebraic-commutator-observation.md; "
                 "finite matrix tests do not replace the universal analytic proof.",
    }
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in
                      ["status", "check_count", "successful_assertions", "matrix_cases", "shift_intervals"]}))


if __name__ == "__main__":
    main()
