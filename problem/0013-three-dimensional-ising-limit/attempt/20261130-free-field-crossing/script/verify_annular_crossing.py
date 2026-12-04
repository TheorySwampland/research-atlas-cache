"""Finite checks of radial filtering and the original weighted current identity."""

from fractions import Fraction as F
from functools import cache
from itertools import product
import json
from math import prod

import sympy as sp


def power_interval(x, exponent, bits=132):
    """Outward dyadic enclosure using integer arithmetic for rational powers."""
    n, d = exponent.numerator, exponent.denominator
    assert x > 0 and n > 0
    scaled = ((x.numerator**n) << (bits*d)) // (x.denominator**n)
    lower = int(sp.integer_nthroot(scaled, d)[0])
    return F(lower, 1 << bits), F(lower+1, 1 << bits)


def wick_interval(r, p):
    # p=2 delta, antipodal point-pair normalization.
    factors = [4*r/(1-r)**2, 4*r/(1+r)**2, 4*r/(1+r*r)]
    (a, b), (c, d), (e, f) = [power_interval(x, p) for x in factors]
    return a+c-2*f, b+d-2*e


def certified_filter():
    # A test of the implication at a prescribed dimension and hypothetical
    # angular mass. No Ising data are read or estimated.
    r, q, mass = F(1, 4), F(11, 12), F(9, 2)
    degree, p = 4, F(259, 250)
    intervals = [wick_interval(r*q**j, p) for j in range(2*degree+1)]
    center = [(a+b)/2 for a, b in intervals]
    hankel = sp.Matrix(degree+1, degree+1, lambda i, j: center[i+j])
    v = sp.Matrix([q**(3*j) for j in range(degree+1)])
    a = hankel.inv()*v
    a = a / (v.T*a)[0]
    # Keep ordinary small rational coefficients, then normalize exactly.
    rounded = [F(round(F(value)*10**6), 10**6) for value in a]
    norm = sum(value*q**(3*j) for j, value in enumerate(rounded))
    assert norm
    coeff = [value/norm for value in rounded]
    squared = [sum(coeff[i]*coeff[k-i]
                   for i in range(max(0, k-degree), min(k, degree)+1))
               for k in range(2*degree+1)]
    assert sum(value*q**(3*j) for j, value in enumerate(squared)) == 1
    cost = sum(c*(b if c >= 0 else a) for c, (a, b) in zip(squared, intervals))
    cost_lower = sum(c*(a if c >= 0 else b) for c, (a, b) in zip(squared, intervals))
    amplification = sum(map(abs, squared))
    gap = (mass*r**3-cost)/amplification
    assert 0 < cost_lower <= cost and gap > 0 and intervals[0][0] / r**3 > 36
    # Strict enclosures rounded in the unfavorable direction.
    cost_ceiling = F((cost/r**3*1000).__ceil__(), 1000)
    gap_floor = F((gap*10**15).__floor__(), 10**15)
    assert gap_floor > 0
    return {"delta": str(p/2), "r_plus": str(r), "r_minus": str(r*q**(2*degree)),
            "step": str(q), "degree": degree, "number_of_radii": len(squared),
            "hypothetical_angular_weight_at_energy_three": str(mass),
            "unfiltered_cost_over_r_cubed_exceeds": 36,
            "filtered_cost_over_r_cubed_at_most": str(cost_ceiling),
            "coefficient_norm_at_most": amplification.__ceil__(),
            "guaranteed_positive_deficit_at_least": str(gap_floor),
            "unnormalized_polynomial_coefficients": list(map(str, rounded))}


def free_atom():
    # Remove the leading 32r^3 in the exact free Wick contrast and verify
    # positivity of its Hankel matrix at rational radii.
    q, r = F(4, 5), F(1, 4)
    def tail(j):
        z = r*q**j
        return 32*z**3 / ((1+z*z)*(1-z*z)**2) - 32*z**3
    H = sp.Matrix(6, 6, lambda i, j: tail(i+j))
    assert H.is_positive_definite
    x = sp.symbols("x")
    b = sp.Rational(3, 5)
    star = sp.Rational(4, 5)
    for m in range(1, 9):
        h = sp.chebyshevt(m, 2*star/b-1)
        P = sp.Poly((sp.chebyshevt(m, 2*x/b-1)/h)**2, x)
        assert P.eval(star) == 1
        assert sum(abs(y) for y in P.all_coeffs()) == sp.chebyshevt(m, 1+2/b)**2/h**2
        assert all((-1)**j*P.nth(j)>0 for j in range(2*m+1))
    return {"free_angular_atom": 32, "degree_of_free_tail_moment_matrix": 5,
            "chebyshev_norm_degrees_checked": 8}


