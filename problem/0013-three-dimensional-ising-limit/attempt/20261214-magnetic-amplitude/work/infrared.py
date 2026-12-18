"""Exact partial sum used in infrared.md, with no floating point inputs."""

from fractions import Fraction
from math import comb


def return_probability(half_steps):
    n = half_steps
    paths = comb(2 * n, n) * sum(
        comb(n, j) ** 2 * comb(2 * j, j) for j in range(n + 1)
    )
    return Fraction(paths, 36**n)


def main():
    total = sum(return_probability(n) for n in range(226))
    assert total < Fraction(1486, 1000)
    assert (total + Fraction(2, 15)) / 6 < Fraction(27, 100)
    assert 4 * (3 * Fraction(22, 7)) ** 3 < 4**6
    assert 1 + Fraction(1, 3 * 2**2) + Fraction(1, 5 * 2**4) > Fraction(27, 25)
    print("226-term partial sum and rational tail bounds passed")


if __name__ == "__main__":
    main()
