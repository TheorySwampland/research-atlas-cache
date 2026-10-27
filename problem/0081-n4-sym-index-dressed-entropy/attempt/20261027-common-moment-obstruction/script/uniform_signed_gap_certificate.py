#!/usr/bin/env python3
"""Exact finite constants for the Green-capacity uniform signed gap.

Nested exponential constants remain symbolic. Every asserted numerical
comparison uses Fraction arithmetic; no extremely small number is rounded
to zero. The Green equilibrium lemma and the inherited contour theorem are
analytical inputs, not claims verified by this finite arithmetic script.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import argparse
import json

from certificate import arctan_bounds


def exp_lower(x, terms):
    assert x > 0
    return sum((Q(x) ** k / factorial(k) for k in range(terms)), Q(0))


def certificate():
    rho = Q(19, 20)
    source1 = Q(57)
    tail_constant = Q(15)
    source_log = source1 + tail_constant * rho**2 / (2 * (1-rho))
    assert source_log == Q(1539, 8) < 193
    b0 = 2 * (source1 + tail_constant * rho**2/(1-rho))
    b1 = 2 * (source1 + tail_constant * (rho/(1-rho)**2-rho))
    dplus = b0/2
    assert b0 == Q(1311, 2) < 656
    assert b1 == Q(22971, 2) < 11486

    h = Q(1, 20)
    # exp(h) < (1+h/2)/(1-h/2) by the positive atanh series.
    eh_upper = (1+h/2)/(1-h/2)
    q = rho * eh_upper
    assert eh_upper == Q(41, 39)
    assert q == Q(779, 780) < 1
    annulus_force = 2*(source1*eh_upper + tail_constant*q**2/(1-q))
    assert annulus_force < 25000
    assert 8 < 9  # 1/(20 sqrt(8)) > 1/60.
    assert exp_lower(Q(1), 4) > 2*eh_upper  # log(2 cosh(h)) < 1.

    a5 = arctan_bounds(Q(1, 5))
    a239 = arctan_bounds(Q(1, 239))
    pi_upper = 16*a5[1]-4*a239[0]
    assert pi_upper**2 < 10
    assert Q(10)/(2*h) == 100
    assert 4*194 == 2*388
    assert Q(12000, 388) > 30
    assert exp_lower(Q(15), 40) > 1500000  # log(B/c) < 15.

    tilt_upper = Q(81, 79)
    r = rho*tilt_upper
    assert r == Q(1539, 1580)
    tilt_curvature = source1*tilt_upper + tail_constant*r/(1-r)**2
    assert tilt_curvature < 22000
    c_expression = 2*11486**2 + 2*656**2*22000
    c0 = 2*10**10
    assert c_expression < c0

    eps_upper = Q(1, 10**12)
    assert exp_lower(Q(25000), 4) > 1/eps_upper
    assert 2*eps_upper*656 < Q(1, 40) < Q(1, 17)
    rank_cost = Q(3, 2)+dplus+4*eps_upper*656*11486+2*eps_upper**2*11486**2
    assert rank_cost < 330
    # epsilon*ell/epsilon^2 = exp(1000*exp(100))/2 > C0+1.
    assert exp_lower(Q(1000), 6) > 2*(c0+1)
    assert (c0+1)*eps_upper**2 < Q(3, 64)

    return {
        'status': 'PASS',
        'arithmetic': 'Exact integers and fractions; nested exponential constants are symbolic',
        'source_commit': 'fa83ee2114784bf15feb4deebdc192b9a7d71d37',
        'physical_moduli': ['exp(-1/17)', 'exp(-50/17)', 'exp(-1)'],
        'phase_set': 'All four independent physical phases with Re(f1) >= 11/8',
        'inherited_input': ['|f1| < 57', '|Im(f1)| > 1/20 on the phase set',
                            '|fm| <= 15*(19/20)^m for m >= 2',
                            'Re(fm) < 14/15 for m >= 2',
                            'Source batch-58 finite-rank signed contour theorem'],
        'haar_energy_strict_upper': 193,
        'source_log_majorant': str(source_log),
        'annulus_halfwidth': str(h),
        'annulus_force_majorant': str(annulus_force),
        'annulus_force_strict_upper': 25000,
        'first_force_coefficient_strict_lower': '1/60',
        'harmonic_measure_strict_lower': 'exp(-100)/388',
        'eta_exact': 'exp(-12000*exp(100))',
        'force_square_strict_lower_exact': 'exp(-24000*exp(100))/2',
        'epsilon_exact': 'exp(-25000*exp(100))',
        'signed_pressure_decrement_exact': 'exp(-50000*exp(100))',
        'decrement_equals_epsilon_squared': True,
        'B0_majorant': str(b0),
        'B1_majorant': str(b1),
        'tilted_curvature_majorant': str(tilt_curvature),
        'contour_remainder_strict_upper': c0,
        'linear_rank_cost_strict_upper': 330,
        'scalar_log_cost_strict_upper': 193,
        'finite_rank_bound': '|I_N| <= exp(N^2*(V-d)+330*N+193), all N >= 2',
        'scope': 'Explicit full-phase signed improvement relative to V; no gravitational crossing',
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path,
                        default=Path(__file__).resolve().parents[1]/'output/uniform-signed-gap-certificate.json')
    args = parser.parse_args()
    result = certificate()
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: result[key] for key in
                     ['status', 'signed_pressure_decrement_exact', 'finite_rank_bound']}, indent=2))