def planar_ising():
    r, q = F(1, 2), F(7, 10)
    radii = [r*q**j for j in range(3)]
    weights = [F(1, 9), F(-2, 3), F(1)]
    angular = []
    costs = [wick_interval(z, F(1, 4)) for z in radii]
    for z, (lower, _) in zip(radii, costs):
        aligned = power_interval((1+z)/(1-z), F(1, 2))
        perpendicular = power_interval((1+z)**2/(1+z*z), F(1, 2))
        angular.append((aligned[0]-perpendicular[1], aligned[1]-perpendicular[0]))
        assert lower > z**2
    qh = power_interval(q*q, F(9, 4))[0]
    assert angular[-1][1] < qh*angular[0][0]
    scalar = r**2*(q**2-F(1, 3))**2
    background = sum(c*(hi if c >= 0 else lo) for c, (lo, hi) in zip(weights, costs))
    gap = (scalar-background)/sum(map(abs, weights))
    exact_measurement = sum(c*(lo if c >= 0 else hi) for c, (lo, hi) in zip(weights, angular))
    assert exact_measurement >= scalar
    assert gap > F(123, 10**6)
    return {"radii": list(map(str, radii)), "filter": "x-1/3", "energy_two_mass": 1,
            "all_three_single_radius_bounds_vanish": True,
            "two_endpoint_test_positive": False, "certified_deficit_exceeds": "123/1000000"}


def weighted_cycle():
    n = 8
    # exp(K)=2, with odd/even edge weights sinh(K)=3/4, cosh(K)=5/4.
    spins = list(product((-1, 1), repeat=n))
    weights = [4**sum(t[i] == t[(i+1) % n] for i in range(n)) for t in spins]
    total = sum(weights)

    @cache
    def corr(indices):
        return F(sum(w*prod(t[i] for i in indices) for w, t in zip(weights, spins)), total)

    def path(a, b):
        return set(range(min(a,b), max(a,b)))

    def parity_options(a, b):
        arc = path(a,b)
        other = set(range(n)) - arc
        odds = [F(3, 5)**len(z) for z in (arc, other)]
        return [(z, w/sum(odds)) for z, w in zip((arc, other), odds)]

    def current_connection(i, j, k, l):
        arcs = path(i,k), set(range(n))-path(i,k)
        estimate = F(0)
        for u, p in parity_options(i,j):
            for v, q in parity_options(k,l):
                # If both parities are even, each Poisson current is zero
                # with conditional probability 1/cosh(K)=4/5.
                left, right = [F(9, 25)**len(arc-u-v) for arc in arcs]
                estimate += p*q*(left+right-left*right)
        return estimate

    packets = [[(2*i, 1+i), (2*i+1, 4-i)] for i in range(4)]
    denominator, deficit, weighted_probability = F(0), F(0), F(0)
    for drawing in product(*packets):
        (i,j,k,l), w = [x[0] for x in drawing], prod(x[1] for x in drawing)
        within = corr((i,j))*corr((k,l))
        wick = within+corr((i,k))*corr((j,l))+corr((i,l))*corr((j,k))
        difference = wick-corr((i,j,k,l))
        conn = current_connection(i,j,k,l)
        assert difference == 2*within*conn
        denominator += w*within
        deficit += w*difference
        weighted_probability += w*within*conn
    assert deficit/denominator == 2*weighted_probability/denominator
    return {"geometry": "nearest-neighbor 8-cycle", "source_quadruples": 16,
            "exact_deficit": str(deficit/denominator),
            "exact_source_weighted_probability": str(weighted_probability/denominator)}


if __name__ == "__main__":
    print(json.dumps({"status": "pass", "conditional_filter": certified_filter(),
                      "free_endpoint": free_atom(), "planar_ising": planar_ising(),
                      "current_weights": weighted_cycle()}, indent=2))
