"""Exact finite Fock checks for the tower norm bounds."""

from math import comb, factorial
import json

import sympy as sp

from verify_tower_crossing import act, energy, ordered, physical_norm


ground = (0, 0, 0)


def ground_entry(p, n):
    def middle(k):
        return sum(comb(k-1, j)*comb(k, j)**2 for j in range(k))
    return 1 + sum(comb(p, k)*comb(n, k)*middle(k)
                   for k in range(1, min(p, n)+1))


ground_checks = 0
for p in range(1, 5):
    jets = (ground,)*p
    for n in range(6):
        v = (ground,)*n
        forward, reverse = 0, 0
        for a in range(p):
            first = (jets, -p+a, False)
            second = (jets, -a, True)
            stencil = (-1)**a*comb(p-1, a)
            forward += stencil*ordered(second, first, v)[0][v]
            reverse += stencil*ordered(first, second, v)[0][v]
        expected = ground_entry(p, n)
        assert forward == factorial(p)*expected
        assert reverse == factorial(p)*(expected-1)
        ground_checks += 1

# Gaussian bound on a selected external mode i=1 in the ground tower,
# with physical input/output modes n=0,1. Keeping both legs within
# these modes makes coefficient extraction a finite polynomial.
x, y0, y1, z0, z1 = sp.symbols("x y0 y1 z0 z1")
lower = y0*z0+y1*z1
create = x*z1
annih = x*(y0+2*y1)
poly = sp.Poly(sum((lower+create+annih)**k/sp.factorial(k) for k in range(4)),
               x, y0, y1, z0, z1)
jet = (0, 0, 1)
first_modes = [tuple([ground]*a+[jet]*b) for a in range(3) for b in range(3-a)]
vertex_checks = 0
for p in range(1, 3):
    jets = (jet,)*p
    for u in first_modes:
        for v in first_modes:
            if p+len(u)+len(v) > 6:
                continue
            power2 = energy(v)-energy(u)-energy(jets)
            if power2 % 2:
                continue
            coefficient = act(jets, power2//2, False, u).get(v, 0)
            value_squared = sp.Rational(coefficient**2*physical_norm(v),
                                        physical_norm(u)*physical_norm(jets))
            degrees = (p, u.count(ground), u.count(jet), v.count(ground), v.count(jet))
            upper = poly.coeff_monomial(degrees)**2*sp.prod(factorial(k) for k in degrees)
            assert upper >= value_squared
            vertex_checks += 1

print(json.dumps({"status": "pass", "ground_diagonal_checks": ground_checks,
                  "individual_vertex_bounds": vertex_checks,
                  "balanced_forward_diagonal": {str(p): ground_entry(p,p)
                                                for p in (1, 2, 3, 4, 8, 16)}}, indent=2))
