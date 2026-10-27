#!/usr/bin/env python3
"""Calibrate high-number weighting and guarded Ritz/thermal transfer.

Run with OPENBLAS_NUM_THREADS=1 uv run --no-project --offline python
script/check_high_number.py. Requires NumPy; no interacting BFSS simulation,
independent proof certification, or low-temperature-coefficient test is made.
"""
from __future__ import annotations

import json
import math
from fractions import Fraction as Q

import numpy as np


def opnorm(a: np.ndarray) -> float:
    return float(np.linalg.norm(a, ord=2)) if a.size else 0.0


def check_constant() -> dict:
    cases = 0
    column_cases = 0
    for n in (2, 3, 8, 32, 64, 128, 256):
        for m in (Q(1), Q(1, 2), Q(1, 8)):
            for energy in (Q(0), Q(1), Q(10), Q(50)):
                alpha, gamma, tau = m*m/2, 32/(m*m), m/128
                kappa = 1+2*(gamma+energy+2)/alpha
                assert 4096*tau*tau == alpha/2
                assert alpha*kappa/2-gamma-alpha/2 == energy+2
                j0 = math.ceil(kappa*n*n)
                cutoff = math.ceil((2*kappa+3)*n*n)+4
                assert j0+n*n <= (kappa+2)*n*n
                assert cutoff-4+n*n >= (2*kappa+4)*n*n
                assert cutoff-4 >= j0
                cases += 1
        for degree in (0, 1, n, n*n, 10*n*n, 100*n*n):
            d = 9*(n*n-1)
            z = degree+n*n
            assert 2*degree+d+5 <= 9*z
            assert 288*n*n*z <= 289*z*z
            # V + both quadratic columns + Yukawa, using norm F <= 17z.
            assert Q(81*z*z, n)+26*z <= Q(128*z*z, n)
            column_cases += 1
    return {"parameter_cases": cases, "column_cases": column_cases,
            "arithmetic": "exact fractions and integer ceilings"}


def make_model(seed: int, levels: int = 58, block: int = 2):
    """Positive block-band matrix: alpha*n+1 plus positive bond forms."""
    rng = np.random.default_rng(seed)
    alpha = float(rng.uniform(.8, 1.6))
    nu = float(rng.uniform(2, 5))
    scale = float(rng.uniform(.02, .08))
    h = np.diag(np.repeat(1+alpha*np.arange(levels), block)).astype(complex)
    for step in range(1, 5):
        for left in range(levels-step):
            right = left+step
            z = rng.normal(size=(block, block))+1j*rng.normal(size=(block, block))
            unitary, _ = np.linalg.qr(z)
            weight = scale*(left+nu)**2/(1+step*step)
            a = slice(block*left, block*(left+1))
            b = slice(block*right, block*(right+1))
            h[a, a] += weight*np.eye(block)
            h[b, b] += weight*np.eye(block)
            h[a, b] -= weight*unitary
            h[b, a] -= weight*unitary.conj().T
    return h, alpha, nu


def logz(value: np.ndarray, beta: float) -> float:
    return float(np.logaddexp.reduce(-beta*value))


def density(value: np.ndarray, vector: np.ndarray, beta: float) -> np.ndarray:
    probability = np.exp(-beta*value-logz(value, beta))
    return (vector*probability)@vector.conj().T


