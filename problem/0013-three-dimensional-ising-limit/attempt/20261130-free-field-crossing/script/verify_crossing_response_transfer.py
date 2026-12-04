"""Exact four-window sign bookkeeping and certified continuum calibration."""

from dataclasses import dataclass
from fractions import Fraction as F
import json
from math import prod

import numpy as np
from sympy import integer_nthroot


def coefficient_checks():
    out = []
    for n in range(2, 7):
        b = [F(1)]
        for j in range(1, n):
            new = b+[F(0)]
            for i, v in enumerate(b):
                new[i+1] -= v/2**(2*j)
            b = new
        def eval_at(x):
            return sum(c*x**i for i, c in enumerate(b))
        assert all(eval_at(2**(2*j)) == 0 for j in range(1, n))
        # First nonzero Fourier power and Ward simple zero.
        assert eval_at(2**(2*n)) != 0
        derivative = sum(i*c*4**(i-1) for i, c in enumerate(b) if i)
        assert -4*derivative == prod(1-F(1, 2**(2*j-2)) for j in range(2, n))
        out.append({"radii": n, "first_unremoved_Wick_norm_power": 4*n,
                    "near_unitarity_deficit_power": str(2+F(3, n-1))})
    return out


def finite_cross():
    # Two reflected planar plus signs of radius two; all present bonds
    # (including the vertical reflection bonds) have equal-spin weight 2.
    states = np.arange(512, dtype=np.int64)
    spin = 1-2*((states[:, None] >> np.arange(9)) & 1)
    edges = [(0, 1+2*r) for r in range(4)]+[(1+2*r, 2+2*r) for r in range(4)]
    equal = sum(spin[:,a] == spin[:,b] for a, b in edges)
    weights = 2**equal
    ham = np.array([i.bit_count() for i in range(512)])
    K = weights[:, None] * 2**(9-ham[states[:,None] ^ states[None,:]]) * weights[None, :]
    Z = int(K.sum())
    # For the observables below integer contractions fit signed int64:
    # Z <= 2^(18+25) and the largest absolute observable product <= 256.
    assert Z <= 2**43
    def H(u, v):
        return F(int(u @ K @ v), Z)
    one = np.ones(512, dtype=np.int64)
    pair = [(1,3), (5,7), (2,4), (6,8)]
    P = [spin[:,i]*spin[:,j] for i, j in pair]
    J = [F(1), -F(1), -F(1,4), F(1,4)]
    odd = spin[:,0]*(spin[:,1]+spin[:,3]-spin[:,5]-spin[:,7])
    R = sum(c*H(u, odd) for c, u in zip(J, P))
    Pi = R*R/H(odd, odd)
    def W(a, b, c, d):
        return H(a*b, one)*H(one, c*d)+H(a,c)*H(b,d)+H(a,d)*H(b,c)
    M, qq, opposite = F(0), F(0), F(0)
    for i, (a, b) in enumerate(pair):
        for j, (c, d) in enumerate(pair):
            cross = H(P[i], P[j])
            wick = W(spin[:,a], spin[:,b], spin[:,c], spin[:,d])
            assert wick >= cross
            qq += J[i]*J[j]*cross
            M += J[i]*J[j]*wick
            if J[i] > 0 > J[j]:
                opposite += -J[i]*J[j]*(wick-cross)
    # Double each window to evaluate its rational weights with integers.
    A,B,C,D = (2*spin[:,a]+spin[:,b] for a,b in [(1,6),(3,8),(5,2),(7,4)])
    WF = W(A,B,C,D)/16
    DF = WF-H(A*B,C*D)/16
    assert R != 0 and 0 < Pi <= qq and M >= 0
    assert DF >= opposite >= max(0, qq-M)/2 >= max(0, Pi-M)/2
    return {"graph": "two reflected radius-two cross-shaped slices, 18 spins",
            "ordinary_transverse_and_vertical_equal_spin_weight": 2,
            "all_configurations": 2**18, "partition": Z,
            "odd_bond_projection": str(Pi), "Wick_quadratic_form": str(M),
            "prescribed_four_window_true_normalized_deficit": str(DF/WF),
            "prescribed_four_window_certified_lower_bound": str(max(0, Pi-M)/(2*WF))}


