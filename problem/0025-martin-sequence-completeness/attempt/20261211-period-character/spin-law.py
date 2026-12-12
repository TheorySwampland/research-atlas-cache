"""Exact rational identities in spin-law.md. Run using uv run --with sympy python -B spin-law.py."""

from sympy import cancel, symbols

r, x, y = symbols("r x y")
n = x + y
delta = x - y


def forms(a, b, c, d, e, f):
    return (
        2 * (r - 1) * a + (2 * r + 1) * b - r**2,
        r * c - (r - 1) * a - r * b,
        2 * r * (2 * r - 1) * d + 2 * (2 * r - 1) * e + f - r**4 - 2 * r**3 - 2 * r * a,
    )


def divergence(poly):
    return (r - x) ** 2 * poly / n**2 - x**2 * (n - r) ** 2 * poly.subs(x, x - 1) / (
        n**2 * (n - 1) ** 2
    )


def certificate():
    z = delta**2 / n**2
    p = (delta**2 - n) / (n * (n - 1))
    k = 2 * r - n
    h = n - r
    a = r + r * (r - 1) * p
    b = r**2 * z
    c = k + h * z
    e = r**2 * (k * z + h * p**2)
    f = a**2
    d = k**2 + 2 * k * h * z + h + h * (h - 1) * p**2
    polys = (
        -2 * n * (2 * r * delta + n),
        2 * n * (r * delta + n),
        8 * r * ((r - 1) * n**2 + (r - 2 * n) * x * y),
    )
    for poly, target in zip(polys, forms(a, b, c, d, e, f)):
        value = divergence(poly)
        assert cancel(target - value - value.xreplace({x: y, y: x})) == 0


def variance():
    a, b, c, d, e, f = symbols("a b c d e f")
    u = (a - r) / (r * (r - 1))
    left = (
        4 * r
        + (r - 1) / (2 * r - 1) * (-2 * r + 2 * r * (r - 1) * u**2 + 2 * a**2 / r**2)
        + r
        / (2 * r - 1)
        * (c + b / r + u * (b - c + (r - 1) * b / r) + 2 * a * b / r**2)
    )
    right = (
        2 * (d - c**2)
        + 2 * (e - b * c) / r
        + 2 * r
        + (f + a**2 - 2 * b**2 - 4 * r * a + 2 * r**2) / (r * (2 * r - 1))
    )
    result = ((5 * r - 2) * a**2 - (2 * r**3 + 4 * r**2) * a + 13 * r**5 + 6 * r**4) / (
        r**2 * (2 * r - 1) * (2 * r + 1)
    )

    def reduce(expr):
        return cancel(
            expr.subs(c, ((r - 1) * a + r * b) / r).subs(
                b, (r**2 - 2 * (r - 1) * a) / (2 * r + 1)
            )
        )

    assert reduce(left - result) == 0
    assert reduce(left - right + forms(a, b, c, d, e, f)[2] / (r * (2 * r - 1))) == 0


if __name__ == "__main__":
    certificate()
    variance()
    print("Three finite-difference certificates and both variance identities verified.")
