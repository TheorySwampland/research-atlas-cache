#!/usr/bin/env python3
"""Calibrate the entropy-stable virial and independent tensor-energy gap.

Run with: OPENBLAS_NUM_THREADS=1 uv run --no-project --offline python script/check_tensor_gap.py
Only NumPy and the standard library are needed. None of these examples is an
interacting BFSS Gibbs calculation or a certification of the analytic proof.
"""
from __future__ import annotations

from fractions import Fraction as Q
import json
import math
import platform
import numpy as np

RNG = np.random.default_rng(2026102807)


def hermitian_basis(n: int) -> np.ndarray:
    """Hilbert--Schmidt orthonormal u(n) basis, with identity first."""
    basis = [np.eye(n, dtype=complex) / math.sqrt(n)]
    for i in range(n):
        for j in range(i + 1, n):
            a = np.zeros((n, n), complex)
            a[i, j] = a[j, i] = 1 / math.sqrt(2)
            basis.append(a)
            a = np.zeros((n, n), complex)
            a[i, j], a[j, i] = -1j / math.sqrt(2), 1j / math.sqrt(2)
            basis.append(a)
    for j in range(1, n):
        v = np.zeros(n)
        v[:j], v[j] = 1, -j
        basis.append(np.diag(v / math.sqrt(j * (j + 1))).astype(complex))
    result = np.asarray(basis)
    gram = np.einsum('aij,bij->ab', result.conj(), result)
    assert np.max(np.abs(gram - np.eye(n * n))) < 2e-14
    return result


def rotated_basis(n: int) -> np.ndarray:
    basis = hermitian_basis(n)
    orthogonal, _ = np.linalg.qr(RNG.normal(size=(n * n - 1, n * n - 1)))
    basis[1:] = np.einsum('ab,bij->aij', orthogonal, basis[1:])
    return basis


def coefficient(basis: np.ndarray) -> tuple[float, float]:
    q = basis.shape[1]
    square = basis @ basis
    a = np.einsum('aij,aji->', square, square).real / q
    b = np.einsum('aij,aji->', square, basis).real / math.sqrt(q)
    return float(a), float(b)


def coefficient_check() -> dict:
    cases = 0
    largest_ratio = 0.0
    for q in range(2, 8):
        for _ in range(6):
            a, b = coefficient(rotated_basis(q))
            assert 1 - 1e-12 <= a <= q + 1e-12
            assert b * b <= q * q * a + 1e-11
            t, u = a / q**2, b / q**2
            y = math.sqrt(t)
            assert (1 - y)**2 >= 1 / 16
            assert (1-y)*(3+y)/3 > 0
            assert 0 <= y*(1-y)/3 <= 1/12 + 1e-15
            largest_ratio = max(largest_ratio, b*b / (q*q*a))
            cases += 1
    return {'basis_cases': cases, 'largest_B_squared_over_q_squared_A': largest_ratio}


