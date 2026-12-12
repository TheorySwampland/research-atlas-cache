"""Verify the symbolic divergence identity of projection.md over Z."""

from sympy import symbols


def verify():
    p, q, y, z, s, i, j = symbols("p q y z s i j")
    r = i + j
    h = s - z
    a = (p - z) * (q - s)
    b = (q - z) * (p - s)
    L = y * (1 - y) * s - (1 - y) * p * q + z * (p - y) * (q - y)
    X = p, q, y, z, s

    def f(w):
        return w * (1 - w)

    def e(x, t):
        return 2 * x * t - x * s + x * z - x - 2 * t * s - s * z + 2 * s

    wp = i**2 * b * h + j**2 * a * (q - 2 * s + z) + i * j * b * (q - s)
    wq = -(i**2) * b * (p - 2 * s + z) - j**2 * a * h - i * j * a * (p - s)
    wy = (i**2 * b - j**2 * a) * h
    wz = -(i * (p - s) - j * (q - s)) * (i * b + j * a)
    wh = (
        i**2 * b * e(p, q)
        - j**2 * a * e(q, p)
        + i * j * (p - q) * (p - s) * (q - s) * (2 * z - 1)
    )
    W = (f(p) * wp, f(q) * wq, f(y) * wy, f(z) * wz, f(z) * wz + h * wh)

    def apply(g):
        return sum(w * g.diff(x) for x, w in zip(X, W))

    def log(g):
        a = (apply(g) / g).cancel()
        assert a.is_polynomial(*X, i, j)
        return a

    da = log(p - z) + log(q - s)
    db = log(q - z) + log(p - s)
    dl = log(L)
    dd = (1 - 2 * p) * wp + (1 - 2 * q) * wq + (1 - 2 * y) * wy + wh
    div = sum(w.diff(x) for x, w in zip(X, W))
    assert (div - dd - da - db - (j**2 - i**2) * a * b).expand() == 0
    assert (
        r * (dl - dd) + i * da + j * db - 2 * (j**2 * a - i**2 * b) * (j * a + i * b)
    ).expand() == 0
    print("Both identities checked in seven indeterminates.")


if __name__ == "__main__":
    verify()