def check_block() -> dict:
    model_cases = thermal_cases = 0
    maximum_sylvester_residual = maximum_ritz_identity_residual = 0.0
    maximum_weighted_ratio = maximum_guarded_ritz_ratio = 0.0
    maximum_relative_entropy_residual = maximum_pinsker_ratio = 0.0
    minimum_accretive_gap = math.inf
    minimum_thermal_margin = math.inf
    largest_low_subspace = 0
    smallest_tail = 1.0
    for seed in range(2026102800, 2026102824):
        h, alpha, nu = make_model(seed)
        value, vector = np.linalg.eigh(h)
        block = 2
        energy = 1+8*alpha
        selected = value <= energy
        s = vector[:, selected]
        little_h = np.diag(value[selected])
        largest_low_subspace = max(largest_low_subspace, s.shape[1])
        j0 = int(math.ceil((energy+5)/alpha))
        cutoff = j0+4+(seed % 3)*2
        start = j0*block
        end = (cutoff+1)*block
        a = h[start:, start:]
        levels = np.arange(j0, len(h)//block)
        weight = np.repeat(np.exp(.4*(np.sqrt(levels+nu)-math.sqrt(j0+nu))), block)
        aw = (weight[:, None]*a)/weight[None, :]
        gap = float(np.linalg.eigvalsh((aw+aw.conj().T)/2)[0]-value[selected][-1])
        assert gap > 0
        minimum_accretive_gap = min(minimum_accretive_gap, gap)
        x = s[start:, :]
        forcing = h[start:, :start]@s[:start, :]
        y = weight[:, None]*x
        wb = weight[:, None]*forcing
        residual = opnorm(aw@y-y@little_h+wb)/(1+opnorm(wb))
        assert residual < 2e-11
        maximum_sylvester_residual = max(maximum_sylvester_residual, residual)
        weighted_bound = opnorm(wb)/gap
        assert opnorm(y) <= weighted_bound+1e-11
        maximum_weighted_ratio = max(maximum_weighted_ratio, opnorm(y)/weighted_bound)
        guard = (cutoff-4)*block
        delta = opnorm(s[guard:, :])
        smallest_tail = min(smallest_tail, delta)
        predicted_tail = weighted_bound/math.exp(.4*(math.sqrt(cutoff-4+nu)-math.sqrt(j0+nu)))
        assert delta <= predicted_tail+1e-11
        assert delta < .5

        c = h[:end, :end]
        cvalue, cvector = np.linalg.eigh(c)
        xx = s[:end, :]
        dd = s[end:, :].conj().T@s[end:, :]
        gg = xx.conj().T@xx
        gv, gu = np.linalg.eigh(gg)
        invroot = (gu*(gv**(-.5)))@gu.conj().T
        u = xx@invroot
        boundary = s[end:, :].conj().T@h[end:, :end]@s[:end, :]
        identity = xx.conj().T@c@xx-(little_h-little_h@dd-boundary)
        identity_residual = opnorm(identity)
        assert identity_residual < 2e-10
        maximum_ritz_identity_residual = max(maximum_ritz_identity_residual, identity_residual)
        column = opnorm(h[:, :end])
        eta = (column+2*energy)*delta*delta/(1-delta*delta)
        error = opnorm(u.conj().T@c@u-little_h)
        assert error <= eta+2e-10
        if eta > 1e-10:
            maximum_guarded_ritz_ratio = max(maximum_guarded_ritz_ratio, error/eta)
        shift = cvalue[:len(little_h)]-value[selected]
        assert float(shift.min()) >= -2e-10
        assert float(shift.max()) <= eta+2e-10

        for beta in (.08, .5, 1.5):
            zh, zc = logz(value, beta), logz(cvalue, beta)
            zlow = logz(value[selected], beta)
            trace_gap = zh-zc
            upper = beta*eta+zh-zlow
            assert trace_gap >= -1e-11
            assert trace_gap <= upper+2e-10
            minimum_thermal_margin = min(minimum_thermal_margin, upper-trace_gap)
            rho = density(value, vector, beta)
            rhoc = np.zeros_like(h)
            rhoc[:end, :end] = density(cvalue, cvector, beta)
            probs = np.exp(-beta*cvalue-zc)
            sc = -float(np.sum(probs*np.log(probs)))
            relative = -sc+beta*float(np.trace(rhoc@h).real)+zh
            maximum_relative_entropy_residual = max(maximum_relative_entropy_residual, abs(relative-trace_gap))
            assert abs(relative-trace_gap) < 2e-11
            trace_distance = float(np.abs(np.linalg.eigvalsh(rho-rhoc)).sum())
            assert trace_distance*trace_distance <= 2*trace_gap+2e-10
            if trace_gap > 1e-10:
                maximum_pinsker_ratio = max(maximum_pinsker_ratio, trace_distance**2/(2*trace_gap))
            thermal_cases += 1
        model_cases += 1
    return {
        "model_cases": model_cases, "thermal_cases": thermal_cases,
        "maximum_sylvester_relative_residual": maximum_sylvester_residual,
        "maximum_guarded_ritz_identity_residual": maximum_ritz_identity_residual,
        "maximum_weighted_norm_over_bound": maximum_weighted_ratio,
        "maximum_guarded_ritz_error_over_bound": maximum_guarded_ritz_ratio,
        "maximum_relative_entropy_identity_residual": maximum_relative_entropy_residual,
        "maximum_pinsker_ratio": maximum_pinsker_ratio,
        "minimum_accretive_gap": minimum_accretive_gap,
        "minimum_thermal_upper_bound_margin": minimum_thermal_margin,
        "largest_low_energy_subspace_dimension": largest_low_subspace,
        "smallest_guard_tail_norm": smallest_tail,
        "scope": "Positive block-band toy matrices, not BFSS matrices or rank data."
    }


def check_scalar_defect() -> dict:
    cases = 0
    ratio = 0.0
    for n in (2, 3, 16, 128):
        for m in (.05, .4, 1.0):
            tau = m/128
            for degree in (0, 1, n*n, 100*n*n):
                for step in range(1, 5):
                    z = degree+n*n
                    # Rationalized difference avoids subtracting nearly equal roots.
                    df = tau*math.sqrt(n)*step/(math.sqrt(z+step)+math.sqrt(z))
                    defect = 2*math.sinh(df/2)**2*128*z*z/n
                    upper = 512*tau*tau*z
                    assert defect <= upper*(1+1e-13)
                    ratio = max(ratio, defect/upper)
                    cases += 1
    return {"cases": cases, "maximum_block_defect_over_bound": ratio,
            "scope": "Finite-difference square-root weight; stable cosh-minus-one evaluation."}


def main() -> None:
    constant = check_constant()
    block = check_block()
    scalar = check_scalar_defect()
    result = {
        "status": "pass", "numpy_version": np.__version__,
        "constant": constant, "block": block, "weight": scalar,
        "total_cases": constant["parameter_cases"]+constant["column_cases"]
                       +block["model_cases"]+block["thermal_cases"]+scalar["cases"],
        "scope": "Normalization, constant and finite-matrix calibration; not an independent proof review, BFSS simulation, or coefficient evidence."
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
