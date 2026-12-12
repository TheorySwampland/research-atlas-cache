"""Verify root.md (10) against literal boundary pairings as polynomial identities."""

from fractions import Fraction
from itertools import product
from math import comb, factorial

from arc import triangle_factor
from response import boundary


def formulas(r, s, t):
    from sympy import Poly, symbols

    c = comb(2 * r, r)
    d = [comb(r, i) for i in range(r + 1)]

    def average(m, g):
        p = Poly(g, lam)
        assert p.degree() <= 2 * r
        return sum(
            Fraction(comb(m, j) * comb(2 * r - m, k - j), comb(2 * r, k))
            * s ** (k - j)
            * t**j
            * coef
            for (k,), coef in p.terms()
            for j in range(k + 1)
        )

    def weight(i):
        return sum(
            d[j] ** 2 * comb(i + j, i) * comb(2 * r - i - j, r - i)
            for j in range(r + 1)
        )

    def K(i, s, t):
        return sum(
            comb(i, b)
            * comb(r - i, a)
            * d[i + a - b]
            * triangle_factor(r, (a, b, 0))
            * lam ** (i + a - b)
            * s**b
            * t ** (r - i - a)
            for a in range(r - i + 1)
            for b in range(i + 1)
        )

    def Q(i):
        m = (lam + s * x) * (1 + y)
        n = (lam + t * y) * (1 + x)
        g = (
            m**i
            * n ** (r - i)
            * (n + lam * u + t * x * y * v) ** i
            * (m + lam * u + s * x * y * v) ** (r - i)
        )
        return sum(
            comb(r, h) * comb(r - h, k) * a
            for (p, q, h, k), a in Poly(g, x, y, u, v).terms()
            if p == q == r and h + k <= r
        )

    lam, x, y, u, v = symbols("lam x y u v")
    R = range(r + 1)
    left = sum(d[i] ** 2 * weight(i) * average(r, Q(i)) for i in R)
    right = sum(
        d[i] ** 2 * d[j] ** 2 * average(i + j, K(i, s, t) * K(r - j, t, s))
        for i, j in product(R, repeat=2)
    )
    factor = c**2 * factorial(r) ** 12 // factorial(2 * r)
    return (factor * left).expand(), (factor * right).expand()


def verify(r):
    from sympy import symbols

    s, t = symbols("s t")
    for label, poly in zip([31, 35], formulas(r, s, t)):
        expected = sum(
            w * s**a * t**b for (k, a, b), w in boundary(label, r).items() if k == 0
        )
        assert (poly - expected).expand() == 0
        print(label, r, poly)


if __name__ == "__main__":
    for i in (1, 2):
        verify(i)
