"""Exact certificate for the 3 x 3 matrix in reduction.md.

Run with uv run --with sympy python -B minor.py.
"""

import sympy as sp

a, b, c = variables = sp.symbols("a b c")
x, y, z = sp.symbols("x y z")


def spectral_square(linear_form):
    """Encode a squared linear form as a symmetric matrix."""
    g = sp.Matrix([sp.cancel(sp.diff(linear_form, var)) for var in (x, y, z)])
    return g * g.T


def certificate():
    if not __debug__:
        raise RuntimeError("Run without Python optimization to enable certificate checks.")
    u = (a * b - 1) / (a * b + 1)
    v = (a - b) / (a + b)
    r = (c * (a * b + 1) - (a + b)) / (c * (a * b + 1) + (a + b))
    r0 = (a * b + 1 - a - b) / (a * b + 1 + a + b)
    variance_plus = sp.factor(1 - u**2)
    variance_minus = sp.factor(1 - v**2)
    t = sp.factor(((1 + r) * variance_plus + (1 - r) * variance_minus) / 2)
    dt = (u**2 - v**2) * x / 2 - u * (y + z) - v * (y - z)
    matrix = (
        sp.factor((1 / t - 1 / variance_plus) / (2 * (1 + r)))
        * spectral_square(y + z - u * x)
        + sp.factor((1 / t - 1 / variance_minus) / (2 * (1 - r)))
        * spectral_square(y - z + v * x)
        + spectral_square(dt) / (2 * t**2)
        + sp.diag(2 * r0**2 / (1 - r0**2) ** 2, -(a - 1 / a) ** 2 / 8, -(b - 1 / b) ** 2 / 8)
    ).applyfunc(sp.factor)
    factor = (a**2 - 1) * (b**2 - 1) * (c**2 - 1) / (16 * a * b * c * (a*b + a*c + b*c + 1)**2)
    scale = sp.diag((a + b) * (a * b + 1), a, b)
    poly = (scale * matrix * scale / factor).applyfunc(sp.cancel)
    assert poly == poly.T
    A, D, E, _, B, F, _, _, C = (sp.Poly(f, *variables, domain=sp.ZZ) for f in poly)
    minors = (B, B*C - F**2, A*B*C - A*F**2 - B*E**2 - C*D**2 + 2*D*E*F)
    expected = ((48, 1, 60), (241, 2, 25712), (488, 8, 14114240))
    for order, (det, summary) in enumerate(zip(minors, expected), start=1):
        shifted = det.shift_list([1, 1, 1])
        assert shifted.TC() >= 0 and all(k > 0 for k in shifted.coeffs())
        coeffs = shifted.coeffs()
        assert (len(coeffs), min(coeffs), max(coeffs)) == summary
        print(order, *summary)


if __name__ == "__main__":
    certificate()
