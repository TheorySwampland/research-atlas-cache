"""Exact finite checks for obstruction.md. Run with uv run --no-project python -B check.py."""

from fractions import Fraction
from itertools import product
from math import prod


def check_orientation():
    # Offsets 0 and 5 start the two layers, respectively.
    horizontal = [(0, 1), (2, 3), (2, 4), (5, 7), (6, 8), (6, 9)]
    edges = [(u, v, 31) for u, v in horizontal]
    edges.extend((i, i + 5, 31 if i in (1, 2) else 2) for i in range(5))
    partition = 0
    response = [0, 0, 0, 0]
    for spin in product((-1, 1), repeat=10):
        weight = prod(w for i, j, w in edges if spin[i] == spin[j])
        partition += weight
        left, right = sum(spin[:5]), sum(spin[5:])
        for i, value in enumerate((spin[0] * left, spin[0] * right,
                                   spin[5] * left, spin[5] * right)):
            response[i] += weight * value
    a, b, c, d = response
    assert partition == 18356914814976
    assert a == d == 72491889033216
    assert b == c == 72964408246272
    assert a * d < b * c
    print(partition, response, Fraction(a * d - b * c, partition ** 2))


def check_collapsed_loss():
    for denominator in range(2, 41):
        for numerator in range(1, denominator):
            r = Fraction(numerator, denominator)
            loss = 2 * (1 + r) / (2 + r) + (1 + r) * r / (1 + 2 * r) - (1 + r)
            assert loss == (1 + r) * r * (1 - r) / ((2 + r) * (1 + 2 * r))
            assert loss > 0


if __name__ == "__main__":
    check_orientation()
    check_collapsed_loss()
