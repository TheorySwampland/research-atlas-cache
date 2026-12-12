"""Rational inequalities in ward.md. Run with uv run --no-project python ward.py."""

from dataclasses import dataclass
from fractions import Fraction as F


@dataclass(frozen=True)
class I:
    lo: F
    hi: F

    def __init__(self, lo, hi=None):
        object.__setattr__(self, "lo", F(lo))
        object.__setattr__(self, "hi", F(lo if hi is None else hi))
        assert self.lo <= self.hi

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __add__(self, other):
        a = box(other)
        return I(self.lo + a.lo, self.hi + a.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-box(other))

    def __rsub__(self, other):
        return box(other) - self

    def __mul__(self, other):
        a = box(other)
        p = [x * y for x in (self.lo, self.hi) for y in (a.lo, a.hi)]
        return I(min(p), max(p))

    __rmul__ = __mul__

    def __truediv__(self, other):
        a = box(other)
        assert a.lo * a.hi > 0
        return self * I(1 / a.hi, 1 / a.lo)

    def __rtruediv__(self, other):
        return box(other) / self

    def __pow__(self, n):
        assert type(n) is int and n >= 0
        if not n:
            return I(1)
        values = [self.lo**n, self.hi**n]
        if self.lo < 0 < self.hi and n % 2 == 0:
            values.append(F(0))
        return I(min(values), max(values))

    def report(self):
        n = 10**9
        return (self.lo * n // 1, -(-self.hi * n // 1))


def box(a):
    return a if isinstance(a, I) else I(a)


root = I("1.41421356237309", "1.41421356237310")
assert root.lo**2 < 2 < root.hi**2
r = 3 - 2 * root
x = I("0.51814", "0.51816")
e = I("1.41260", "1.41265")
lam = F("1.0519")
q, a = F("7.43"), F("0.915")
s = root * x
b = root / 4
p = (3 - a) * b


def weight(energy, spin):
    k = energy - s
    j = spin * (spin + 1)
    return (k * (q - k**2 + p * energy + a * j / 2)
            + (1 - a) * energy / 8 - a * b * j)


# A polynomial in the angular variable is stored in the Legendre basis.
def combine(*terms):
    ret = {}
    for factor, poly in terms:
        for j, v in poly.items():
            ret[j] = ret.get(j, I(0)) + factor * v
    return ret


def times_z(poly):
    ret = {}
    for j, v in poly.items():
        ret[j + 1] = ret.get(j + 1, I(0)) + F(j + 1, 2 * j + 1) * v
        if j:
            ret[j - 1] = ret.get(j - 1, I(0)) + F(j, 2 * j + 1) * v
    return ret


def chebyshev(poly, n, second):
    u = poly
    v = combine((2 if second else 1, times_z(poly)))
    for _ in range(n):
        u, v = v, combine((2, times_z(v)), (-1, u))
    return u


def raise_level(poly, energy, m):
    deriv = combine((1, times_z({j: j * v for j, v in poly.items()})),
                    (-1, {j - 1: j * v for j, v in poly.items() if j}))
    return combine((4 * energy, chebyshev(poly, 2 * m, False)),
                   (2 * energy, poly),
                   (4, chebyshev(deriv, 2 * m - 1, True)))


def partial(delta, ell, depth):
    poly = [{ell: I(1)}]
    for n in range(1, depth + 1):
        num = combine(*[(1, raise_level(poly[j], delta + 2 * j, n - j))
                        for j in range(n)])
        stage = {}
        for spin, v in num.items():
            den = 2 * n * (2 * delta + 2 * n - 3) + spin * (spin + 1) - ell * (ell + 1)
            assert box(den).lo > 0
            stage[spin] = v / den
        poly.append(stage)
    return sum(r**(2 * n) * sum(v * weight(delta + 2 * n, j) for j, v in pts.items())
               for n, pts in enumerate(poly))


def verify():
    assert s.hi < F("0.734") and p.hi < F("0.738")
    t = F("3.82")
    assert (weight(t, 0) + r**2 * (F(4, 21) * weight(t + 2, 0)
            + F("1.056") * weight(t + 2, 2))).hi < 0
    assert (weight(F(5), 4) + r**2 * (F(5, 11) * weight(F(7), 4)
            + F(6, 11) * weight(F(7), 6))).hi < 0
    for t, j in [(4, 0), (F("4.5"), 2), (F("5.5"), 4)]:
        assert weight(t, j).hi < 0
    # Bound (4r)^e by raising positive rationals to integer powers.
    power = F("0.58756")
    assert (4 * r.hi)**e.lo.numerator < power**e.lo.denominator
    ident = weight(F(0), 0)
    scalar = partial(e, 0, 4)
    stress = partial(I(3), 2, 4)
    c0 = ident + lam**2 * power * scalar
    norm = (4 * r)**3 * x**2 * stress
    for name, val in (("identity", ident), ("scalar block", scalar),
                      ("stress block", stress), ("constant", c0), ("stress", norm)):
        print(name, val.report(), "in units of 1e-9")
    assert c0.hi < -F("1.28973") and 0 < norm.lo < norm.hi < F("1.23288")
    assert (-norm / c0).hi < F(239, 250)
    print("upper", (-norm / c0).report(), "in units of 1e-9")
    verify_interpolation()


def shifted(f, n):
    # Exact polynomial at t = 1/25 + u in the monomial basis via forward differences.
    values = [f(F(1, 25) + i) for i in range(n + 1)]
    coef = [F(0)] * (n + 1)
    mult = [1]
    fac = 1
    while values:
        for i, v in enumerate(mult):
            coef[i] += v * values[0] / fac
        values = [v - u for u, v in zip(values, values[1:])]
        fac *= len(mult)
        mult = [u - (len(mult) - 1) * v for u, v in zip([0] + mult, mult + [0])]
    return coef


def ratio_margin(t, second):
    u, y = F(15, 16) - 3*t/4, F(5, 2) - t
    z = 2-u if second else F(17, 16) - 5*t/4
    m, n = ((1+2*t)**2, (1-t)*(1-2*t/3)) if second else (1, 1)
    return 7*m*u*(y*y-z*z) - 6*n*z*(y*y-u*u)


def verify_interpolation():
    # Degree at most 3 for W, 5 for bV.
    for second in (False, True):
        c = shifted(lambda t: ratio_margin(t, second), 5 if second else 3)
        assert c[0] > 0
        assert c[1] + sum(min(F(0), v) * F(21, 100)**(j-1)
                          for j, v in enumerate(c) if j >= 2) > 0
    t = F(1, 25)
    d = F(7, 4) * (F(1, 4)-t)
    loss = F(484, 49)*(t*t/16 - t**3/8 + (d**3/3 + d**4/2 + d**5/5)/144)
    assert loss == F(27708472527483, 10035200000000000)
    assert loss < F(11, 250) * F(63, 1000)
    print("sphere loss <", loss, "< (11/250) (63/1000)")


if __name__ == "__main__":
    verify()
