"""Exact tests for the binary swap-code crossing. Run via uv run --no-project python."""

from fractions import Fraction
from itertools import product
import json
import math

import sympy as sp


def words(rows):
    code = {0}
    for row in rows:
        assert row not in code
        code |= {c ^ row for c in code}
    return sorted(code)


def swapped(x, y, c):
    mask = (x ^ y) & c
    return x ^ mask, y ^ mask


def counts(k, code):
    rank_a = sum(4**(k-c.bit_count()) * 2**c.bit_count() for c in code) // len(code)
    rank_z = sum(3**(k-s.bit_count()) for s in range(1 << k)
                 if any(c & ~s == 0 for c in code[1:]))
    norm_z = sum(1 << c.bit_count() for c in code[1:])
    return rank_a, rank_z, norm_z


def pt(matrix, n):
    return sp.Matrix(matrix.rows, matrix.cols, lambda i, j:
                     matrix[(j//n)*n+i % n, (i//n)*n+j % n])


def fixture(k, generators):
    code = words(generators)
    n = 1 << k
    domain = list(product(range(n), repeat=2))
    d = n*n
    gram = sp.zeros(d)
    orbit = set()
    columns = []
    for idx, (x, y) in enumerate(domain):
        images = {swapped(x, y, c) for c in code}
        orbit.add(min(images))
        for a, b in images:
            gram[a*n+b, idx] = len(code) // len(images)
        columns.append([(c, x & ~c, y & ~c) for c in code[1:] if not (x ^ y) & c])

    # Each row is the all-ones Bell tensor on the indicated support
    # and a fixed outside configuration. This directly factors the second Gram.
    row_keys = sorted(set().union(*(set(col) for col in columns)))
    index = {row: i for i, row in enumerate(row_keys)}
    factor = sp.zeros(len(row_keys), d)
    for i, col in enumerate(columns):
        for row in col:
            factor[index[row], i] = 1
    crossed = factor.T * factor
    assert gram*gram == len(code)*gram and gram == gram.T
    assert gram - pt(crossed, n) == sp.eye(d)
    a, z, norm = counts(k, code)
    assert gram.rank() == a == len(orbit)
    assert crossed.rank() == z
    bell = sp.Matrix([int(x == y) for x, y in domain])
    assert crossed*bell == norm*bell
    assert all(ev >= 0 and ev <= norm for ev in crossed.eigenvals())
    forward = n-1
    reverse = (n-1)*n
    assert (gram[forward, reverse] == 0) == ((n-1) not in code)
    assert gram[forward, forward] > 0 and gram[reverse, reverse] > 0

    # Retain two different coordinate subsets of the legs; the crossed
    # identity must survive the rectangular restriction in its native metric.
    ext = list(range(n-1))
    phys = list(range(1, n-1))
    ix = [x*n+y for x, y in product(ext, phys)]
    small_a = gram.extract(ix, ix)
    small_z = crossed.extract(ix, ix)
    assert small_a - pt(small_z, len(phys)) == sp.eye(len(ix))
    return {"qubits": k, "generators": generators, "central_dimension": d,
            "rank_A": a, "rank_Z": z, "norm_A": len(code), "norm_Z": norm,
            "rectangular_product_ranks": [small_a.rank(), small_z.rank()],
            "distinguishes_reversed_complementary_pair": (n-1) not in code}


def binary_divergence(x):
    return x*math.log2(4*x) + (1-x)*math.log2((1-x)/(3/4))


def thresholds():
    theta = math.log2(10)/2
    b = theta - 1
    alpha = min((1-b**3)**(1/3), (2**(2/3)-1)/b)
    # Verify the analytic minimization and both sides of the rate root.
    for i in range(1001):
        x = i/1000
        assert max(alpha, x**(2/3)) + b*min(alpha, x**(2/3)) <= (1+x)**(2/3)+1e-13
    low, high = 0.25, 0.6
    for _ in range(50):
        mid = (low+high)/2
        if mid < binary_divergence(1-mid):
            low = mid
        else:
            high = mid
    assert 1.60155 < 2-high < 2**(2/3)+0.015
    assert 2**(2/3) < 2-high < theta
    return {"random_code_exponent": theta, "full_code_converse": 2-high,
            "physical_target_exponent": 2**(2/3),
            "retained_external_log_dimension_threshold": alpha}


def ensemble(k, r):
    # Enumerate the small Grassmannian independently of the word-inclusion
    # argument and match its predicted trace, average union bound and norm.
    import itertools
    spaces = set()
    for basis in itertools.combinations(range(1, 1 << k), r):
        try:
            code = words(basis)
        except AssertionError:
            continue
        spaces.add(tuple(code))
    prob = Fraction(2**r-1, 2**k-1)
    trace = upper = norm = 0
    for code in spaces:
        a, z, n = counts(k, code)
        union = sum(4**(k-c.bit_count()) for c in code[1:])
        assert z <= union
        trace += a
        upper += union
        norm += n
    assert Fraction(trace, len(spaces)*4**k) == (1+prob*(Fraction(3, 2)**k-1)) / 2**r
    assert Fraction(upper, len(spaces)*4**k) == prob*(Fraction(5, 4)**k-1)
    assert Fraction(norm, len(spaces)) == prob*(3**k-1)
    return {"qubits": k, "code_dimension": r, "codes_checked": len(spaces)}


if __name__ == "__main__":
    print(json.dumps({"status": "pass", "matrix_checks": [fixture(2, [1]), fixture(3, [3, 6])],
                      "uniform_ensemble": ensemble(4, 2), "threshold": thresholds()}, indent=2))
