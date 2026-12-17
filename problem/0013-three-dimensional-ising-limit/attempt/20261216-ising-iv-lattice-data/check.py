"""Exact checks on leading coefficients only. The script does not estimate limits."""

from fractions import Fraction as Q
from itertools import product


def check_readings(pi, d, g, face_g, q2, n_b, n_f):
    # pi is a formal scale for checking powers in the identities.
    sphere = 4 * pi
    free = 3 / (2 * sphere**2)
    total = n_b + n_f
    c = free * total
    a = 2 * c / g**2
    face = c / (2 * face_g**2)
    m = 3 * d * q2 / (pi * g)
    x = (675 * n_b + 540 * n_f) / (256 * sphere**3 * g**3)
    y = (126 * n_b + 144 * n_f) / (256 * sphere**3 * g**3)

    assert 3 * d * q2 / (pi * m) == g
    assert g**2 * a / 2 == c
    assert 48 * d**2 * q2**2 * a / m**2 == total
    assert m**2 / (32 * q2**2 * a) == (3 * d / (8 * pi)) ** 2 / c
    assert (g / 2) ** 2 * a / face == face_g**2

    u = 2 * x + 15 * y
    assert u > 0
    assert Q(135, 128) * a / (pi * u) == g
    assert Q(45, 128) * a * m / (u * q2) == d
    assert Q(6075, 1024) * a**3 / u**2 == total
    for v, target in [(16 * x - 60 * y, n_b), (75 * y - 14 * x, n_f)]:
        assert Q(256, 3240) * sphere**3 * g**3 * v == target
        assert Q(2048, 15) * (d * q2 / m) ** 3 * v == target
        assert total * v / u == target


if __name__ == "__main__":
    pairs = [(Q(1), Q(0)), (Q(0), Q(1)), (Q(4, 5), Q(1, 12))]
    tests = product(
        (Q(1), Q(22, 7)),
        (Q(3, 5), Q(2, 3)),
        (Q(5), Q(9, 4)),
        (Q(2), Q(7, 3)),
        (Q(1, 8), Q(1, 13)),
        pairs,
    )
    for pi, d, g, face_g, q2, pair in tests:
        check_readings(pi, d, g, face_g, q2, *pair)
    print("Passed the exact normalization and inversion checks.")
