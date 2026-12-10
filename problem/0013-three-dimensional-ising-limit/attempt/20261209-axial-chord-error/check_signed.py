"""Deterministic checks for the signed cutoff and moment bounds."""

from fractions import Fraction
from math import exp, fsum, isclose, log, log1p

B = log(2)
D = log(3)
THETA = B / D
K = B * (D - B) / 2


def integral(function, left, right, pieces=400):
    """Composite Simpson rule on one smooth piece."""
    assert pieces % 2 == 0
    step = (right - left) / pieces
    interior = fsum(
        (4 if i % 2 else 2) * function(left + i * step) for i in range(1, pieces)
    )
    return step * (function(left) + interior + function(right)) / 3


def cutoff_check():
    def log_q(r):
        return log(0.9 * exp(-r / 23) + 0.1 * (1 + r / 11) ** -1.5)

    def boundary(n):
        t = log(n)
        first = integral(lambda u: (1 - THETA) * (u + t) * log_q(n * exp(u)), 0, B)
        second = integral(lambda u: THETA * (D - u - t) * log_q(n * exp(u)), B, D)
        return first + second

    signed = prefix = history = negative_cost = 0.0
    least = greatest = 0.0
    residuals = []
    for n in range(2, 8193):
        history += log1p(1 / (n - 1)) * prefix
        c = (1 - THETA) * log_q(n) + THETA * log_q(3 * n) - log_q(2 * n)
        least, greatest = min(least, c), max(greatest, c)
        signed -= log(n) * c / n
        negative_cost += log(n) * max(0, -c) / n
        prefix += c / n
        assert abs(signed - (history - log(n) * prefix)) < 1e-12
        if n in (4096, 8192):
            residuals.append(signed - boundary(n))

    assert least < -0.01 and greatest > 0.01 and negative_cost > signed
    assert abs(residuals[1] - residuals[0]) < 1e-5


def slope(moment):
    return (1 - THETA) * integral(lambda s: log(moment(s)) / (1 + s), 0, 1) - (
        THETA * integral(lambda s: log(moment(s)) / (1 + s), 1, 2)
    )


def extremal_moment(x, y):
    u = (x - y) / (1 - x)
    w = (x - u) / (1 - u)
    return lambda s: float(w) + float(1 - w) * float(u) ** s


def moment_check():
    atoms = [Fraction(1, 32), Fraction(1, 4), Fraction(3, 4), Fraction(31, 32)]
    weights = [Fraction(i, 10) for i in (2, 1, 3, 4)]
    x, y, third = [sum(w * z**m for w, z in zip(weights, atoms)) for m in (1, 2, 3)]
    u = (x - y) / (1 - x)
    remainder = sum(w * (1 - z) * (z - u) ** 2 for w, z in zip(weights, atoms))
    assert remainder == y - third - (x - y) ** 2 / (1 - x)
    c0 = (
        (1 - THETA)
        * integral(lambda s: s * (1 - s) * (2 - s) / (1 + s), 0.25, 0.75)
        / 6
    )

    def moment(s):
        return fsum(float(w) * float(z) ** s for w, z in zip(weights, atoms))

    extremal = extremal_moment(x, y)
    assert isclose(extremal(1), float(x)) and isclose(extremal(2), float(y))
    for j in range(1, 20):
        s = j / 10
        assert (1 - s) * (extremal(s) - moment(s)) >= 0
    assert slope(extremal) - slope(moment) >= c0 * float(remainder)

    # Sharp signed integral with the unamplified boundary included.
    def gap(u):
        s = exp(u) - 1
        return log(extremal(s)) - log(moment(s))

    def boundary_gap(t):
        first = integral(lambda u: (1 - THETA) * (u + t) * gap(u), 0, B)
        second = integral(lambda u: THETA * (D - u - t) * gap(u), B, D)
        return first + second

    for t in (B, 1, 8):
        assert boundary_gap(t) >= c0 * t * float(remainder)

    p = 1.5

    def marginal(s):
        return (1 + s) ** -p

    relaxed = slope(extremal_moment(marginal(1), marginal(2)))
    assert isclose(slope(marginal), p * K, abs_tol=1e-11)
    assert relaxed > p * K
    return relaxed - p * K


def block_check():
    exponent = Fraction(89, 390)
    a_power = Fraction(7, 4) * exponent - Fraction(1, 8)
    i_power = Fraction(3, 2) * exponent - Fraction(1, 4)
    assert a_power > 0 and i_power > 0
    assert Fraction(30, 11) * (a_power + i_power) == 1
    assert 2 * a_power + 4 * i_power - 1 == -Fraction(16, 195)
    a_log = Fraction(9, 2) - 5 * Fraction(7, 4)
    i_log = 9 - 5 * Fraction(3, 2)
    assert 5 + Fraction(30, 11) * (a_log + i_log) == -Fraction(5, 2)


def bubble_check():
    # A nonconstant positive bubble density with known integral and derivative.
    def history(t):
        return (t - 1) / 5 + 2 * log((1 + t) / 2)

    def density(t):
        return 0.2 + 2 / (1 + t)

    def signed_density(t):
        z = density(t)
        twice_w = log(z) + history(t)
        twice_derivative = z - 2 / ((1 + t) ** 2 * z)
        return (twice_w - t * twice_derivative) * z

    def entropy(t):
        x = t * density(t)
        return (x - 1 - log(x)) * density(t)

    for end in (3, 8):
        left = integral(signed_density, 1, end) + end * density(end)
        left += integral(entropy, 1, end)
        right = integral(lambda t: (history(t) - log(t)) * density(t), 1, end)
        assert isclose(left - right, density(1), abs_tol=1e-8)


if __name__ == "__main__":
    cutoff_check()
    excess = moment_check()
    block_check()
    bubble_check()
    print(
        f"Signed cutoff, moments, block exponents and bubble identity passed. Marginal gap {excess:.8f}."
    )
