"""Exact polynomial check for example.md. Uses only the Python standard library."""

from itertools import product


# Each entry gives the signs of D, the order of (first slot, second slot,
# detector), and the two signs in the spin labels t +/- (-i w).
EQUATIONS = {
    "positive": (
        ((1, -1, 1), (1, 2, 0), (1, 1)),
        ((1, 1, 1), (1, 0, 2), (-1, 1)),
    ),
    "opposite": (
        ((1, 1, -1), (1, 2, 0), (-1, -1)),
        ((-1, 1, 1), (1, 0, 2), (-1, -1)),
    ),
    "mixed": (
        ((-1, 1, 1), (2, 1, 0), (-1, 1)),
        ((1, 1, -1), (0, 1, 2), (-1, 1)),
    ),
}


def spin_term(i, j, k, sigma, tau, left, right, size):
    """Numerator after resolving even/odd in both slots."""
    a = i * (1 - i)
    b = j * (1 - j)
    dd = 1 - k
    dv = k * (k - 2) * dd
    dw = k * (2 - k) * dd
    vv = (size + 3 * k - 2 * k * k) * dd
    ww = (size + 1 - k) * dd
    vw = -dw
    if left and right:
        return a * b * (2 - i) * (2 - j) * sigma * tau * ww
    if left:
        return -a * b * (2 - i) * sigma * ((3 - j) * dw + (2 - j) * vw)
    if right:
        return -a * b * (2 - j) * tau * ((3 - i) * dw + (2 - i) * vw)
    return a * b * (
        (3 - i) * (3 - j) * dd
        + ((3 - i) * (2 - j) + (2 - i) * (3 - j)) * dv
        + (2 - i) * (2 - j) * vv
    )


def side(exponents, data, size):
    direction, order, labels = data
    coefficients = [0] * 8
    for first, second in product(range(3), repeat=2):
        # Ordered derivatives give the factor two for mixed terms.
        shift = tuple(int(t == first) + int(t == second) for t in range(3))
        scale = direction[first] * direction[second]
        scale *= exponents[first] * (exponents[second] - int(first == second))
        i, j, k = (exponents[t] - shift[t] for t in order)
        for left, right in product((0, 1), repeat=2):
            parity = (left, right, (left + right) % 2)
            factor = scale
            row = 0
            for t, odd in zip(order, parity):
                if shift[t] == 2 or (shift[t] == 1 and odd):
                    factor = -factor
                row += ((odd + shift[t]) % 2) << t
            coefficients[row] += factor * spin_term(i, j, k, *labels, left, right, size)
    return coefficients


def scalar(i, j, k):
    """Scalar output. Coefficients of common denominator patterns CCC and CSS."""
    a = i * (1 - i)
    b = j * (1 - j)
    even = -2 * (3 - i) * ((3 - j) + (2 - j) * k * (k - 2))
    even += 2 * (2 - i) * (2 - j)
    odd = 2 * (3 - i) * (2 - j) * k * (2 - k)
    return a * b * (1 - k) * even, a * b * (1 - k) * odd


def verify():
    # Degree at most 11 in each exponent, at most one in size.
    for i, j in product(range(12), repeat=2):
        k = 5 - i - j
        if scalar(i, j, k) != scalar(i, k, j):
            raise AssertionError(("scalar", i, j, k))
        exponents = (i, j, 7 - i - j)
        for size in (0, 1):
            for name, (lhs, rhs) in EQUATIONS.items():
                if side(exponents, lhs, size) != side(exponents, rhs, size):
                    raise AssertionError((name, exponents, size))
    print("Scalar and three spin identities verified by integer interpolation.")


if __name__ == "__main__":
    verify()
