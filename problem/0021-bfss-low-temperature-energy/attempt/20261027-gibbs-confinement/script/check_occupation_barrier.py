#!/usr/bin/env python3
"""Finite-dimensional calibrations for the occupation barrier.

Run with the environment's NumPy:
    uv run --no-project --offline python script/check_occupation_barrier.py

No BFSS spectrum is simulated. These tests check algebraic normalizations,
finite-band recurrence, and noncommuting compression/entropy identities.
They do not certify the analytic proofs or their inherited heat bounds.
"""
from __future__ import annotations

import json
from fractions import Fraction
from math import log

import numpy as np


def majorana(mode_count: int) -> list[np.ndarray]:
    """Return gamma=sqrt(2)*psi, with {gamma_i,gamma_j}=2 delta_ij."""
    size = 1 << mode_count
    result: list[np.ndarray] = []
    for mode in range(mode_count):
        gx = np.zeros((size, size), dtype=complex)
        gy = np.zeros_like(gx)
        for col in range(size):
            occupied = (col >> mode) & 1
            sign = -1 if (col & ((1 << mode) - 1)).bit_count() % 2 else 1
            row = col ^ (1 << mode)
            gx[row, col] = sign
            gy[row, col] = (1j if not occupied else -1j) * sign
        result.extend((gx, gy))
    return result


def norm_squared(matrix: np.ndarray) -> float:
    if not matrix.size:
        return 0.0
    return float(np.linalg.eigvalsh(matrix.conj().T @ matrix)[-1].real)


def car_calibration() -> dict:
    rng = np.random.default_rng(20261028)
    checks = 0
    max_ratio = 0.0
    max_band_residual = 0.0
    max_full_norm_ratio = 0.0
    for deleted, retained in ((2, 1), (3, 1), (4, 2)):
        modes = deleted + retained
        gamma = majorana(modes)
        size = 1 << modes
        product = {(i, j): gamma[i] @ gamma[j]
                   for i in range(2 * modes) for j in range(i + 1, 2 * modes)}
        count = np.array([(x & ((1 << deleted) - 1)).bit_count()
                          for x in range(size)])
        for _ in range(8):
            real = rng.integers(-3, 4, size=(2 * modes, 2 * modes))
            h = 1j * (np.triu(real, 1) - np.triu(real, 1).T)
            # BFSS has zero same-color matrix entries. This also ensures
            # zero scalar vacuum energy in the selected species.
            for a in range(deleted):
                h[2 * a, 2 * a + 1] = 0
                h[2 * a + 1, 2 * a] = 0
            full = np.zeros((size, size), dtype=complex)
            delta = np.zeros_like(full)
            for (i, j), gij in product.items():
                term = 0.5 * h[i, j] * gij
                full += term
                if i < 2 * deleted:
                    delta += term
            dd = float(np.sum(np.abs(h[:2 * deleted, :2 * deleted]) ** 2))
            dr = float(np.sum(np.abs(h[:2 * deleted, 2 * deleted:]) ** 2))
            row_budget = dd + dr
            assert row_budget > 0
            for holes in (False, True):
                q = deleted - count if holes else count
                for k in range(deleted + 1):
                    columns = np.flatnonzero(q <= k)
                    value = norm_squared(delta[:, columns])
                    bound = 8 * (k + 2) * row_budget
                    assert value <= bound + 1e-9
                    max_ratio = max(max_ratio, value / bound)
                    outside = np.flatnonzero(q > k + 2)
                    residue = delta[np.ix_(columns, outside)]
                    residual = float(np.max(np.abs(residue), initial=0))
                    assert residual < 1e-12
                    max_band_residual = max(max_band_residual, residual)
                    checks += 1
                edge = np.flatnonzero(q == 0)
                assert np.max(np.abs(delta[np.ix_(edge, edge)])) < 1e-12
            full_bound = (2 * modes / 16) * float(np.sum(np.abs(h) ** 2))
            ratio = norm_squared(full) / full_bound
            assert ratio <= 1 + 1e-12
            max_full_norm_ratio = max(max_full_norm_ratio, ratio)
    return {
        "coefficient_matrices": 24,
        "particle_and_hole_projection_checks": checks,
        "maximum_delta_norm_squared_over_bound": max_ratio,
        "maximum_bandwidth_residual": max_band_residual,
        "maximum_full_Clifford_norm_squared_over_bound": max_full_norm_ratio,
        "scope": "Imaginary-skew toy one-particle matrices; not BFSS rank data.",
    }


