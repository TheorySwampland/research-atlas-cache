"""Exact two-particle check of gas.md, through relative q^1.

Keep h, L and ell formal. Strip q^4 (-Y)^(m1+m2) for each ordered spin
pair. Compare (6), (7), and the independent word formula (2), including
the factorial and the Vandermonde sign in (8). Standard library only.
"""

from fractions import Fraction as F
from functools import cache
from itertools import product
from math import factorial, prod


# Laurent polynomials in q, s1, s2, h, L, ell. After extracting (s1 s2)^-2
# the residue targets s1 s2. All complete factors have nonnegative degrees
# si + 2 deg_q (and s1+s2+2 deg_q), so the following cuts are exact.
class Poly(dict):
    def __add__(self, other):
        out = Poly(self)
        for key, value in constant(other).items():
            out[key] = out.get(key, 0) + value
            if not out[key]:
                del out[key]
        return out

    __radd__ = __add__

    def __neg__(self):
        return Poly((k, -v) for k, v in self.items())

    def __sub__(self, other):
        return self + -other

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        out = Poly()
        for a, u in self.items():
            for b, v in constant(other).items():
                d, x, y = (a[i] + b[i] for i in range(3))
                if d > 1 or max(x, y) + 2*d > 3 or x+y+2*d > 4:
                    continue
                k = (d, x, y, *(a[i] + b[i] for i in range(3, 6)))
                out[k] = out.get(k, 0) + u*v
        return Poly((k, v) for k, v in out.items() if v)

    __rmul__ = __mul__

    def __pow__(self, n):
        return prod([self]*n, start=constant(1))


def constant(c):
    if isinstance(c, Poly):
        return c
    return Poly({(0,)*6: F(c)}) if c else Poly()


def variable(i, power=1):
    return Poly({tuple(power if i == j else 0 for j in range(6)): F(1)})


q, x, y, h, L, ell = map(variable, range(6))
s = (x, y)
poles = (variable(1, -1), variable(2, -1))


def reciprocal(k, z):
    return sum(F(1, k**(j+1)) * z**j for j in range(5))


def kernel(args):
    # Expand (1) directly as a 2 by 2 moment determinant.
    c = [constant(1)] + [constant(0)]*4
    for w in args:
        for j in range(1, 5):
            c[j] += w*c[j-1]

    def moment(k):
        return sum(a*(h**(k+j)*F(1, factorial(k+j))
                      - q*ell*h**(k+j+1)*F(1, factorial(k+j+1)))
                   for j, a in enumerate(c))

    return moment(1)*moment(3) - moment(2)**2


def spectral(m, first):
    """First-root (6) or large-root (7) integral, with prefactor (8)."""
    t = [k-u for k, u in zip(m, s)]
    inv = [reciprocal(k, u) for k, u in zip(m, s)]
    U, V = sum(poles), sum(inv)
    inner = [(k, u) for spin, u in zip(m, s) for k in range(1, spin)]
    a = sum(reciprocal(k, u) for k, u in inner)
    sign = 1 if first else -1
    # (pv)^-2, J powers, and the j=1 square. Higher j start at q^2.
    rel = -2*sum(w**2 for w in [*poles, *inv])
    rel -= F(3, 4)*(U**2+V**2)
    rel += sign*F(1, 2)*U*V - (a + F(1, 2)*(V+sign*U))**2
    rel += L*(2*a+V+sign*U) + F(1, 2)*ell*(V+sign*U) + h*a
    gamma = constant(1)
    if first:
        for k, u in inner:
            for v in s:
                gamma *= (k-u+q*reciprocal(k, u))*reciprocal(k, u-v)
        phase = (L - F(1, 2)*ell)*(x+y)
        args = [u+q*r for u, r in zip(s, poles)]
    else:
        phase = -ell*(x+y)
        args = [-q*r for r in poles]
    phase = sum(phase**j*F(1, factorial(j)) for j in range(5))
    base = (y-x)*(t[1]-t[0])*(inv[0]*inv[1])**2
    raw = base*gamma*phase*(1+q*rel)*kernel(args + [q*w for w in inv])
    return Poly(((d, 0, 0, k, l, e), -v/2)
                for (d, i, j, k, l, e), v in raw.items() if i == j == 1)


@cache
def word(m, w):
    """Coefficient of (-Y)^m, with outer integration letter first."""
    if not m:
        return constant(0) if 'Z' in w else ell**len(w)*F(1, factorial(len(w)))
    if not w:
        return constant(0)
    rhs = (word(m, w[1:]) if w[0] == 'X'
           else sum(word(i, w[1:]) for i in range(m)))
    # Invert m + d/dell on polynomials.
    out = constant(0)
    for (*_, e), v in rhs.items():
        for j in range(e+1):
            out += ell**(e-j)*F((-1)**j*factorial(e), factorial(e-j)*m**(j+1))*v
    return out


# P, dP/dtheta_0, d^2P/dtheta_0^2 at the origin from sister.md (9).
seed = ({'Z': 1},
        {'XZ': F(1, 2), 'ZX': F(1, 2), 'ZZ': 1},
        {'XXZ': F(1, 4), 'XZX': F(1, 2), 'ZXX': F(1, 4),
         'XZZ': 1, 'ZZX': 1, 'ZXZ': 1, 'ZZZ': 2})


def words(m):
    # Indices 0,1 prepend X, 2,3 append X. Products implement shuffle
    # after assigning the two ordered Fourier indices.
    def W(*ops, d=(0, 0)):
        def leg(i, left, right):
            a, b = ops.count(i)+left, ops.count(i+2)+right
            return sum(v*word(m[i], 'X'*a+w+'X'*b) for w, v in seed[d[i]].items())
        return sum((-1)**(i+j)*leg(0, i, j)*leg(1, 1-i, 1-j)
                   for i, j in product(range(2), repeat=2))

    left, right = range(2), range(2, 4)
    f = -2*sum(W(i, i) for i in range(4))
    f -= F(3, 4)*sum(W(i, j) for pair in (left, right) for i, j in product(pair, repeat=2))
    f += F(1, 2)*sum(W(i, j) for i, j in product(left, right))
    # Combine K_2 = -h^4/12 [1 + q h (sum(L_i+R_i)-ell)/2] with the phase.
    f += F(1, 2)*ell*(sum(W(i) for i in range(4)) - h*W())
    f += (2*L+h)*(W(d=(1, 0)) + W(d=(0, 1)))
    f -= W(d=(2, 0)) + 2*W(d=(1, 1)) + W(d=(0, 2))
    return -F(1, 24)*h**4*(W()+q*f)


if __name__ == '__main__':
    for i, j in [(1, 1), (1, 2), (1, 4), (2, 2), (2, 3), (3, 5)]:
        orbit = sorted({(i, j), (j, i)})
        expected = words((i, j))
        assert expected[(0, 0, 0, 4, 0, 0)] == F(i*i-i*j+j*j, 12*i**3*j**3)
        assert any(d and v for (d, *_), v in expected.items())
        for pair in orbit:
            for first in (True, False):
                diff = spectral(pair, first) - expected
                assert not diff, (pair, first, diff)
        print(f"{orbit}  (6) = (7) = (2) through relative q, {len(expected)} monomials")
