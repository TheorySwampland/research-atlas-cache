"""Rational checks for the six-spin transfer example in prism.md."""

from fractions import Fraction as Q
from itertools import permutations, product
from math import comb


def labels(sign):
    return [
        (a, b)
        for a, b in product((3, 1, -1, -3), repeat=2)
        if a >= b and (a + b > 0 or (a + b == 0 and sign == 1))
    ]


def weight(a, b):
    return (
        (1 + (a != b))
        * (1 + (a + b != 0))
        * comb(3, (a + 3) // 2)
        * comb(3, (b + 3) // 2)
    )


def matrix(sign, g):
    pairs = labels(sign)
    mat = []
    for i, (a, b) in enumerate(pairs):
        row = [0] * len(pairs)
        row[i] = g * a * b
        for x, y, twice_count in [
            (a - 2, b, 3 + a),
            (a + 2, b, 3 - a),
            (a, b - 2, 3 + b),
            (a, b + 2, 3 - b),
        ]:
            if twice_count == 0 or (x + y == 0 and sign == -1):
                continue
            factor = 1
            if x + y < 0:
                x, y, factor = -x, -y, sign
            j = pairs.index((max(x, y), min(x, y)))
            row[j] += factor * (twice_count // 2)
        mat.append(row)
    for i, a in enumerate(pairs):
        for j, b in enumerate(pairs):
            assert mat[i][j] * weight(*a) == mat[j][i] * weight(*b)
    return mat


def determinant(mat, shift):
    n = len(mat)
    total = 0
    for p in permutations(range(n)):
        term = 1
        for i, j in enumerate(p):
            term *= mat[i][j] - (shift if i == j else 0)
            term *= (-1) ** sum(k > j for k in p[:i])
        total += term
    return total


# Centres of disjoint root intervals, in units of 10^(-9).
endpoints = {
    277840: [
        [6194381122, 3462512545, 815720758, -815720758, -3462512545, -6194381122],
        [5082399699, 1496623241, -412616716, -3388006225],
    ],
    277842: [
        [6194384237, 3462523250, 815713661, -815713661, -3462523250, -6194384237],
        [5082409388, 1496633201, -412619199, -3388003389],
    ],
}
# Near unit eigenvectors, in the same units. Use the weighted scalar product.
even = [
    [246218238, 151580773, 98272245, 67813327, 123280189, 106557704],
    [540995168, 86735012, -42155077, -42416048, -76219716, -104051283],
    [-80328716, 22556966, 202213597, 365855622, -108166698, -25823579],
]
odd = [
    [444842331, 191418347, 64712894, 79681900],
    [503760483, -84290886, -72348042, -138319365],
]
unit = 10**9


def dot(sign, v, w):
    return sum(
        weight(a, b) * x * y
        for (a, b), x, y in zip(labels(sign), v, w, strict=True)
    )


def check():
    for endpoint, spectra in endpoints.items():
        for sign, spectrum, vectors in zip([1, -1], spectra, [even, odd], strict=True):
            t = matrix(sign, Q(endpoint, 10**6))
            assert len(t) == len(spectrum)
            for k, centre in enumerate(spectrum):
                if k:
                    assert spectrum[k - 1] - centre > 16 * 10**8
                left = determinant(t, Q(centre - 2, unit))
                right = determinant(t, Q(centre + 2, unit))
                assert left * right < 0
            for k, v in enumerate(vectors):
                assert abs(dot(sign, v, v) - unit**2) < unit**2 // 10**7
                s0 = Q(endpoints[277840][0 if sign == 1 else 1][k], unit)
                residual = [
                    sum(x * y for x, y in zip(row, v, strict=True)) - s0 * z
                    for row, z in zip(t, v, strict=True)
                ]
                assert dot(sign, residual, residual) < (unit // 30000) ** 2
        x, y = spectra
        witness = 2 * (x[0] - x[2]) - 3 * (y[0] - y[1])
        assert witness < -8000 if endpoint == 277840 else witness > 12000

    def magnetic(v):
        return [
            (a + b) * v[i] for i, (a, b) in enumerate(labels(1)) if a + b
        ]

    m0 = magnetic(even[0])
    assert dot(-1, odd[0], m0) > 3 * unit**2
    assert abs(dot(-1, odd[1], m0)) > Q(9, 100) * unit**2
    x, y = [magnetic(v) for v in even[1:]]
    xu, yu = dot(-1, x, odd[0]), dot(-1, y, odd[0])
    xv, yv = dot(-1, x, m0), dot(-1, y, m0)
    assert abs(yu) > Q(21, 100) * unit**2
    assert abs(xv) > 11 * unit**2
    assert abs(xu * yv - yu * xv) > Q(18, 100) * unit**4
    print("Both spectra, endpoint signs and weighted vector estimates passed.")


if __name__ == "__main__":
    check()
