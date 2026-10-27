#!/usr/bin/env python3
"""Calibrate the boson-number barrier; no BFSS thermal simulation.

Run with: uv run --no-project --offline python script/check_boson_barrier.py
Requires NumPy and SciPy. Output is deterministic apart from harmless
last-place variation in sparse eigensolvers. All tests are model/algebra
checks and do not replace the analytic proof.
"""
from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction as F

import numpy as np
import scipy
from scipy import sparse
from scipy.sparse.linalg import eigsh


def hermitian_basis(n: int) -> list[np.ndarray]:
    result: list[np.ndarray] = []
    for i in range(n):
        for j in range(i + 1, n):
            x = np.zeros((n, n), dtype=complex)
            x[i, j] = x[j, i] = 1 / math.sqrt(2)
            result.append(x)
            y = np.zeros_like(x)
            y[i, j], y[j, i] = -1j / math.sqrt(2), 1j / math.sqrt(2)
            result.append(y)
    for k in range(1, n):
        diag = np.zeros(n)
        diag[:k], diag[k] = 1, -k
        result.append(np.diag(diag / math.sqrt(k * (k + 1))).astype(complex))
    return result


def second_quantize(mat: np.ndarray, copies: int) -> sparse.csr_matrix:
    d = len(mat)
    modes, dimension = copies * d, 1 << (copies * d)
    rows, cols, data = [], [], []
    for s in range(dimension):
        for species in range(copies):
            for j in range(d):
                jj = species * d + j
                if not (s >> jj) & 1:
                    continue
                t = s ^ (1 << jj)
                sign0 = -1 if (s & ((1 << jj) - 1)).bit_count() % 2 else 1
                for i in range(d):
                    coefficient = mat[i, j]
                    ii = species * d + i
                    if abs(coefficient) < 1e-13 or (t >> ii) & 1:
                        continue
                    sign1 = -1 if (t & ((1 << ii) - 1)).bit_count() % 2 else 1
                    rows.append(t | (1 << ii))
                    cols.append(s)
                    data.append(coefficient * sign0 * sign1)
    return sparse.coo_matrix((data, (rows, cols)), shape=(dimension, dimension)).tocsr()


def casimir_check() -> dict:
    result, largest_error = [], 0.0
    for n, copies in [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1)]:
        basis = hermitian_basis(n)
        d = len(basis)
        adjoint = []
        for a in basis:
            # The commutator is a Hermitian one-particle adjoint generator.
            mat = np.array([[np.trace(b @ (a @ c - c @ a)) for c in basis]
                            for b in basis])
            adjoint.append(mat)
        one_particle = sum((a @ a for a in adjoint), np.zeros((d, d), complex))
        assert np.linalg.norm(one_particle - 2 * n * np.eye(d)) < 1e-11
        generators = [second_quantize(a, copies) for a in adjoint]
        dimension = 1 << (copies * d)
        casimir = sum((a @ a for a in generators), sparse.csr_matrix((dimension, dimension), dtype=complex))
        expected = copies * (copies + 1) * n * d / 3
        rng = np.random.default_rng(100 + 10 * n + copies)
        numerical = float(eigsh(casimir, k=1, which="LA", v0=rng.normal(size=dimension),
                               tol=1e-11, return_eigenvectors=False)[0])
        error = abs(numerical - expected)
        largest_error = max(largest_error, error)
        assert error < 1e-8
        result.append({"rank": n, "complex_adjoint_copies": copies,
                       "fock_dimension": dimension, "largest_Casimir": numerical,
                       "analytic_maximum": expected})
    return {"cases": result, "maximum_absolute_error": largest_error,
            "scope": "Exact adjoint exterior modules, not the interacting Hamiltonian."}


def compositions(total: int, dimension: int):
    if dimension == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for tail in compositions(total - first, dimension - 1):
                yield (first,) + tail


