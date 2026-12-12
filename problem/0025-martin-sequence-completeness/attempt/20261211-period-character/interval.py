"""Rational enclosures from the ordinary MZV expressions in Panzer--Schnetz.
No input is read from the decimal columns. No sixth-root evaluation is used.
"""

import itertools
from fractions import Fraction as Q
from math import prod


class I:
    def __init__(self, a, b=None):
        self.a = Q(a)
        self.b = self.a if b is None else Q(b)
        assert self.a <= self.b

    def __add__(self, x):
        if not isinstance(x, I):
            x = I(x)
        return I(self.a + x.a, self.b + x.b)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.b, -self.a)

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return -self + x

    def __mul__(self, x):
        if not isinstance(x, I):
            x = I(x)
        z = (self.a * x.a, self.a * x.b, self.b * x.a, self.b * x.b)
        return I(min(z), max(z))

    __rmul__ = __mul__

    def __pow__(self, e):
        return prod([self] * e)

    def bound(self, k=1000):
        return self.a * k // 1, -((-self.b * k) // 1)


def atan_inverse(t):
    # 20 terms through the negative term and the first omitted positive one
    y = sum(Q((-1) ** i, (2 * i + 1) * t ** (2 * i + 1)) for i in range(20))
    return I(y, y + Q(1, 41 * t**41))


def zeta(*indices):
    # sum over N >= n1 > ... > nd >= 1. Directed rounding for every addition.
    N = 1024
    scale = 10**20
    d = len(indices)
    lo = [0] * d + [scale]
    hi = lo.copy()
    for n in range(1, N + 1):
        for j, w in enumerate(indices):
            k = n**w
            lo[j] += lo[j + 1] // k
            hi[j] += (hi[j + 1] + k - 1) // k
    w = indices[0]
    assert min(indices) >= 3
    tail = Q(2 ** (d - 1), (w - 1) * N ** (w - 1))
    return I(Q(lo[0], scale), Q(hi[0], scale) + tail)


def periods():
    p = 16 * atan_inverse(5) - 4 * atan_inverse(239)
    a, b, c, d, e = [zeta(i) for i in (3, 5, 7, 9, 11)]
    u, v = zeta(5, 3), zeta(5, 3, 3)
    t = Q(432, 5) * u - Q(58, 2625) * p**8 + 252 * a * b
    z = {
        "unit": I(1),
        "31": 6 * a,
        "41": 20 * b,
        "51": Q(441, 8) * c,
        "31*31": (6 * a) ** 2,
        "61": 168 * d,
        "62": Q(1063, 9) * d + 8 * a**3,
        "63": t,
        "64": 12 * 6 * a * 20 * b - 16 * t,
        "31*41": 6 * a * 20 * b,
        "71": Q(33759, 64) * e,
        "72": -Q(195379, 192) * e
        + 18 * v
        - Q(1, 21) * p**6 * b
        + Q(3, 5) * p**4 * c
        + 135 * p**2 * d
        + 35 * a**2 * b,
        "73": -Q(960211, 240) * e
        + Q(288, 5) * v
        - Q(16, 105) * p**6 * b
        + Q(48, 25) * p**4 * c
        + 432 * p**2 * d
        + 20 * a**2 * b,
        "74": 420 * a * c - 200 * b**2,
        "75": -189 * a * c + 450 * b**2,
        "76": Q(502247, 64) * e
        - 102 * v
        + Q(17, 63) * p**6 * b
        - Q(17, 5) * p**4 * c
        - 765 * p**2 * d
        + 35 * a**2 * b,
        "78": Q(2756439, 20) * e
        + Q(3024, 5) * a * u
        - Q(9144, 5) * v
        + Q(508, 105) * p**6 * b
        - Q(1524, 25) * p**4 * c
        - 13716 * p**2 * d
        + 560 * a**2 * b
        - Q(58, 375) * p**8 * a,
        "79": Q(4136619, 160) * e
        + Q(1512, 5) * a * u
        - Q(3381, 10) * v
        + Q(161, 180) * p**6 * b
        - Q(1127, 100) * p**4 * c
        - Q(10143, 4) * p**2 * d
        + Q(1365, 4) * a**2 * b
        - Q(29, 375) * p**8 * a,
        "31*51": 6 * a * Q(441, 8) * c,
        "41*41": (20 * b) ** 2,
        "31^3": (6 * a) ** 3,
    }
    z["711"] = I(
        (z["75"] - (z["74"] - z["78"]) * Q(1, 2)).a,
        (z["74"] + z["78"] - z["75"] - Q(26087, 2592)).b,
    )
    return z


if __name__ == "__main__":
    z = periods()
    seq = sorted(z, key=lambda name: z[name].a)
    for key in seq:
        print(key, *z[key].bound())
    for j, k in itertools.pairwise(seq):
        assert z[j].b < z[k].a
    assert (z["73"] ** 2 * z["78"]).a > (z["41"] ** 2 * z["79"] ** 2).b
    assert 199 < z["711"].a and z["711"].b < 213