@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F

    @classmethod
    def cast(cls, x):
        return x if isinstance(x, cls) else cls(F(x), F(x))

    def __add__(self, other):
        o = self.cast(other)
        return Interval(self.lo+o.lo, self.hi+o.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self+(-self.cast(other))

    def __mul__(self, other):
        o = self.cast(other)
        ends = [a*b for a in (self.lo, self.hi) for b in (o.lo, o.hi)]
        return Interval(min(ends), max(ends))

    __rmul__ = __mul__

    def __truediv__(self, other):
        o = self.cast(other)
        assert o.lo > 0
        return self*Interval(1/o.hi, 1/o.lo)

    def decimal_enclosure(self, digits=18):
        d = 10**digits
        return {"lower_numerator": (self.lo*d)//1,
                "upper_numerator": -((-self.hi*d)//1), "denominator": d}


def positive_power(x, exponent):
    """Enclose rational x^exponent using only a scaled integer nth root."""
    exponent = F(exponent)
    base = F(x)**exponent.numerator
    q, d = exponent.denominator, 10**42
    assert base > 0
    n = int(integer_nthroot((base.numerator*d**q)//base.denominator, q)[0])
    assert F(n, d)**q <= base < F(n+1, d)**q
    return Interval(F(n,d), F(n+1,d))


def continuum():
    delta, gamma, a = F(13,25), F(1,3), F(1,20)
    coefficients = [1,-1,F(-1,4),F(1,4)]
    pos = [(a,0),(0,a),(2*a,0),(0,2*a)]
    def wick(c):
        ans = Interval.cast(0)
        for (x,y), j in zip(pos, c):
            for (u,v), k in zip(pos, c):
                for sign in (-1, 1):
                    arg = 1+(x+sign*u)**2+(y+sign*v)**2
                    ans += j*k*positive_power(arg, -2*delta)
        return ans
    def projection(radii):
        ward = sum(b*positive_power(m, 3-2*delta)/(1+(m*a)**2)**3 for m,b in radii)
        return 2*gamma*positive_power(2*a, 6-4*delta)*ward*ward
    M, Pi = wick(coefficients), projection([(1,1),(2,F(-1,4))])
    one = projection([(1,1)])/wick([1,-1,0,0])
    assert M.lo > 0 and (Pi/M).lo > 2 and one.hi < F(76,100)
    # Each of the four sums contains a near packet of weight one and
    # an outer packet of weight 1/2. Reflection gap equals one.
    windows = [[(pos[i][0]*sgn, pos[i][1]*sgn, z, w)
                for i,w in zip(ids, (1,F(1,2)))]
               for ids, sgn, z in [((0,3),1,0),((0,3),-1,0),
                                   ((1,2),1,1),((1,2),-1,1)]]
    def cov(i,j):
        ans = Interval.cast(0)
        for x,y,z,w in windows[i]:
            for u,v,t,b in windows[j]:
                arg = (x-u)**2+(y-v)**2+(z-t)**2
                ans += w*b*positive_power(arg, -delta)
        return ans
    WF = sum(cov(0,i)*cov(j,k) for i,j,k in [(1,2,3),(2,1,3),(3,1,2)])
    result = (Pi-M)/(2*WF)
    assert result.lo > F(1,10**12)
    return {"delta": str(delta), "Ward_strength": str(gamma), "inner_radius_over_gap": str(a),
            "radii_ratio": 2, "lower_bounds_are_conditional_on_Ward_and_Lebowitz": True,
            "one_radius_projection_over_Wick": one.decimal_enclosure(),
            "two_radius_projection_over_Wick": (Pi/M).decimal_enclosure(),
            "two_radius_projection_minus_Wick": (Pi-M).decimal_enclosure(),
            "prescribed_four_window_normalized_lower_bound": result.decimal_enclosure()}


if __name__ == "__main__":
    print(json.dumps({"status": "pass", "coefficient_checks": coefficient_checks(),
                      "finite_ferromagnet": finite_cross(), "continuum": continuum()}, indent=2))