def oscillator_check() -> dict:
    cases, max_ratio = 0, 0.0
    for dimension in [2, 3, 4]:
        cutoff = 10
        states = [state for degree in range(cutoff + 1)
                  for state in compositions(degree, dimension)]
        index = {state: i for i, state in enumerate(states)}
        degree = np.array([sum(s) for s in states])
        annihilator = []
        for mode in range(dimension):
            row, col, data = [], [], []
            for j, state in enumerate(states):
                if state[mode]:
                    t = list(state)
                    t[mode] -= 1
                    row.append(index[tuple(t)])
                    col.append(j)
                    data.append(math.sqrt(state[mode]))
            annihilator.append(sparse.coo_matrix((data, (row, col)),
                                  shape=(len(states), len(states))).tocsr())
        pair = sum((a @ a for a in annihilator), sparse.csr_matrix((len(states), len(states))))
        position_squared = (pair + pair.T + sparse.diags(2 * degree + dimension, dtype=float)) / 2
        kinetic = (sparse.diags(2 * degree + dimension, dtype=float) - pair - pair.T) / 4
        for k in range(7):
            ix = np.flatnonzero(degree <= k)
            selected = pair[:, ix].toarray()
            norm2 = float(np.linalg.norm(selected, 2) ** 2)
            assert norm2 <= k * (k + dimension - 2) + 1e-10
            selected = pair.T[:, ix].toarray()
            assert np.linalg.norm(selected, 2) ** 2 <= (k + 2) * (k + dimension) + 1e-10
            lower = dimension / 4 - math.sqrt(k * (k + dimension - 2)) / 2
            assert np.linalg.eigvalsh(kinetic[ix][:, ix].toarray())[0] >= lower - 1e-10
            radius_norm = float(np.linalg.norm(position_squared[:, ix].toarray(), 2))
            bound = 2 * k + dimension + 1
            max_ratio = max(max_ratio, radius_norm / bound)
            assert radius_norm <= bound + 1e-10
            cases += 1
    return {"cutoff_cases": cases, "maximum_radius_norm_over_bound": max_ratio,
            "scope": "Finite oscillator algebra with sufficient boundary padding."}


def rational_check() -> dict:
    assert F(9, 4) * F(1023, 1024) - F(1, 16) - 1 > 1
    assert F(1, 1024) * (9 + F(1, 1024)) <= F(1, 64)
    assert F(480, 512) == F(15, 16)
    assert F(60 * 128, 256**2) == F(15, 128) < F(1, 4)
    cases = 0
    for n in list(range(32, 2049)) + [4096, 8192, 10000, 100000, 1000000]:
        d = 9 * (n * n - 1)
        outer = n * n // 1024
        inner = outer // 2
        assert F(outer + 1, n*n) <= F(1, 512)
        assert 2 * outer + d + 5 <= 10 * n*n
        assert 100 * n**3 + 11 * n*n <= 128 * n**3
        if n >= 256:
            assert outer - inner - 4 >= F(n*n, 4096)
        if n >= 2048:
            assert inner >= n
        cases += 1
    return {"ranks_checked_exactly": cases, "rank_minimum": 32,
            "scope": "Rational constants and determinant-sector inclusion only."}


