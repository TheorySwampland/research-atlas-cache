"""Exact rational lower bound for the transfer integral in calibration.md.

Run with uv run --no-project constant.py. All operations are over integers or
rationals. The certificate uses a lower Taylor polynomial for the cosine.
"""

from fractions import Fraction
from math import comb, factorial


def multiply(a, b):
    result = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def even_moments(order):
    moments = [1]
    for k in range(1, order + 1):
        a = [Fraction(moments[j], factorial(2 * j)) for j in range(k)]
        cube = multiply(multiply(a, a), a)
        moment = 16 * sum(
            moments[k - 1 - j] * factorial(2 * j) * cube[j] for j in range(k)
        )
        assert moment.denominator == 1
        moments.append(moment.numerator)
    return moments


if __name__ == "__main__":
    k = 41
    endpoint = Fraction(43, 100)
    moments = even_moments(k)
    lower = [
        Fraction((-1) ** j * m, factorial(2 * j)) * endpoint ** (2 * j)
        for j, m in enumerate(moments)
    ]
    bernstein_coefficients = [
        sum(lower[j] * Fraction(comb(i, j), comb(k, j)) for j in range(i + 1))
        for i in range(k + 1)
    ]
    assert min(bernstein_coefficients) > 0
    square = multiply(lower, lower)
    integral = endpoint * sum(
        a / (2 * j + 1) for j, a in enumerate(multiply(square, square))
    )
    target = Fraction(9719, 10000)
    assert integral > 0 and (16 * integral) ** 2 > 7 * target ** 2
    print("16 times the fourth-power integral divided by sqrt(7) exceeds", target)
