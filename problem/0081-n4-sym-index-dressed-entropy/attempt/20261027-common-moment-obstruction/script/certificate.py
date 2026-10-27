#!/usr/bin/env python3
"""Exact certificate for a four-moment obstruction to the Haar modulus method.

Only Python's standard library is used. All proof decisions use integers and
fractions: there is no floating point, optimizer, numerical PSD test, or
uncertified transcendental evaluation. Run from any directory:

    UV_CACHE_DIR=/tmp/n4-uv-cache uv run --no-project python certificate.py

Use --output PATH to save the JSON certificate. Polynomial lists are ascending.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
from math import comb
import json
from pathlib import Path


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    r = [Q(0)] * max(len(p), len(q))
    for i, c in enumerate(p):
        r[i] += c
    for i, c in enumerate(q):
        r[i] += c
    return trim(r)


def scale(p, a):
    return trim([a * c for c in p])


def sub(p, q):
    return add(p, scale(q, -1))


def mul(p, q):
    r = [Q(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def power(p, n):
    r = [Q(1)]
    for _ in range(n):
        r = mul(r, p)
    return r


def derivative(p):
    return [i * p[i] for i in range(1, len(p))] or [Q(0)]


def evaluate(p, x):
    result = Q(0)
    for c in reversed(p):
        result = result * x + c
    return result


def exact_divide(p, q):
    r = list(map(Q, p))
    result = [Q(0)] * max(1, len(p) - len(q) + 1)
    while len(r) >= len(q) and r != [0]:
        shift = len(r) - len(q)
        coefficient = r[-1] / q[-1]
        result[shift] += coefficient
        r = sub(r, [Q(0)] * shift + scale(q, coefficient))
    assert r == [0], "Polynomial identity left a nonzero remainder"
    return trim(result)


# Complex polynomials are pairs (real polynomial, imaginary polynomial).
def cmul(a, b):
    return (sub(mul(a[0], b[0]), mul(a[1], b[1])),
            add(mul(a[0], b[1]), mul(a[1], b[0])))


def cpow(a, n):
    r = ([Q(1)], [Q(0)])
    for _ in range(n):
        r = cmul(r, a)
    return r


def csub(a, b):
    return sub(a[0], b[0]), sub(a[1], b[1])


def physical_mode(m):
    """Return real(f_m-1) as two polynomials in s=t^2, unreduced.

    A=1+it, B=1-it, x=(B/A)^2, u=v=-it, p=q=it B/A.
    Clearing A gives -(A^(2m)-B^(2m))*(1-(-it)^m)^2 /
                       (A^m-(it)^m B^m)^2.
    """
    one = ([Q(1)], [Q(0)])
    a = ([Q(1)], [Q(0), Q(1)])
    b = ([Q(1)], [Q(0), Q(-1)])
    it = ([Q(0)], [Q(0), Q(1)])
    minus_it = ([Q(0)], [Q(0), Q(-1)])
    numerator = cmul(csub(cpow(a, 2 * m), cpow(b, 2 * m)),
                     cpow(csub(one, cpow(minus_it, m)), 2))
    numerator = scale(numerator[0], -1), scale(numerator[1], -1)
    denominator = cpow(csub(cpow(a, m), cmul(cpow(it, m), cpow(b, m))), 2)
    real_n = add(mul(numerator[0], denominator[0]),
                 mul(numerator[1], denominator[1]))
    real_d = add(power(denominator[0], 2), power(denominator[1], 2))
    assert all(c == 0 for c in real_n[1::2] + real_d[1::2])
    return trim(real_n[::2]), trim(real_d[::2])


def negative_log_bounds(x, terms=96):
    """Rational enclosure of -log(x), for 0<x<1, using 2 atanh(z)."""
    assert 0 < x < 1
    z = (1 - x) / (1 + x)
    partial = 2 * sum((z ** (2 * k + 1) / (2 * k + 1)
                       for k in range(terms)), Q(0))
    tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return partial, partial + tail


def arctan_bounds(x, terms=32):
    """Alternating-series enclosure; an even partial sum is the lower end."""
    assert 0 < x < 1 and terms % 2 == 0
    low = sum(((-1) ** k * x ** (2 * k + 1) / (2 * k + 1)
               for k in range(terms)), Q(0))
    return low, low + x ** (2 * terms + 1) / (2 * terms + 1)


def decimal_outward(x, digits=18, upper=False):
    denominator = 10 ** digits
    numerator = x.numerator * denominator
    integer = numerator // x.denominator
    if upper and numerator % x.denominator:
        integer += 1
    sign = "-" if integer < 0 else ""
    integer = abs(integer)
    return f"{sign}{integer // denominator}.{integer % denominator:0{digits}d}"


def certificate():
    one_minus_s = [Q(1), Q(-1)]
    h2 = list(map(Q, [1, 6, 1]))
    h3 = list(map(Q, [1, 5, 24, 5, 1]))
    h4 = list(map(Q, [1, 0, 14, 0, 1]))
    p3 = list(map(Q, [0, -72, 288, 152, -944, -336, -608, 632, -336, 72]))
    p4 = list(map(Q, [0, -128, 1280, -1920, -6656, -1792, 0,
                      1792, 6656, 1920, -1280, 128]))
    mode_n = [[Q(0), Q(8)], scale(mul([0, 1], power([1, 1], 3)), -32), p3, p4]
    mode_d = [power(one_minus_s, 2), mul(one_minus_s, power(h2, 2)),
              mul(power(one_minus_s, 2), power(h3, 2)),
              mul(power(h2, 2), power(h4, 2))]
    for m, (n, d) in enumerate(zip(mode_n, mode_d), 1):
        actual_n, actual_d = physical_mode(m)
        assert mul(actual_n, d) == mul(n, actual_d), f"Physical mode {m} mismatch"

    moments = [Q(comb(8, 4 - m), comb(8, 4)) for m in range(1, 5)]
    assert moments == [Q(4, 5), Q(2, 5), Q(4, 35), Q(1, 70)]
    weights = [z * z / m for m, z in enumerate(moments, 1)]
    assert weights == [Q(16, 25), Q(2, 25), Q(16, 3675), Q(1, 19600)]
    denominator = power(one_minus_s, 2)
    for h in [h2, h3, h4]:
        denominator = mul(denominator, power(h, 2))
    numerator = [Q(0)]
    for n, d, weight in zip(mode_n, mode_d, weights):
        numerator = add(numerator, scale(mul(n, exact_divide(denominator, d)), weight))
    assert numerator[0] == 0 and all(c > 0 for c in numerator[1:])

    # F'=(s*(N'D-ND')-3D^2)/(s*D^2)=-P/(1225*s*(1-s)^3*H2^3*H3^3*H4^3).
    raw_derivative = sub(mul([0, 1], sub(mul(derivative(numerator), denominator),
                                           mul(numerator, derivative(denominator)))),
                         scale(power(denominator, 2), 3))
    common_factor = mul(mul(mul(one_minus_s, h2), h3), h4)
    p = exact_divide(scale(raw_derivative, -1225), common_factor)
    assert len(p) == 34 and all(c.denominator == 1 for c in p)
    assert all(c > 0 for c in p[:9]) and all(c < 0 for c in p[9:])
    assert p[0] == 3675
    assert evaluate(p, Q(1)) == -1226436501307392

    # One coefficient sign change, together with the endpoint signs, proves
    # exactly one positive root. The denominator of F' is positive on (0,1).
    a = Q(2290655170101747, 10 ** 16)
    b = Q(2290655170101748, 10 ** 16)
    assert evaluate(p, a) > 0 > evaluate(p, b)
    denominator_upper = (1 - a) ** 2
    denominator_lower = (1 - b) ** 2
    for h in [h2, h3, h4]:
        denominator_upper *= evaluate(h, b) ** 2
        denominator_lower *= evaluate(h, a) ** 2
    r_low = evaluate(numerator, a) / denominator_upper
    r_high = evaluate(numerator, b) / denominator_lower
    f_low = r_low + 3 * negative_log_bounds(b)[0]
    f_high = r_high + 3 * negative_log_bounds(a)[1]
    claimed_floor = Q(615327079, 10 ** 8)
    assert f_low > claimed_floor

    # Machin's identity pi=16 atan(1/5)-4 atan(1/239), with alternating bounds.
    atan5 = arctan_bounds(Q(1, 5))
    atan239 = arctan_bounds(Q(1, 239))
    pi_low = 16 * atan5[0] - 4 * atan239[1]
    pi_high = 16 * atan5[1] - 4 * atan239[0]
    sqrt_low = Q(3872983346207416885, 10 ** 18)
    sqrt_high = sqrt_low + Q(1, 10 ** 18)
    assert sqrt_low ** 2 < 15 < sqrt_high ** 2
    gravity_low = pi_low * sqrt_low / 2
    gravity_high = pi_high * sqrt_high / 2
    assert claimed_floor - gravity_high > Q(6960, 10 ** 5)

    return {
        "status": "PASS",
        "arithmetic": "Python standard-library integers and fractions only",
        "source_commit": "fa83ee2114784bf15feb4deebdc192b9a7d71d37",
        "scope": "Obstruction to gauge total variation; no signed-index lower bound",
        "physical_mode_identity": [True] * 4,
        "density_moment": [str(z) for z in moments],
        "energy_numerator": [str(c) for c in numerator],
        "energy_denominator_factor": "(1-s)^2 H2(s)^2 H3(s)^2 H4(s)^2",
        "derivative_polynomial": [int(c) for c in p],
        "derivative_sign_change_count": 1,
        "derivative_at_one": int(evaluate(p, Q(1))),
        "root_interval": [str(a), str(b)],
        "root_endpoint_sign": [1, -1],
        "minimum_interval_outward": [decimal_outward(f_low), decimal_outward(f_high, upper=True)],
        "certified_floor": decimal_outward(claimed_floor, digits=8),
        "gravity_interval_outward": [decimal_outward(gravity_low), decimal_outward(gravity_high, upper=True)],
        "gap_lower_outward": decimal_outward(f_low - gravity_high),
        "certified_gap_above": "0.06960",
        "log_series_term_count": 96,
        "arctan_series_term_count": 32,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = certificate()
    rendered = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