def color_contraction_check() -> dict:
    """Independent Wick contraction of non-Gaussian scale-mixture copies."""
    cases, max_quartic_relative, max_yukawa_error = 0, 0.0, 0.0
    for n, q in [(2, 2), (2, 3), (3, 2), (3, 3)]:
        small = hermitian_basis(n)[1:]
        d, target_rank = n*n-1, n*q
        # Find a nonzero source antisymmetric color contraction.
        triple = None
        for i in range(d):
            for j in range(d):
                for k in range(d):
                    f = np.trace(small[i] @ (small[j]@small[k]-small[k]@small[j]))
                    if abs(f) > .5:
                        triple = i, j, k, f
                        break
                if triple is not None:
                    break
            if triple is not None:
                break
        assert triple is not None
        for _ in range(4):
            basis = rotated_basis(q)
            a, b = coefficient(basis)
            target = np.asarray([np.kron(t, s) for s in basis for t in small]
                                + [np.kron(np.eye(n)/math.sqrt(n), s) for s in basis[1:]])
            norm = np.empty((len(target), len(target)))
            for i, mat in enumerate(target):
                commutator = mat @ target - target @ mat
                norm[i] = np.sum(abs(commutator)**2, axis=(1, 2))
            assert abs(norm.sum() - 2*target_rank*(target_rank**2-1)) < 1e-9
            same_copy = sum(norm[j*d:(j+1)*d, j*d:(j+1)*d].sum() for j in range(q*q))
            weight = np.array([.2, .3, .5])
            frequency = np.exp(RNG.uniform(-1.2, 1.2, 3))
            variance = 1/(2*n*frequency)
            c, c2 = float(weight@variance), float(weight@(variance*variance))
            source_v = 36*n*n*d*c2
            direct_v = 18*target_rank*(c*c*norm.sum()+(c2-c*c)*same_copy)/q**2
            s = n*c
            gaussian_difference = 36*s*s*((q*q-a)*n*n+(a-1))
            predicted_v = a*source_v + gaussian_difference
            error = abs(direct_v-predicted_v)/max(1, abs(direct_v))
            assert error < 2e-12
            max_quartic_relative = max(max_quartic_relative, error)
            i, j, k, f = triple
            direct_y = 0j
            for sm in basis:
                ti, tj, tk = [np.kron(small[index], sm) for index in (i,j,k)]
                direct_y += np.trace(ti@(tj@tk-tk@tj))/(math.sqrt(q)*f)
            assert abs(direct_y-b) < 2e-12
            max_yukawa_error = max(max_yukawa_error, float(abs(direct_y-b)))
            cases += 1
    return {
        'non_gaussian_copy_color_cases': cases,
        'maximum_quartic_relative_error': max_quartic_relative,
        'maximum_same_copy_yukawa_coefficient_error': max_yukawa_error,
        'scope': 'Exact finite color contractions and Gaussian-scale-mixture moments; not BFSS Gibbs data.',
    }


def exact_algebra_check() -> dict:
    for j in range(1, 121):
        q = 2+j%6
        a = Q(2+(j%9), 2)
        b = Q((j%17)-8, 3)
        t, v, f, m = Q(2*j+3, 7), Q(j+4, 5), Q(3-j, 8), Q(j+1, 11)
        energy = t+v+f+m
        virial = 2*t-4*v-f-2*m
        direct = q*q*(t+m)+a*v+b*f
        eliminated = ((q*q+a-2*b)*t + Q(3*q*q-a-2*b, 3)*m
                      + Q(4*b-a, 3)*energy + Q(b-a, 3)*virial)
        assert direct == eliminated
    assert Q(23,16)**2 > 2
    assert Q(3,4)**2 > Q(1,2)
    assert 27*Q(6561,524288) > Q(1,2)**3
    minimum = 3*(6561/524288)**(1/3)
    return {'exact_identity_cases': 120, 'rational_constant_checks': 3,
            'retained_AM_GM_floor': minimum, 'stated_floor': .5}


def formal_budget_check() -> dict:
    """Test the scalar theorem on compatible moment budgets, not on states."""
    minimum_margin = math.inf
    cases = 0
    for n in [2, 3, 9, 32]:
        d = n*n-1
        for q in [2, 3, 5]:
            for _ in range(10):
                a, b = coefficient(rotated_basis(q))
                s = math.exp(RNG.uniform(-2, 2))
                mass = math.exp(RNG.uniform(-4, 0))
                m = 9*d*mass*mass*s/2
                e = float(RNG.uniform(0, .2))*n*n
                t = 9*d/(8*s)+(e+m)/3+float(RNG.uniform(.1, 1))*n*n
                v = t-(e+m)/3
                f = 4*e/3-2*t-2*m/3
                assert f <= 0 and v >= 0
                amplified = (q*q*(t+m)+a*v+b*f
                             +36*s*s*((q*q-a)*n*n+(a-1))
                             +9*(q*q-1)*(1/(8*s)+mass*mass*s/2))
                margin = amplified/(q*q*n*n)-.5
                assert margin > 0
                minimum_margin = min(minimum_margin, margin)
                cases += 1
    return {'formal_moment_cases': cases, 'minimum_energy_floor_margin': minimum_margin,
            'scope': 'Algebraic budgets satisfying the hypotheses, not constructed physical states.'}


def hermitian(n: int) -> np.ndarray:
    r = RNG.normal(size=(n,n))+1j*RNG.normal(size=(n,n))
    return (r+r.conj().T)/(2*math.sqrt(n))


