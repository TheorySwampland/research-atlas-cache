"""Exact finite calculations for structure.md, three-point.md and covariance.md."""

from fractions import Fraction as Q
from itertools import product

PLANE = range(2)
SPACE = range(3)


def polar(i, j):
    """The traceless symmetric polarization E_ij, using zero-based indices."""
    return tuple(
        tuple(
            Q((k == i and l == j) + (k == j and l == i), 2)
            - Q(i == j and k == l, 3)
            for l in SPACE
        )
        for k in SPACE
    )


def dot(u, v):
    return sum(x * y for x, y in zip(u, v, strict=True))


def contract(U, V):
    return sum(dot(r, s) for r, s in zip(U, V, strict=True))


def bilinear(v, U, w):
    return dot(v, [dot(row, w) for row in U])


def block(A, direction=None, reflect=False):
    """Components at e3 or their derivative in a moving transverse frame."""
    a = A[2][2]
    u = [A[j][2] for j in PLANE]
    U = [[A[j][k] + (j == k) * a / 2 for k in PLANE] for j in PLANE]
    if direction is not None:
        i = direction
        da = 2 * u[i]
        du = [U[j][i] - Q(3, 2) * a * (i == j) for j in PLANE]
        dU = [
            [
                -(j == i) * u[k] - (k == i) * u[j] + (j == k) * u[i]
                for k in PLANE
            ]
            for j in PLANE
        ]
        a, u, U = da, du, dU
    return a, ([-x for x in u] if reflect else u), U


def coefficients(A, B, C, direction=None, slot=None):
    """Linear functional on (alpha, beta, gamma, delta) in G, not F."""
    a, u, U = block(A, direction if slot == 0 else None)
    b, v, V = block(B, direction if slot == 1 else None)
    c, w, W = block(C, direction if slot == 2 else None, reflect=True)
    return (
        a * b * c,
        a * dot(v, w) + b * dot(w, u) + c * dot(u, v),
        a * contract(V, W) + b * contract(W, U) + c * contract(U, V),
        bilinear(v, U, w) + bilinear(w, V, u) + bilinear(u, W, v),
    )


def divergence(A, C, j):
    tangential = [
        coefficients(A, polar(i, j), C, i, slot)
        for i in PLANE
        for slot in range(3)
    ]
    radial = coefficients(A, polar(2, j), C)
    return tuple(sum(row) - 3 * r for row, r in zip(zip(*tangential), radial))


def check_conservation():
    assert divergence(polar(0, 1), polar(0, 2), 1) == (0, Q(1, 12), Q(2, 3), 0)
    assert divergence(polar(0, 0), polar(1, 2), 1) == (Q(1, 9), 0, Q(-1, 3), Q(-1, 4))
    spanning = [polar(i, j) for i in SPACE for j in SPACE if i <= j]
    for A, C, j in product(spanning, spanning, SPACE):
        row = divergence(A, C, j)
        assert dot(row, (1, 0, 0, Q(4, 9))) == 0
        assert dot(row, (0, -8, 1, Q(-4, 3))) == 0


def check_measurement():
    # Columns in free scalar and Majorana units, with S^3 factored out.
    for rst, expected in [((95, -33, 27), (1, 0)), ((-32, 24, 0), (0, 1))]:
        r, s, t = (Q(z, 64) for z in rst)
        p, h = r - 4 * t, s + 2 * t
        alpha, gamma = -27 * (p + 3 * h), -6 * h
        beta = -8 * gamma
        x, y = -32 * alpha, -64 * gamma
        assert (x, y) == ((675, 126) if expected[0] else (540, 144))
        assert (16 * x - 60 * y, 75 * y - 14 * x) == tuple(3240 * n for n in expected)
        # S^2 times the annular Ward flux equals 3 C_T S^2.
        flux = -Q(2, 3) * (2 * alpha / 15 - beta / 5 + 2 * gamma / 5)
        assert flux == 3 * Q(3, 2)
        assert Q(6075, 1024) * 3**3 * (Q(256) / (2 * x + 15 * y)) ** 2 == 1
    assert Q(256 * 4**3 * 3**3, 3240) == Q(2048, 15)


def check_plane():
    # Coefficients of 1, v^2 and v^4 in the azimuthal averages.
    for poly, expected in [
        ((0, 0, 2), Q(1, 2)),
        ((0, Q(3, 2), -2), 0),
        ((Q(3, 2), -9, 9), 0),
    ]:
        assert sum(Q(2, 4 + 2 * j) * c for j, c in enumerate(poly)) == expected
    assert Q(1, 2) / 2 == Q(1, 4)
    assert Q(1, 4) * 2 * Q(1, 12) == Q(1, 24)


if __name__ == "__main__":
    check_conservation()
    check_measurement()
    check_plane()
    print("Passed exact checks for conservation, three-point normalization and plane integrals.")