def recurrence_calibration() -> dict:
    exact_checks = 0
    for k_cap in range(1, 31):
        r_scale = 4096 * k_cap
        for k in range(k_cap + 1):
            bound = Fraction(1)
            for j in range(k_cap):
                factor = Fraction(256 * (k + 2 * j + 2), r_scale)
                assert factor <= Fraction(3, 16)
                bound *= factor
            assert bound <= Fraction(1, 4 ** k_cap)
            exact_checks += 1

    eigen_checks = 0
    maximum_resolvent_ratio = 0.0
    for size in (32, 48, 64):
        off = np.diag(np.sqrt(np.arange(1, size)), 1)
        delta = off + off.T
        gap = norm_squared(delta) ** 0.5 + 1.0
        hamiltonian = gap * np.eye(size) + delta
        energy, vector = np.linalg.eigh(hamiltonian)
        assert energy[0] > 0
        for col, e in enumerate(energy):
            if e > gap / 2:
                continue
            cumulative = np.cumsum(np.abs(vector[:, col]) ** 2)
            for k in range(size - 2):
                # ||Delta P_k|| <= 2 sqrt(k+1), G=gap*I.
                rhs = 16 * (k + 2) / gap ** 2 * cumulative[k + 2]
                assert cumulative[k] <= rhs + 1e-13
                if rhs > 1e-14:
                    maximum_resolvent_ratio = max(
                        maximum_resolvent_ratio, float(cumulative[k] / rhs))
                eigen_checks += 1
    return {
        "exact_rational_product_checks": exact_checks,
        "positive_Jacobi_eigenvector_recurrence_checks": eigen_checks,
        "maximum_resolvent_ratio_above_roundoff": maximum_resolvent_ratio,
        "scope": "Exact constant bookkeeping and a positive graded Jacobi toy Hamiltonian.",
    }


def entropy_calibration() -> dict:
    rng = np.random.default_rng(271028)
    checks = 0
    maximum_relative_entropy_residual = 0.0
    minimum_variational_margin = float("inf")
    for size in (4, 6, 8):
        for _ in range(5):
            raw = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
            h = raw.conj().T @ raw / size
            e, v = np.linalg.eigh(h)
            cut = size // 3
            q = np.diag(np.r_[np.zeros(cut), np.ones(size - cut)])
            p_projection = np.eye(size) - q
            ec, vc = np.linalg.eigh(h[cut:, cut:])
            for beta in (0.25, 1.0, 3.0):
                weight = np.exp(-beta * e)
                z = float(weight.sum())
                rho = (v * (weight / z)) @ v.conj().T
                wc = np.exp(-beta * ec)
                zc = float(wc.sum())
                rc = np.zeros_like(rho)
                rc[cut:, cut:] = (vc * (wc / zc)) @ vc.conj().T
                p = float(np.trace(rho @ p_projection).real)
                dephased = p_projection @ rho @ p_projection + q @ rho @ q
                pinching_cost = float(np.trace((dephased - rho) @ h).real)
                binary_entropy = -p * log(p) - (1 - p) * log(1 - p)
                pressure_gap = log(z / zc)
                bound = (binary_entropy + beta * abs(pinching_cost)) / (1 - p)
                assert pressure_gap >= -1e-12
                assert pressure_gap <= bound + 1e-11
                minimum_variational_margin = min(minimum_variational_margin,
                                                  bound - pressure_gap)
                relative_entropy = (float(np.dot(wc / zc, np.log(wc / zc)))
                                    + beta * float(np.trace(rc @ h).real) + log(z))
                residual = abs(relative_entropy - pressure_gap)
                assert residual < 1e-11
                maximum_relative_entropy_residual = max(maximum_relative_entropy_residual,
                                                         residual)
                trace_distance = float(np.abs(np.linalg.eigvalsh(rc - rho)).sum())
                assert trace_distance ** 2 <= 2 * pressure_gap + 1e-10
                checks += 1
    return {
        "noncommuting_compression_cases": checks,
        "maximum_relative_entropy_identity_residual": maximum_relative_entropy_residual,
        "minimum_variational_upper_bound_margin": minimum_variational_margin,
        "scope": "Finite positive matrix Gibbs states; no interacting BFSS approximation.",
    }


def main() -> None:
    result = {
        "status": "pass",
        "numpy_version": np.__version__,
        "scope": "Algebraic/model calibration only; not proof certification or coefficient evidence.",
        "CAR": car_calibration(),
        "recurrence": recurrence_calibration(),
        "compression": entropy_calibration(),
    }
    result["total_checks"] = (
        result["CAR"]["particle_and_hole_projection_checks"]
        + result["CAR"]["coefficient_matrices"]
        + result["recurrence"]["exact_rational_product_checks"]
        + result["recurrence"]["positive_Jacobi_eigenvector_recurrence_checks"]
        + result["compression"]["noncommuting_compression_cases"]
    )
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
