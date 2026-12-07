"""Exact seven-site check using the critical interval in Qiu, Theorem 1.1."""

from fractions import Fraction as F
from math import isqrt

from verify_source_exterior import (
    certify_candidates, dual_candidates, folded_upper, hyperbolic,
    polynomial_bound, sign_orbits, star_constraints,
)


def magnetic_ratios(t):
    x = t*t
    d = 1 + 6*x + x*x
    a1 = t*(1+16*x+46*x**2+16*x**3+x**4)/((1+x)*d*(1+14*x+x*x))
    minus_a3 = 2*t**3/((1+x)*(1+14*x+x*x))
    a5 = 16*t**5/((1+x)*d*(1+14*x+x*x))
    return (6*a1-1)/(20*minus_a3), 6*a5/(20*minus_a3)


def upper_lambda(t1, g0, g1):
    a, b = magnetic_ratios(t1)
    assert a > 0 and b*(1+g1) < 1
    return 4*min(2*g1*g1/3, a*(1+2*g1/3)/(1-b*g1/3)-g0)


def seven_candidates(t0, g0):
    yield from dual_candidates(t0, g0)
    t, g = 10*t0-F(11, 5), g0-F(3, 5)
    coefficients = [
        (4, 98913, -1021579, 131783),
        (5, 99565, 194650, -58482),
        (10, 29577, 30555, 13108),
        (11, 87173, 323874, -107018),
        (12, 101311, -1021983, 140945),
        (15, 79894, 217154, -64575),
    ]
    yield [(i, max(F(0), c+a*t+b*g)/1000000) for i, c, a, b in coefficients]


def seven_bound(rows, t0, t1, g0, g1, d_max):
    eta = hyperbolic(t1)[3]
    upper = folded_upper(t0, t1, g1) + eta*max(F(0), upper_lambda(t1, g0, g1))
    cost, restrictions = star_constraints(rows, t0, t1, g0, g1, d_max, upper)
    return certify_candidates(cost, restrictions, seven_candidates(t0, g0),
                              (t0, t1, g0, g1))


def verify():
    u_lo = F(275442362401406827838944754146320499627,
             178669509598593172161055245853679500373)
    u_hi = F(18874999999514449, 11930000000000000)
    lo, hi = F(2125, 10000), F(2260, 10000)
    assert lo < (u_lo-1)/(u_lo+1) < (u_hi-1)/(u_hi+1) < hi
    # A'(t) equals this polynomial divided by 40*t**4*(1+6*t*t+t**4)**2.
    deriv = [3, -12, 51, -144, 279, -636, 423, 0,
             -423, 636, -279, 144, -51, 12, -3]
    assert sum(min(c*lo**i, c*hi**i) for i, c in enumerate(deriv)) > 1
    orbits = sign_orbits()
    min_bound, count = F(100), 0
    for ti in range(2125, 2260, 5):
        t0, t1 = F(ti, 10000), F(ti+5, 10000)
        rows = [(m, polynomial_bound(z, t0, t1, min),
                 polynomial_bound(z, t0, t1, max),
                 polynomial_bound(r, t0, t1, max)) for m, z, r in orbits]
        g_max = F(852, 1000)/(2*t0)-1
        for gi in range(0, -int((-100*g_max)//1), 2):
            g0, g1 = F(gi, 100), F(gi+2, 100)
            root_lo = F(isqrt((10**8*(1+g1))//1), 10000)
            d_max = g1/(1+root_lo)
            min_bound = min(min_bound, seven_bound(rows, t0, t1, g0, g1, d_max))
            count += 1
    return count, min_bound


if __name__ == "__main__":
    count, lower = verify()
    print("Certified seven-site boxes", count, "minimum rational lower bound", lower)
