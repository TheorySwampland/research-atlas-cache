"""Exact mixed susceptibility and crossed Wick comparison on a four-layer Ising slab."""

from collections import Counter
from fractions import Fraction
from functools import cache
import json

import sympy as sp


def packet(x, y, weights):
    bit = 1 << ((x % 3) + 3*(y % 3))
    return Counter({(bit, 0): weights[0], (0, bit): weights[1]})


def multiply(left, right):
    result = Counter()
    for (a, b), v in left.items():
        for (c, d), w in right.items():
            result[a ^ c, b ^ d] += v*w
    return result


def subtract(left, right):
    result = left.copy()
    result.subtract(right)
    return result


class Slab:
    """3x3 transverse torus, four open time layers, middle-plane reflection."""

    def __init__(self, layer_weight, vertical_weight):
        self.layer_weight = layer_weight
        vertical = Fraction(vertical_weight)
        self.vertical_equal = vertical.numerator
        self.vertical_unequal = vertical.denominator
        self.size = 512
        edges = [(x+3*y, (x+1) % 3+3*y) for x in range(3) for y in range(3)]
        edges += [(x+3*y, x+3*((y+1) % 3)) for x in range(3) for y in range(3)]
        horizontal = Fraction(layer_weight)
        self.weights = []
        for row in range(self.size):
            equal = sum(((row >> i) ^ (row >> j)) & 1 == 0 for i,j in edges)
            self.weights.append(horizontal.numerator**equal *
                                horizontal.denominator**(len(edges)-equal))

    def transfer(self, array):
        array = list(array)
        for bit in range(9):
            gap = 1 << bit
            for start in range(0, self.size, 2*gap):
                for i in range(start, start+gap):
                    j = i+gap
                    a, b = array[i], array[j]
                    array[i] = self.vertical_equal*a+self.vertical_unequal*b
                    array[j] = self.vertical_unequal*a+self.vertical_equal*b
        return array

    @cache
    def deeper_moment(self, mask):
        return self.transfer([w*(-1)**((row & mask).bit_count())
                              for row, w in enumerate(self.weights)])

    def boundary(self, polynomial):
        vector = [0]*self.size
        for (i,j), coefficient in polynomial.items():
            if not coefficient:
                continue
            deeper = self.deeper_moment(i)
            for row in range(self.size):
                vector[row] += coefficient*(-1)**((row & j).bit_count())*deeper[row]
        return [x*w for x, w in zip(vector, self.weights)]

    def raw(self, left, right):
        return sum(v*w for v,w in zip(self.boundary(left), self.transfer(self.boundary(right))))