def sylvester_check() -> dict:
    rng = np.random.default_rng(20261028)
    cases = 0
    residual, weighted_residual, upper_ratio = 0.0, 0.0, 0.0
    pullback_error, ritz_ratio = 0.0, 0.0
    for blocks, block_size in [(28, 2), (36, 2), (44, 2)]:
        grading = np.repeat(np.arange(blocks), block_size)
        cut = blocks // 2
        low = grading <= cut
        inner = grading <= cut // 2
        for sample in range(8):
            size = len(grading)
            h = np.diag(np.where(low, 6.0, 2.0))
            for i in range(size):
                for j in range(i + 1, size):
                    if abs(grading[i] - grading[j]) <= 4:
                        h[i, j] = h[j, i] = rng.uniform(-0.025, 0.025)
            assert np.linalg.eigvalsh(h)[0] > 0
            value, vector = np.linalg.eigh(h)
            selected = value <= 3
            source = vector[:, selected]
            b = np.diag(value[selected])
            a = h[np.ix_(low, low)]
            r = -h[np.ix_(low, ~low)] @ source[~low, :]
            x = source[low, :]
            res = np.linalg.norm(a @ x - x @ b - r, 2)
            residual = max(residual, float(res))
            assert res < 1e-11
            a0 = float(np.linalg.eigvalsh(a)[0])
            e0 = float(np.max(value[selected]))
            norm_a = float(np.linalg.norm(a, 2))
            theta = min(0.24, math.sqrt((a0 - e0) / (120 * norm_a)))
            weight = np.exp(theta * (cut - grading[low]))
            aw = weight[:, None] * a / weight[None, :]
            defect = 60 * norm_a * theta * theta
            assert np.linalg.eigvalsh((aw + aw.T) / 2)[0] >= a0 - defect - 1e-10
            gap = a0 - defect - e0
            xw, rw = weight[:, None] * x, weight[:, None] * r
            resw = np.linalg.norm(aw @ xw - xw @ b - rw, 2)
            weighted_residual = max(weighted_residual, float(resw))
            bound = np.linalg.norm(rw, 2) / gap
            assert np.linalg.norm(xw, 2) <= bound + 1e-10
            inner_bound = math.exp(-theta * (cut - cut // 2)) * bound
            actual = float(np.linalg.norm(source[inner, :], 2))
            upper_ratio = max(upper_ratio, actual / inner_bound)
            assert actual <= inner_bound + 1e-10
            # Polar transport for removing the inner number block.
            projected = source[~inner, :]
            gram = projected.T @ projected
            gv, gu = np.linalg.eigh(gram)
            inverse_sqrt = (gu / np.sqrt(gv)) @ gu.T
            isometry = projected @ inverse_sqrt
            compressed = h[np.ix_(~inner, ~inner)]
            pulled = isometry.T @ compressed @ isometry
            eps = float(np.linalg.norm(source[inner, :], 2))
            column = float(np.linalg.norm(h[:, inner], 2))
            nu = (column + 3 * e0) * eps * eps / (1 - eps * eps)
            error = float(np.linalg.norm(pulled - b, 2))
            pullback_error = max(pullback_error, error)
            assert error <= nu + 2e-12
            eigenvalue_shift = np.linalg.eigvalsh(compressed)[:len(b)] - np.diag(b)
            assert np.min(eigenvalue_shift) >= -2e-12
            assert np.max(eigenvalue_shift) <= nu + 2e-12
            if nu > 1e-12:
                ritz_ratio = max(ritz_ratio, float(np.max(eigenvalue_shift) / nu))
            cases += 1
    return {"whole_spectral_subspace_cases": cases, "maximum_Sylvester_residual": residual,
            "maximum_weighted_residual": weighted_residual,
            "maximum_tail_over_bound": upper_ratio,
            "maximum_pullback_error": pullback_error,
            "maximum_Ritz_shift_over_bound_above_roundoff": ritz_ratio,
            "scope": "Positive block-banded toy matrices; no eigenvector-count summation."}


def quartic_check() -> dict:
    rng = np.random.default_rng(87)
    ratios = []
    for n in [2, 3, 4, 6]:
        for _ in range(12):
            x = []
            for j in range(9):
                a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
                a = (a + a.conj().T) / 2
                a -= np.trace(a) / n * np.eye(n)
                x.append(a)
            radius2 = sum(np.linalg.norm(a)**2 for a in x)
            potential = n / 2 * sum(np.linalg.norm(a @ b - b @ a)**2
                                    for a, b in itertools.combinations(x, 2))
            ratio = potential / (n * radius2**2)
            assert 0 <= ratio <= 1 + 1e-12
            ratios.append(float(ratio))
    return {"matrix_tuple_cases": len(ratios), "maximum_ratio": max(ratios),
            "scope": "Pointwise quartic norm bound, not a probability ensemble for BFSS."}


def main() -> None:
    result = {"status": "pass", "numpy_version": np.__version__, "scipy_version": scipy.__version__,
              "scope": "Algebraic and solvable/model calibration; not proof certification or BFSS thermal data.",
              "casimir": casimir_check(), "oscillator": oscillator_check(),
              "constant": rational_check(), "spectral": sylvester_check(), "quartic": quartic_check()}
    result["total_cases"] = (len(result["casimir"]["cases"]) + result["oscillator"]["cutoff_cases"]
                             + result["constant"]["ranks_checked_exactly"]
                             + result["spectral"]["whole_spectral_subspace_cases"]
                             + result["quartic"]["matrix_tuple_cases"])
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
