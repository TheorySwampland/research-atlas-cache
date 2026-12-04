"""Angular Wick contrast, stress normalization and a finite Ising comparison."""

from fractions import Fraction
from functools import cache
from itertools import product
from math import comb
import json

import sympy as sp


def angular_checks():
    r, u, d, c_t = sp.symbols("r u d c_T", positive=True)
    p2 = sp.legendre(2, u)
    assert sp.expand(u**2-sp.Rational(1, 3)-sp.Rational(2, 3)*p2) == 0
    ward = -3*d/(8*sp.pi)
    stress = sp.simplify(2**6*sp.Rational(2, 3)*ward**2/c_t)
    assert stress == 6*d**2/(sp.pi**2*c_t)
    assert stress.subs({d: sp.Rational(1, 2), c_t: 3/(32*sp.pi**2)}) == 16

    a, b = 1+r**2, 2*r
    free = 1+4*r*(1/(a-b*u)+1/(a+b*u))
    contrast = sp.factor(free.subs(u, 1)-free.subs(u, 0))
    assert sp.cancel(contrast-32*r**3/((1+r**2)*(1-r**2)**2)) == 0
    coeff_r3 = sp.expand(sp.series(free, r, 0, 4).removeO()).coeff(r, 3)
    spin_two = sp.integrate(coeff_r3*p2, (u, -1, 1))*sp.Rational(5, 2)
    assert spin_two == sp.Rational(64, 3)

    exponents = [sp.Rational(1), sp.Rational(7, 6), sp.Rational(3, 2), sp.Rational(2)]
    coefficient_checks = 0
    for power in exponents:
        for k in range(1, 14):
            at_one = sp.rf(2*power, 2*k)/sp.factorial(2*k)
            at_zero = (-1)**k*sp.rf(power, k)/sp.factorial(k)
            assert at_one == sp.gegenbauer(2*k, power, 1)
            assert at_zero == sp.gegenbauer(2*k, power, 0)
            assert at_one-at_zero > 0
            coefficient_checks += 1
    for k in range(1, 33):
        at_zero = Fraction((-1)**k*comb(2*k, k), 4**k)
        assert at_zero == sp.legendre(2*k, 0) and at_zero <= Fraction(3, 8)

    power = sp.symbols("p", positive=True)
    h = (a-b*u)**(-power)+(a+b*u)**(-power)
    assert h.diff(u).subs(u, 0) == 0
    expected = power*(power+1)*b**2*((a-b*u)**(-power-2)+(a+b*u)**(-power-2))
    assert sp.powsimp(sp.expand_power_exp(h.diff(u, 2)-expected)).simplify() == 0

    # All powers below are integers, so the two-radius inequalities
    # are checked exactly, with a synthetic positive spectral measure.
    measure = [(3, 2, Fraction(3, 7)), (5, 4, Fraction(6, 5)),
               (7, 2, Fraction(1, 3)), (2, 0, Fraction(9))]
    def q(rad):
        return sum(weight*rad**energy*(1-Fraction(sp.legendre(j, 0)))
                   for energy, j, weight in measure)

    radial_checks = 0
    for den in (8, 12, 16):
        r1, r2, r3 = [Fraction(2**i, den) for i in range(3)]
        assert q(r1)*q(r3) >= q(r2)**2
        assert q(r1) >= Fraction(3, 2)*Fraction(3, 7)*r1**3
        for radius in (r1, r2, r3):
            for cosine in (Fraction(0), Fraction(1, 2), Fraction(3, 4)):
                for pw in (1, 2):
                    def wick(c):
                        return 1+(4*radius)**pw*sum(
                            (1+radius**2+sign*2*radius*c)**(-pw) for sign in (-1, 1))
                    bound = ((1-cosine**2)*4**(pw+1)*pw*(pw+1)
                             *radius**(pw+2)/(1-radius)**(2*pw+4))
                    assert 0 <= wick(1)-wick(cosine) <= bound
                    radial_checks += 1
    return {"ward_weight": str(stress), "free_stress_weight": "16",
            "free_total_spin_two_at_energy_three": str(spin_two),
            "positive_wick_coefficients": coefficient_checks,
            "wick_curvature_checks": radial_checks,
            "positive_measure_log_convexity_tests": 3}