def run_slab(layer_weight, vertical_weight):
    slab = Slab(layer_weight, vertical_weight)
    one = Counter({(0,0): 1})
    partition = slab.raw(one, one)
    def inner(a,b):
        return Fraction(slab.raw(a,b), partition)

    def occupation_pairs(weights):
        x, mx, y, my = [packet(a,b,weights) for a,b in ((1,0),(-1,0),(0,1),(0,-1))]
        return multiply(x,mx), multiply(y,my)

    # On a transverse period-three torus the packets have disjoint
    # two-site supports in time. Antipodes in each plane are joined by
    # an ordinary nearest-neighbor bond across the periodic boundary.
    x, mx, y, my = [packet(a,b,(1,2)) for a,b in ((1,0),(-1,0),(0,1),(0,-1))]
    px, py = multiply(x,mx), multiply(y,my)
    quadrupole = subtract(px,py)
    within = inner(px,one)
    assert within == inner(py,one) and inner(quadrupole,one) == 0
    g0, g2, gd = inner(x,x), inner(x,mx), inner(x,y)
    assert gd == inner(x,my) == inner(mx,y)
    w_parallel = within**2+g0**2+g2**2
    w_perp = within**2+2*gd**2
    d_parallel = w_parallel-inner(px,px)
    d_perp = w_perp-inner(px,py)
    background = 2*(w_parallel-w_perp)
    q = inner(quadrupole,quadrupole)
    assert min(d_parallel,d_perp,background,q) >= 0
    assert q-background == 2*(d_perp-d_parallel)

    # Recover the Fourier square without complex arithmetic: if K(z)
    # is the squared cross-layer two-point kernel, the circulant
    # quadratic form on cos(rx)-cos(ry) has coefficients +/-1/2.
    points = [(1,0),(-1,0),(0,1),(0,-1)]
    signs = [1,1,-1,-1]
    h = [packet(a,b,(1,2)) for a,b in points]
    var = sum(signs[i]*signs[j]*inner(h[i],h[j])**2/4
              for i in range(4) for j in range(4))
    assert 2*var == background

    probes = [subtract(*occupation_pairs(weights)) for weights in [(1,0),(0,1)]]
    mixed = sp.Matrix([inner(quadrupole, b) for b in probes])
    gram = sp.Matrix([[inner(b,c) for c in probes] for b in probes])
    assert gram.det()>0 and all(gram[i,i]>0 for i in range(2))
    projection = (mixed.T*gram.inv()*mixed)[0]
    one_probe = max(mixed[i]**2/gram[i,i] for i in range(2))
    assert q >= projection >= one_probe >=0
    assert d_perp >= (projection-background)/2

    # Exact anisotropic coupling derivative: e^{t(B_x−B_y)} on the
    # upper layer equals (1+X B_x)(1−X B_y) times a common scalar,
    # X=tanh t. Its normalizing derivative vanishes by the rotation.
    for k, weights in enumerate([(1,0),(0,1)]):
        bx, by = occupation_pairs(weights)
        z_plus = inner(one,bx) - inner(one,by)
        derivative = inner(px,bx)-inner(px,by)-inner(px,one)*z_plus
        assert z_plus==0 and mixed[k]==2*derivative

    # Constants disappear from the second positive form
    # E[BC] - E[B Theta C] = E[(B-Theta B)(C-Theta C)]/2.
    scalar = px+py
    scalar_probes = [sum(occupation_pairs(weights), Counter())
                     for weights in [(1,0),(0,1)]]
    def plain(a,b):
        return inner(multiply(a,b),one)
    def difference(a,b):
        return plain(a,b)-inner(a,b)
    scalar_same = plain(scalar,scalar)-4*within**2
    scalar_crossed = inner(scalar,scalar)-4*within**2
    energy_difference = sp.Matrix([[difference(a,b) for b in scalar_probes]
                                   for a in scalar_probes])
    mixed_difference = sp.Matrix([difference(scalar,b) for b in scalar_probes])
    assert energy_difference.det()>0 and energy_difference[0,0]>0
    for i, probe in enumerate(scalar_probes):
        # The two normalized coupling derivatives have equal disconnected parts.
        assert mixed_difference[i] == 2*(plain(px,probe)-inner(px,probe))
    recovery = (mixed_difference.T*energy_difference.inv()*mixed_difference)[0]
    assert scalar_same-recovery >= scalar_crossed >= 0
    assert 2*gd**2+(q-scalar_crossed)/4 == d_perp
    same_packet = plain(x,x)
    mass = 3
    spin_cap = 4*mass**2*same_packet-4*within**2
    same_diagonal = plain(x,y)
    wick_cap = 2*(same_packet**2+within**2+2*same_diagonal**2)
    assert min(spin_cap,wick_cap)>=scalar_same
    def two_sided(cap):
        return max(0,2*gd**2+(projection-cap+recovery)/4)/w_perp
    exact_test = two_sided(scalar_same)
    cap_test = two_sided(min(spin_cap,wick_cap))
    assert 0 <= cap_test <= exact_test <= d_perp/w_perp

    cap_base = min(spin_cap,wick_cap)
    return {"horizontal_equal_spin_weight": str(layer_weight), "vertical_equal_spin_weight": str(vertical_weight),
            "strictly_positive_mixed_response": bool(any(v!=0 for v in mixed)),
            "projected_contrast_over_full": str(projection/q),
            "full_contrast_over_wick_background": str(q/background),
            "lower_bound_over_wick_perpendicular": str(max(0,projection-background)/(2*w_perp)),
            "two_sided_lower_bound_over_wick": str(exact_test),
            "two_sided_lower_bound_with_two_point_cap": str(cap_test),
            "tighter_two_point_cap": "spin" if spin_cap < wick_cap else "Wick",
            "two_sided_lower_bound_with_wick_cap": str(two_sided(wick_cap)),
            "two_point_cap_without_either_probe": str(max(0,2*gd**2-cap_base/4)/w_perp),
            "two_point_cap_with_only_quadrupole_probe": str(max(0,2*gd**2+(projection-cap_base)/4)/w_perp),
            "two_point_cap_with_only_scalar_probes": str(max(0,2*gd**2+(recovery-cap_base)/4)/w_perp),
            "bound_without_scalar_probes_with_exact_same_side_variance":
                str(max(0,2*gd**2+(projection-scalar_same)/4)/w_perp),
            "actual_deficit_over_wick_perpendicular": str(d_perp/w_perp)}


def check_continuum():
    a, s, b, t, p = sp.symbols("a s b t p", positive=True)
    ratio = b/(a**2+(s+b)**2/4)
    assert sp.simplify(sp.diff(ratio,b)*4*(a**2+(s+b)**2/4)**2-(4*a**2+s**2-b**2))==0
    optimum = sp.sqrt(s**2+4*a**2)
    assert sp.simplify(ratio.subs(b,optimum)-2/(s+optimum))==0
    # The positive second finite difference is bounded by step² max f''.
    f = (1+t)**(-p)
    assert sp.simplify(f.diff(t,2)-p*(p+1)*(1+t)**(-p-2)) == 0
    return {"optimal_probe_separation": "sqrt(s^2+4a^2)",
            "quadrupole_regression_checked": True}


if __name__=="__main__":
    weights = ((2,2), (2,3), (3,2), (Fraction(3,2),Fraction(5,2)),
               (Fraction(5,3),Fraction(7,4)))
    slabs = [run_slab(h,v) for h,v in weights]
    diagnostic = slabs[-1]
    assert all(Fraction(row["two_sided_lower_bound_with_two_point_cap"])>0 for row in slabs)
    assert Fraction(diagnostic["two_point_cap_with_only_quadrupole_probe"]) == 0
    assert Fraction(diagnostic["two_point_cap_with_only_scalar_probes"]) == 0
    print(json.dumps({"status":"pass","graph":"3x3x4 periodic-transverse ferromagnetic Ising slab",
                      "slabs":slabs,
                      "continuum":check_continuum()},indent=2))