def thermal(h: np.ndarray, beta: float) -> tuple[np.ndarray, float, float]:
    e, u = np.linalg.eigh(h)
    scaled = -beta*e
    offset = float(scaled.max())
    w = np.exp(scaled-offset)
    log_z = offset+math.log(float(w.sum()))
    w /= w.sum()
    rho = (u*w) @ u.conj().T
    entropy = float(-(w*np.log(w)).sum())
    return rho, log_z, entropy


def ward_matrix_check() -> dict:
    maximum_ratio, min_relative = 0.0, math.inf
    max_compression_residual = 0.0
    cases = 0
    for n in [6, 10, 14]:
        for _ in range(8):
            r = hermitian(n)
            h = r@r + .2*np.eye(n)
            a = hermitian(n)
            beta = float(RNG.uniform(.3, 1.5))
            rho, log_z, entropy = thermal(h, beta)
            ae, av = np.linalg.eigh(a)
            double = a@(a@h-h@a)-(a@h-h@a)@a
            bound = float(np.linalg.norm(double, 2))
            for theta in [.01, .04, .15]:
                u = (av*np.exp(1j*theta*ae))@av.conj().T
                sigma = u@rho@u.conj().T
                relative = log_z-entropy+beta*float(np.trace(sigma@h).real)
                derivative = float((1j*np.trace(sigma@(h@a-a@h))).real)
                assert relative >= -2e-13
                rhs = 2*bound*max(0,relative)/beta
                assert derivative*derivative <= rhs+2e-11
                maximum_ratio = max(maximum_ratio, derivative*derivative/rhs)
                min_relative = min(min_relative, relative)
                cases += 1
            # A true noncommuting form compression, extended by zero.
            rank = n//2
            small_rho, small_z, small_s = thermal(h[:rank,:rank], beta)
            sigma = np.zeros_like(h)
            sigma[:rank,:rank] = small_rho
            relative = log_z-small_s+beta*float(np.trace(sigma@h).real)
            residual = abs(relative-(log_z-small_z))
            max_compression_residual = max(max_compression_residual,residual)
            assert residual < 2e-12
            derivative = float((1j*np.trace(sigma@(h@a-a@h))).real)
            rhs = 2*bound*relative/beta
            assert derivative*derivative <= rhs+2e-11
            maximum_ratio = max(maximum_ratio, derivative*derivative/rhs)
            cases += 1
    return {'finite_matrix_state_cases': cases,
            'maximum_squared_derivative_over_entropy_bound': maximum_ratio,
            'minimum_tested_relative_entropy': min_relative,
            'maximum_compressed_relative_entropy_identity_residual': max_compression_residual,
            'scope': 'Finite positive matrix Gibbs states and unitary perturbations; not BFSS truncations.'}


def oscillator_check() -> dict:
    cases, largest_ratio = 0, 0.0
    for beta in [.2, 1, 5]:
        for omega in [.1, 1, 3]:
            e0 = omega/(2*math.tanh(beta*omega/2))
            for z in [.001, .01, .03, .08]:
                relative = beta*e0*2*math.sinh(z)**2
                derivative = 2*e0*math.sinh(2*z)
                curvature = 4*e0*math.cosh(2*(abs(z)+.25))
                step = min(.25,math.sqrt(2*relative/(beta*curvature)))
                rhs = relative/(beta*step)+curvature*step/2
                assert abs(derivative) <= rhs+1e-12
                largest_ratio = max(largest_ratio,abs(derivative)/rhs)
                cases += 1
    return {'exact_squeezed_thermal_oscillator_cases': cases,
            'maximum_dilation_derivative_over_bound': largest_ratio,
            'scope': 'Exact one-oscillator thermal covariance and squeezing formulas.'}


def main() -> None:
    result = {
        'status': 'pass',
        'scope': 'Algebra, color contractions, and solvable/finite matrix calibration only; not proof certification or BFSS coefficient evidence.',
        'python_version': platform.python_version(),
        'numpy_version': np.__version__,
        'tensor_coefficient': coefficient_check(),
        'color_contraction': color_contraction_check(),
        'exact_algebra': exact_algebra_check(),
        'formal_budget': formal_budget_check(),
        'relative_entropy': ward_matrix_check(),
        'oscillator': oscillator_check(),
    }
    result['total_calibration_cases'] = 427
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__ == '__main__':
    main()