class PeriodicIsing:
    """Exact row transfer for a periodic square graph, equal-spin weight two."""

    def __init__(self, width):
        self.width = width
        self.size = 1 << width
        mask = self.size-1
        self.horizontal = []
        for row in range(self.size):
            shifted = ((row << 1) & mask) | (row >> (width-1))
            self.horizontal.append(1 << (width-(row ^ shifted).bit_count()))

    @cache
    def numerator(self, sites):
        width, size = self.width, self.size
        row_masks = [0]*width
        for x, y in sites:
            row_masks[y % width] ^= 1 << (x % width)
        weights = [[base*(-1)**(r & mask).bit_count()
                    for r, base in enumerate(self.horizontal)] for mask in row_masks]
        total = 0
        for initial in range(size):
            vector = [0]*size
            vector[initial] = 1
            for signed in weights:
                vector = [v*s for v, s in zip(vector, signed)]
                # The vertical transfer is [[2,1],[1,2]] on every bit.
                for bit in range(width):
                    gap = 1 << bit
                    for left in range(0, size, 2*gap):
                        for i in range(left, left+gap):
                            j = i+gap
                            a, b = vector[i], vector[j]
                            vector[i], vector[j] = 2*a+b, a+2*b
            total += vector[initial]
        return total

    def moment(self, sites):
        # Fix an origin and use square symmetries to share evaluations.
        w = self.width
        representatives = []
        for x0, y0 in sites:
            for swap, sx, sy in product(range(2), (-1, 1), (-1, 1)):
                pts = [(sx*(x-x0), sy*(y-y0)) for x, y in sites]
                if swap:
                    pts = [(y, x) for x, y in pts]
                representatives.append(tuple(sorted((x % w, y % w) for x, y in pts)))
        return Fraction(self.numerator(min(representatives)), self.numerator(()))


def finite_ising():
    # This 2D finite example tests the dimension-independent final
    # lattice identity, including its actual covariance correction.
    model = PeriodicIsing(7)
    def geometry(n, R):
        inner = [(-n, 0), (n, 0)]
        parallel = [(-R, 0), (R, 0)]
        perpendicular = [(0, -R), (0, R)]
        within = model.moment(inner)*model.moment(parallel)
        assert within == model.moment(inner)*model.moment(perpendicular)
        def values(points):
            pair = lambda i, j: model.moment([points[i], points[j]])
            w = (pair(0, 1)*pair(2, 3)+pair(0, 2)*pair(1, 3)+pair(0, 3)*pair(1, 2))/within
            observed = model.moment(points)/within
            assert w >= observed
            return observed, w, w-observed
        f1, w1, d1 = values(inner+parallel)
        f0, w0, d0 = values(inner+perpendicular)
        g = lambda x, y: model.moment([(0, 0), (x, y)])
        assert w1-w0 == (g(R-n, 0)**2+g(R+n, 0)**2-2*g(n, R)**2)/within
        assert f1-f0-(w1-w0) == d0-d1
        return f1-f0, w1-w0, d0, d1

    near, far = geometry(1, 3), geometry(1, 2)
    for b in [Fraction(0), Fraction(1, 3), Fraction(9, 8)]:
        q1, qw1, d10, d11 = near
        q2, qw2, d20, d21 = far
        rhs = q1-b*q2-(qw1-b*qw2)
        assert d10+b*d21-rhs == d11+b*d20 >= 0
    return {"graph": "7 by 7 periodic square Ising graph",
            "edge_weight_equal_over_unequal": 2,
            "comparison_scale_pairs": [[1, 3], [1, 2]],
            "positive_perpendicular_deficits": [str(near[2]), str(far[2])],
            "corrected_inequalities_checked": 3}


if __name__ == "__main__":
    print(json.dumps({"status": "pass", "angular": angular_checks(),
                      "finite_ising": finite_ising()}, indent=2))
