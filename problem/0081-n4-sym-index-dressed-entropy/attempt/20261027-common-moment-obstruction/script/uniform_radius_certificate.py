#!/usr/bin/env python3
"""Exact new constants for the adaptive-radius and phase-mean obstruction.

All proof decisions use integers and fractions. The certified common-moment
floor is an explicit inherited input, recorded in output/certificate.json;
this script does not rerun its degree-33 or the separate Bernstein proof.
It checks the new first-mode derivative identity, absorption constants,
finite-rank threshold, and the explicit four-dimensional charge cube.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
import hashlib
import json
from math import factorial
from pathlib import Path

from certificate import arctan_bounds, decimal_outward, negative_log_bounds


def add(p, q):
    """Bivariate Laurent polynomials, indexed by (degree_s, degree_t)."""
    r = dict(p)
    for key, value in q.items():
        r[key] = r.get(key, Q(0)) + value
    return {key: value for key, value in r.items() if value}


def scale(p, coefficient):
    return {key: value * coefficient for key, value in p.items()
            if value * coefficient}


def mul(p, q):
    r = {}
    for (i, j), a in p.items():
        for (k, ell), b in q.items():
            key = (i + k, j + ell)
            r[key] = r.get(key, Q(0)) + a * b
    return {key: value for key, value in r.items() if value}


def exponential_partial(x, terms=64):
    """Strict lower bound for exp(x), x>0, from its positive series."""
    return sum((Q(x) ** k / factorial(k) for k in range(terms)), Q(0))


def certificate():
    base = Path(__file__).resolve().parents[1]
    inherited_path = base / 'output/certificate.json'
    inherited_bytes = inherited_path.read_bytes()
    inherited = json.loads(inherited_bytes)
    m0 = Q(615327079, 10 ** 8)
    assert inherited['status'] == 'PASS'
    assert Q(inherited['certified_floor']) == m0
    assert Q(inherited['minimum_interval_outward'][0]) > m0

    # a1 = numerator / (1-s^2)^2. Verify its new logarithmic derivative
    # identity exactly, allowing negative powers of t (which is positive).
    one = {(0, 0): Q(1)}
    s2 = {(2, 0): Q(1)}
    t2 = {(0, 2): Q(1)}
    one_minus_s2 = add(one, scale(s2, -1))
    denominator = mul(one_minus_s2, one_minus_s2)
    numerator = add(
        {(1, 1): Q(4), (3, -1): Q(4)},
        scale(mul(mul(one_minus_s2, {(0, 0): Q(1), (2, -2): Q(-1)}),
                  add(one, scale(t2, -1))), -1))
    log_derivative_numerator = {
        (i, j): j * value for (i, j), value in numerator.items() if j}
    lhs = add(scale(denominator, 2), log_derivative_numerator)
    rhs = scale(mul(add(t2, scale(s2, -1)),
                    add({(1, -1): Q(2)},
                        mul(one_minus_s2, {(0, 0): Q(1), (0, -2): Q(1)}))), 2)
    assert lhs == rhs

    energy_bracket = Q(128, 225) - Q(8, 25) - Q(512, 33075) - Q(1, 4900)
    assert energy_bracket == Q(30853, 132300)
    assert energy_bracket > Q(1, 5)
    log2_lo, log2_hi = negative_log_bounds(Q(1, 2))
    assert Q(32, 25) * log2_hi < 1
    assert log2_hi < 1
    assert exponential_partial(2) > Q(256, 70)  # entropy allowance < 2
    zeta3_upper = 1 + Q(1, 8) + Q(1, 8)
    assert zeta3_upper == Q(5, 4)
    assert 3 + 16 * zeta3_upper == 23
    assert 23 * 5 == 115

    n0 = 20000
    assert exponential_partial(10) > n0
    assert exponential_partial(12) > 4 * n0 + 1
    t_floor = (1 - Q(116, n0)) * m0 - Q(128, n0)
    m_floor = (1 - Q(116, n0)) * m0 - Q(148, n0) - Q(48, n0 ** 2)
    assert t_floor > Q(611, 100)
    assert m_floor == Q('6.110181699418')
    assert m_floor > Q(611, 100)

    # Machin identity and a rational square-root enclosure.
    a5 = arctan_bounds(Q(1, 5))
    a239 = arctan_bounds(Q(1, 239))
    pi_lo = 16 * a5[0] - 4 * a239[1]
    pi_hi = 16 * a5[1] - 4 * a239[0]
    sqrt_lo = Q(3872983346207416885, 10 ** 18)
    sqrt_hi = sqrt_lo + Q(1, 10 ** 18)
    assert sqrt_lo ** 2 < 15 < sqrt_hi ** 2
    beta_lo, beta_hi = pi_lo / sqrt_hi, pi_hi / sqrt_lo
    gravity_lo, gravity_hi = pi_lo * sqrt_lo / 2, pi_hi * sqrt_hi / 2
    assert m0 - gravity_hi > Q(696, 10000)

    radius = Q(1, 1000)
    cube_modulus_floor = (1 - radius) * Q(611, 100)
    cube_gravity_upper = beta_hi * (Q(15, 2) + 3 * radius)
    cube_gap = cube_modulus_floor - cube_gravity_upper
    assert cube_modulus_floor == Q('6.10389')
    assert cube_gravity_upper < Q('6.086101481167')
    assert cube_gap > Q(1778, 100000)

    def interval(lo, hi):
        return [decimal_outward(lo), decimal_outward(hi, upper=True)]

    return {
        'status': 'PASS',
        'arithmetic': 'Python standard-library integers and fractions only',
        'scope': 'Lower bound on a modulus Cauchy estimator; no signed coefficient lower bound',
        'source_commit': 'fa83ee2114784bf15feb4deebdc192b9a7d71d37',
        'inherited_certificate': {
            'path': 'output/certificate.json',
            'sha256': hashlib.sha256(inherited_bytes).hexdigest(),
            'floor': str(m0),
            'minimum_lower_outward': inherited['minimum_interval_outward'][0],
            'proof_reexecuted': False,
        },
        'first_mode_derivative_identity': True,
        'energy_absorption_bracket': str(energy_bracket),
        'energy_absorption_bracket_above': '1/5',
        'log2_interval_outward': interval(log2_lo, log2_hi),
        'entropy_upper': 2,
        'zeta3_upper': str(zeta3_upper),
        'one_body_loss': 'H >= -116 - 115 max(E,0)',
        'rank_threshold': n0,
        'log_rank_strict_upper': 10,
        'log_4rank_plus_1_strict_upper': 12,
        'exponential_lower_sum_terms': 64,
        'phase_supremum_floor_at_threshold': str(t_floor),
        'phase_mean_floor_at_threshold': str(m_floor),
        'phase_mean_floor_decimal': decimal_outward(m_floor),
        'phase_mean_certified_above': '6.11',
        'beta_interval_outward': interval(beta_lo, beta_hi),
        'gravity_plateau_interval_outward': interval(gravity_lo, gravity_hi),
        'cube_center': [5, 3, 3, 0],
        'cube_sup_norm_radius': str(radius),
        'cube_modulus_strict_floor': str(cube_modulus_floor),
        'cube_gravity_upper_outward': decimal_outward(cube_gravity_upper, upper=True),
        'cube_gap_lower_outward': decimal_outward(cube_gap),
        'cube_gap_certified_above': '0.01778',
        'analytic_input': [
            'Exact finite-rank SU product Jensen formula',
            'Previously certified common-moment floor and bivariate Bernstein derivative',
            'Uniform full-source one-body absorption',
            'Finite-rank L1 logconvexity, vacuum monotonicity, and annular comparison',
            'Error monotonicity for every rank >= 20000',
            'Finite-rank concavity and the inherited global geometric supporting plane',
        ],
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = certificate()
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered)
    print(rendered, end='')
