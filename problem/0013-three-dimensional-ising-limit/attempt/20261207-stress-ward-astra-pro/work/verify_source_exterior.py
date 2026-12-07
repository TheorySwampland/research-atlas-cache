"""Exact checks for source-exterior-deficit.md. Run with Python and NumPy."""

from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, isqrt, prod

import numpy as np


def infrared_bounds():
    # Integer upper Riemann sums. The origin cell is handled analytically.
    n, scale, digits = 480, 10**6, 10**5
    pi_lower = F(314159265358979323846, 10**20)
    error = F(1, 10**15)
    cosines = [
        sum((-1)**j * (pi_lower * i / n)**(2*j) / factorial(2*j)
            for j in range(16))
        for i in range(n+1)
    ]
    lo = np.array([int(((u-error)*scale)//1) for u in cosines[1:]], dtype=np.int64)
    hi = np.array([-int((-(u+error)*scale)//1) for u in cosines[:-1]], dtype=np.int64)
    a, b = np.meshgrid(hi, hi)
    al, bl = np.meshgrid(lo, lo)
    square_a = np.maximum(a*a, al*al)
    square_b = np.maximum(b*b, bl*bl)
    product_ab = np.maximum.reduce([a*b, a*bl, al*b, al*bl])
    total_unit = total_weight = 0
    for i in range(n):
        c, cl = hi[i], lo[i]
        denominator = 3*scale-a-b-c
        if i == 0:
            denominator[0, 0] = scale
        assert np.all(denominator > 0)
        unit = (scale*digits+denominator-1)//denominator
        weight = (square_a+square_b+max(c*c, cl*cl)+product_ab
                  +np.maximum.reduce([a*c, a*cl, al*c, al*cl])
                  +np.maximum.reduce([b*c, b*cl, bl*c, bl*cl]))
        numerator = 2*digits*weight
        divisor = 3*scale*denominator
        weighted = (numerator+divisor-1)//divisor
        if i == 0:
            unit[0, 0] = weighted[0, 0] = 0
        total_unit += int(unit.sum())
        total_weight += int(weighted.sum())
    # Each intermediate element is below 1.3e18, the per-layer sums below 1e17.
    origin = F(22, 7)*F(17321, 10000)/(4*n)
    bound_unit = F(total_unit, digits*n**3)+origin
    bound_weighted = F(total_weight, digits*n**3)+4*origin
    assert bound_unit < F(516, 1000) and bound_weighted < F(852, 1000)
    return bound_unit, bound_weighted


def opposite_pairs(subset):
    return sum(i in subset and i+1 in subset for i in (0, 2, 4))


def sign_orbits():
    # One row for each distinct set of invariant moments and star coefficients.
    subsets = {k: list(combinations(range(6), k)) for k in (2, 3, 4, 6)}
    grouped = [[a for a in subsets[k] if opposite_pairs(a) == pairs]
               for k, pairs in [(2, 1), (2, 0), (4, 2), (4, 1), (6, 3)]]
    triples = [a for a in subsets[3] if opposite_pairs(a) == 1]

    def coefficient(s, a):
        return prod(s[i] for i in a)

    def polynomial(s):
        return tuple(sum(coefficient(s, a) for a in subsets[k]) for k in (2, 4, 6))

    rows = set()
    for s in product((-1, 1), repeat=6):
        moments = tuple(F(sum(coefficient(s, a) for a in orbit), len(orbit))
                        for orbit in grouped)
        flipped = [polynomial(tuple(-v if i in a else v for i, v in enumerate(s)))
                   for a in triples]
        disorder = tuple(F(sum(column), len(triples)) for column in zip(*flipped))
        rows.add((moments, polynomial(s), disorder))
    return sorted(rows)


def polynomial_bound(coefficients, t0, t1, choose):
    return 1+sum(choose(c*t0**k, c*t1**k)
                 for c, k in zip(coefficients, (2, 4, 6)))


def hyperbolic(t):
    c2, s2 = (1+t*t)/(1-t*t), 2*t/(1-t*t)
    c4, s4 = 2*c2*c2-1, 2*c2*s2
    k = 1-1/c4
    return (F(1), c2, c4), (F(0), s2, s4), k, s2*k/8


def folded_upper(t0, t1, g_hi):
    d_lo, s_lo, _, eta_lo = hyperbolic(t0)
    d_hi, s_hi, _, eta_hi = hyperbolic(t1)
    upper = []
    for j, w in enumerate((0, 2, 4)):
        factor = (-1)**j-g_hi
        lower_product = min(factor*eta*(w*w*d[j]+w*s[j])
                            for d, s, eta in [(d_lo, s_lo, eta_lo),
                                              (d_hi, s_hi, eta_hi)])
        upper.append(d_hi[1]/d_lo[j]-lower_product)
    p_min = 4*t0**2+2*t0**4
    ratios = []
    for p, q in [(p_min, 0), (p_min, 1), (3, 0), (6, 1)]:
        weights = (3-p+3*q, 4*(1-q), 1+p+q)
        numerator = sum(v*a for v, a in zip(weights, upper))
        # Even if a vertex numerator is negative, zero is a valid upper bound.
        denominator = sum(v*a for v, a in zip(weights, d_lo))
        ratios.append(max(F(0), numerator)/denominator)
    return max(ratios)


def dual_candidates(t0, g0):
    # Coordinates index the inequalities in certify_cell, starting at zero.
    fixed = [(4, 279), (6, 44842), (10, 405), (11, 3281), (14, 880)]
    yield [(i, F(n, 100000)) for i, n in fixed]
    t = 10*t0-F(11, 5)
    g = g0-F(3, 5)
    terms = (1, t, g, t*g, t*t, g*g)
    coefficients = [
        (4, (57805, -174293, -248853, 226998, 114493, 266575)),
        (5, (97169, 103936, -7069, 47244, -37051, 110204)),
        (10, (20171, 32483, 15443, 68535, 50335, -1328)),
        (11, (102204, 190959, 6326, -38624, 15230, -35941)),
        (12, (61573, -165002, -252381, 183335, 84950, 225225)),
        (15, (87495, 88995, -619, 14880, -73012, 67515)),
    ]
    yield [(i, max(F(0), sum(c*x for c, x in zip(row, terms)))/1000000)
           for i, row in coefficients]


def star_constraints(rows, t0, t1, g0, g1, d_max, upper):
    k_max = hyperbolic(t1)[2]
    cost, restrictions = [], []
    for moments, z_low, z_high, disorder_high in rows:
        o, b, w2, w1, w6 = moments
        q = o+2*b
        cost.append((1-k_max*(1+q)/4)*z_low-upper*disorder_high)
        restrictions.append([
            -o, -b, -w2, -w1, -w6, o-b, t0*t0-b,
            w2-2*b, w1-2*b, w6-3*b,
            w2-3*d_max*b, w1-3*d_max*b, w6-15*d_max*d_max*b, b-d_max,
            min((q-g1)*z_low, (q-g1)*z_high),
            min((g0-q)*z_low, (g0-q)*z_high),
        ])
    return cost, restrictions


def certify_candidates(cost, restrictions, candidates, cell):
    for candidate in candidates:
        lower = min(a+sum(mu*row[i] for i, mu in candidate)
                    for a, row in zip(cost, restrictions))
        if lower > F(6, 1000):
            return lower
    raise ArithmeticError(f"Failed rational certificate at {cell}")


def certify_cell(rows, t0, t1, g0, g1, d_max):
    upper = folded_upper(t0, t1, g1)
    cost, restrictions = star_constraints(rows, t0, t1, g0, g1, d_max, upper)
    return certify_candidates(cost, restrictions, dual_candidates(t0, g0),
                              (t0, t1, g0, g1))


def exterior_bound():
    orbits = sign_orbits()
    count, smallest = 0, F(100)
    for ti in range(2000, 2530, 5):
        t0, t1 = F(ti, 10000), F(ti+5, 10000)
        rows = [(m, polynomial_bound(z, t0, t1, min),
                 polynomial_bound(z, t0, t1, max),
                 polynomial_bound(r, t0, t1, max)) for m, z, r in orbits]
        g_max = F(852, 1000)/(2*t0)-1
        for gi in range(0, -int((-100*g_max)//1), 2):
            g0, g1 = F(gi, 100), F(gi+2, 100)
            root_lo = F(isqrt((10**8*(1+g1))//1), 10000)
            d_max = g1/(1+root_lo)
            smallest = min(smallest, certify_cell(rows, t0, t1, g0, g1, d_max))
            count += 1
    return count, smallest


if __name__ == "__main__":
    print("Infrared upper sums", *(float(b) for b in infrared_bounds()), flush=True)
    bins, minimum = exterior_bound()
    print("Certified boxes", bins, "minimum rational lower bound", minimum)
