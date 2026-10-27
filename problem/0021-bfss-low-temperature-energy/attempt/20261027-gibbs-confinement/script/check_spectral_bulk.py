#!/usr/bin/env python3
"""Finite-dimensional calibration, not interacting BFSS data or proof certification.
Run with: uv run --no-project --offline python script/check_spectral_bulk.py
Requires NumPy. The representation counts use exact Python integers.
"""
from __future__ import annotations
import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction
import numpy as np


def opnorm(a):
    return float(np.linalg.norm(a, 2)) if a.size else 0.0


def spectral_check():
    rng = np.random.default_rng(20261028)
    max_identity = max_form_identity = max_intertwining = 0.0
    max_recurrence_ratio = max_form_ratio = max_eigenvalue_ratio = 0.0
    cases = projections = 0
    for levels in (10, 12, 14):
        for width in (2, 3):
            for sample in range(4):
                a = 12.0
                size = levels * width
                G = np.zeros((size, size))
                D = np.zeros_like(G)
                for j in range(levels):
                    sl = slice(j * width, (j + 1) * width)
                    z = rng.normal(size=(width, width))
                    G[sl, sl] = a * np.eye(width) + z.T @ z / (4 * width)
                    if j >= levels // 2:
                        D[sl, sl] = -8.0 * np.eye(width)
                    for shift in (1, 2):
                        if j + shift < levels:
                            other = slice((j + shift) * width, (j + shift + 1) * width)
                            block = rng.normal(size=(width, width)) / (12 * width)
                            D[sl, other] = block
                            D[other, sl] = block.T
                H = G + D
                eigen, vectors = np.linalg.eigh(H)
                assert eigen[0] > 0
                S = vectors[:, eigen <= a / 2]
                A = np.diag(eigen[eigen <= a / 2])
                assert S.shape[1] >= width
                ge, gv = np.linalg.eigh(G)
                inv = (gv / ge) @ gv.T
                invhalf = (gv / np.sqrt(ge)) @ gv.T
                half = (gv * np.sqrt(ge)) @ gv.T
                for k in range(0, levels // 2 - 1):
                    cut, cut2 = (k + 1) * width, (k + 3) * width
                    P = np.diag(np.arange(size) < cut)
                    P2 = np.diag(np.arange(size) < cut2)
                    X, X2 = P @ S, P2 @ S
                    Y = invhalf @ P @ D
                    Z = half @ X
                    r1 = X - inv @ X @ A + invhalf @ Y @ X2
                    r2 = Z - inv @ Z @ A + Y @ X2
                    max_identity = max(max_identity, opnorm(r1))
                    max_form_identity = max(max_form_identity, opnorm(r2))
                    gamma = opnorm(D @ P @ invhalf)
                    bound = 2 * gamma / math.sqrt(a) * opnorm(X2)
                    form_bound = 2 * gamma * opnorm(X2)
                    assert opnorm(X) <= bound + 1e-11
                    assert opnorm(Z) <= form_bound + 1e-10
                    max_recurrence_ratio = max(max_recurrence_ratio, opnorm(X) / bound)
                    max_form_ratio = max(max_form_ratio, opnorm(Z) / form_bound)
                    projections += 1
                k = levels // 2 - 3
                cut = (k + 1) * width
                J = S[cut:, :]
                C = H[cut:, cut:]
                T = J.T @ J
                te, tv = np.linalg.eigh(T)
                invroot = (tv / np.sqrt(te)) @ tv.T
                U = J @ invroot
                R = C @ J - J @ A
                expected = -H[cut:, :cut] @ S[:cut, :]
                max_intertwining = max(max_intertwining, opnorm(R - expected))
                epsilon = opnorm(np.eye(T.shape[0]) - T)
                assert epsilon < 0.5
                eta = opnorm(R) / math.sqrt(1 - epsilon) + 2 * opnorm(A) * opnorm(invroot - np.eye(T.shape[0]))
                residual = opnorm(C @ U - U @ A)
                assert residual <= eta + 1e-10
                mu = np.linalg.eigvalsh(C)[:S.shape[1]]
                lam = np.diag(A)
                assert np.min(mu - lam) > -1e-11
                assert np.max(mu - lam) <= eta + 1e-10
                max_eigenvalue_ratio = max(max_eigenvalue_ratio, float(np.max(mu - lam)) / eta)
                assert opnorm(U.T @ U - np.eye(U.shape[1])) < 1e-11
                cases += 1
    return dict(cases=cases, spectral_projection_recurrences=projections,
                maximum_identity_residual=max_identity,
                maximum_form_identity_residual=max_form_identity,
                maximum_intertwining_identity_residual=max_intertwining,
                maximum_recurrence_ratio=max_recurrence_ratio,
                maximum_form_ratio=max_form_ratio,
                maximum_eigenvalue_error_over_bound=max_eigenvalue_ratio,
                scope='Positive block-banded toy Hamiltonians; whole spectral subspaces, not individual eigenvectors only.')


def add_weights(x, y):
    return tuple(a + b for a, b in zip(x, y))


def multiply_char(a, b):
    out = defaultdict(int)
    for x, m in a.items():
        for y, n in b.items():
            out[add_weights(x, y)] += m * n
    return dict(out)


def exterior_adjoint_character(N, degree):
    zero = (0,) * N
    weights = [zero] * (N - 1)
    for i in range(N):
        for j in range(N):
            if i != j:
                w = [0] * N
                w[i], w[j] = 1, -1
                weights.append(tuple(w))
    dp = [{zero: 1}] + [{} for _ in range(degree)]
    for index, weight in enumerate(weights):
        for r in range(min(degree, index + 1), 0, -1):
            nxt = defaultdict(int, dp[r])
            for w, mult in dp[r - 1].items():
                nxt[add_weights(w, weight)] += mult
            dp[r] = dict(nxt)
    assert sum(dp[degree].values()) == math.comb(N * N - 1, degree)
    return dp[degree]


def singlet_multiplicity(character, N):
    # Weyl alternating numerator: multiplicity of the trivial representation.
    rho2 = tuple(N - 1 - 2 * i for i in range(N))
    total = 0
    for perm in itertools.permutations(range(N)):
        sign = (-1) ** sum(perm[i] > perm[j] for i in range(N) for j in range(i + 1, N))
        target = tuple((rho2[i] - rho2[perm[i]]) // 2 for i in range(N))
        total += sign * character.get(target, 0)
    return total


def representation_check():
    exact = []
    for N in (2, 3):
        d = N * N - 1
        r = d // 2
        char = exterior_adjoint_character(N, r)
        power = {(0,) * N: 1}
        for _ in range(8):
            power = multiply_char(power, char)
        count = singlet_multiplicity(power, N)
        assert count > 0
        lower_log = (8 * math.log(math.comb(d, r)) - N * math.log(8 * N)
                     - N * (N - 1) * math.log(9) - 1.5 * N * N)
        assert math.log(count) >= lower_log
        if N == 2:
            assert count == 91  # Independent spin-one tensor-product decomposition.
        exact.append(dict(N=N, occupation_per_species=r, singlet_dimension=count))
    denominator_checks = 0
    for N in range(2, 201):
        M = N * (N - 1) // 2
        log_denom = sum((N - k) * math.log(k) for k in range(1, N))
        assert log_denom >= M * math.log(N) - 0.75 * N * N - 1e-10
        denominator_checks += 1
    return dict(exact_midoccupation_counts=exact, weyl_denominator_checks=denominator_checks,
                entropy_rate_lower_bound=8 * math.log(2) - math.log(9) - 1.5,
                scope='Exact weight-character counts at two small ranks; asymptotic inequality is proved analytically.')


def basis_su(N):
    basis = []
    for i in range(N):
        for j in range(i + 1, N):
            a = np.zeros((N, N), complex)
            a[i, j] = a[j, i] = 1 / math.sqrt(2)
            basis.append(a)
            a = np.zeros((N, N), complex)
            a[i, j], a[j, i] = -1j / math.sqrt(2), 1j / math.sqrt(2)
            basis.append(a)
    for k in range(1, N):
        diagonal = [1.0] * k + [-float(k)] + [0.0] * (N - k - 1)
        basis.append(np.diag(diagonal) / math.sqrt(k * (k + 1)))
    return np.array(basis)


def determinant_polynomial(basis):
    d, N, _ = basis.shape
    zero = (0,) * d
    result = defaultdict(complex)
    for perm in itertools.permutations(range(N)):
        sign = (-1) ** sum(perm[i] > perm[j] for i in range(N) for j in range(i + 1, N))
        poly = {zero: complex(sign)}
        for i, j in enumerate(perm):
            nxt = defaultdict(complex)
            for occupation, coeff in poly.items():
                for k in np.flatnonzero(np.abs(basis[:, i, j]) > 1e-15):
                    new = list(occupation)
                    new[k] += 1
                    nxt[tuple(new)] += coeff * basis[k, i, j]
            poly = dict(nxt)
        for occupation, coeff in poly.items():
            result[occupation] += coeff
    return {o: c for o, c in result.items() if abs(c) > 1e-12}


def apply_linear(state, mode, create, annihilate):
    out = defaultdict(complex)
    for occupation, value in state.items():
        n = occupation[mode]
        new = list(occupation)
        new[mode] += 1
        out[tuple(new)] += create * math.sqrt(n + 1) * value
        if n:
            new = list(occupation)
            new[mode] -= 1
            out[tuple(new)] += annihilate * math.sqrt(n) * value
    return dict(out)


def determinant_check():
    rng = np.random.default_rng(47)
    record = []
    for N in (2, 3, 4):
        b = basis_su(N)
        d = len(b)
        poly = determinant_polynomial(b)
        state = {o: c * math.sqrt(math.prod(math.factorial(n) for n in o)) for o, c in poly.items()}
        norm = math.sqrt(sum(abs(c) ** 2 for c in state.values()))
        state = {o: c / norm for o, c in state.items()}
        assert all(sum(o) == N for o in state)
        x_states = [apply_linear(state, a, 1 / math.sqrt(2 * N), 1 / math.sqrt(2 * N)) for a in range(d)]
        p_states = [apply_linear(state, a, 1j * math.sqrt(N / 2), -1j * math.sqrt(N / 2)) for a in range(d)]
        r2 = sum(sum(abs(c) ** 2 for c in s.values()) for s in x_states)
        kinetic = sum(sum(abs(c) ** 2 for c in s.values()) for s in p_states) / (2 * N)
        assert abs(r2 - (1 + d / (2 * N))) < 1e-11
        assert abs(kinetic - (N / 2 + d / 4)) < 1e-11
        f = np.empty((d, d, d))
        for a in range(d):
            for bb in range(d):
                comm = -1j * (b[a] @ b[bb] - b[bb] @ b[a])
                f[a, bb] = np.einsum('kij,ji->k', b, comm).real
        casimir = np.einsum('abc,adc->bd', f, f)
        assert np.max(np.abs(casimir - 2 * N * np.eye(d))) < 1e-11
        gram = np.array([[sum(v.conjugate() * x_states[bb].get(o, 0) for o, v in x_states[a].items()) for bb in range(d)] for a in range(d)])
        pair = float(np.einsum('ab,ab->', casimir, gram).real / 4)
        quartic = 28 * d / 4 + 8 * pair
        assert abs(quartic - (9 * d + 4 * N)) < 1e-10
        restriction_residual = determinant_residual = 0.0
        for _ in range(6):
            x = rng.normal(size=d)
            value = sum(c * math.prod(x[k] ** n for k, n in enumerate(o)) for o, c in poly.items())
            determinant_residual = max(determinant_residual, abs(value - np.linalg.det(np.einsum('a,aij->ij', x, b))))
            y = rng.normal(size=(N - 1, N - 1)) + 1j * rng.normal(size=(N - 1, N - 1))
            y = (y + y.conj().T) / 2
            y -= np.trace(y) * np.eye(N - 1) / (N - 1)
            embedded = np.zeros((N, N), complex)
            embedded[:N - 1, :N - 1] = y
            xx = np.einsum('aij,ji->a', b, embedded).real
            restriction_residual = max(restriction_residual, abs(sum(c * math.prod(xx[k] ** n for k, n in enumerate(o)) for o, c in poly.items())))
        assert determinant_residual < 1e-10 and restriction_residual < 1e-10
        energy_residual = 0.0
        for m in (0.01, 0.3, 1.0):
            energy = kinetic + 8 * d / 4 + quartic + m * m * (N / 2) * (r2 + 8 * d / (2 * N))
            target = (45 + 9 * m * m) * d / 4 + (9 + m * m) * N / 2
            energy_residual = max(energy_residual, abs(energy - target))
        assert energy_residual < 1e-10
        record.append(dict(N=N, nonzero_fock_coefficients=len(state), maximum_restriction_residual=restriction_residual,
                           maximum_determinant_residual=determinant_residual, maximum_energy_residual=energy_residual))
    return dict(rank_calibration=record,
                scope='Sparse determinant oscillator state and exact Gaussian contraction of the other eight matrices; not a BFSS Gibbs state.')


def constant_check():
    checks = 0
    for K in range(1, 501):
        # g*m^2*N^2 >= 4096*K; all recurrence factors through index 3K.
        assert Fraction(256 * 3 * K, 4096 * K) == Fraction(3, 16)
        assert Fraction(1024 * (K + 2), 4096 * K) <= Fraction(3, 4)
        if K >= 3:
            delta = Fraction(1, 2 ** K)
            assert 16 * delta * delta <= Fraction(1, 4)
            assert 4 * delta + 32 * delta * delta <= 8 * delta
        checks += 1
    return dict(exact_constant_cases=checks)


if __name__ == '__main__':
    result = dict(status='pass', numpy_version=np.__version__,
                  scope='Algebraic/model calibration only. No BFSS simulation, external review, formal proof, or coefficient evidence.',
                  spectral=spectral_check(), representation=representation_check(), determinant=determinant_check(), constants=constant_check())
    print(json.dumps(result, indent=2, sort_keys=True))
