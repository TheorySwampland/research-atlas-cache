"""Exact finite-dimensional checks for the local information expansions."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import factorial, prod

from pathlib import Path
import re


def square(weights):
    # Four-cycle, weights are exp(2J). Observe the first three oriented differences.
    records = []
    for spins in product((-1, 1), repeat=4):
        edges = tuple(a-b for a, b in zip(spins, spins[1:]+spins[:1]))
        weight = prod(w for w, x in zip(weights, edges) if x == 0)
        records.append((weight, (spins[0],)+edges[:3]))
    total = sum(w for w, _ in records)

    @lru_cache(maxsize=None)
    def moment(*indices):
        return Fraction(sum(w*prod(x[i] for i in indices) for w, x in records), total)
    return moment


def multiply(left, right):
    result = defaultdict(Fraction)
    for a, c in left.items():
        for b, d in right.items():
            if a[0]+b[0] <= 8:
                result[tuple(x+y for x, y in zip(a, b))] += c*d
    return {k: v for k, v in result.items() if v}


def add(left, right, sign=1):
    result = defaultdict(Fraction, left)
    for k, v in right.items():
        result[k] += sign*v
    return {k: v for k, v in result.items() if v}


def gaussian(n):
    return 0 if n % 2 else prod(range(1, n, 2))


def integral(poly):
    return [sum(c*gaussian(i)*gaussian(j)*gaussian(k)
                for (d, i, j, k), c in poly.items() if d == n)
            for n in (2, 4, 6, 8)]


def density(moment, target=()):
    # Coefficients in (sqrt(s), y1, y2, y3) of the Hermite expansion.
    poly = defaultdict(Fraction)
    for powers in product(range(9), repeat=3):
        degree = sum(powers)
        if degree > 8:
            continue
        indices = tuple(i for i, n in enumerate(powers, 1) for _ in range(n))
        m = moment(*target, *indices)
        for pairs in product(*(range(n//2+1) for n in powers)):
            left = tuple(n-2*p for n, p in zip(powers, pairs))
            denominator = prod(factorial(p)*factorial(l) for p, l in zip(pairs, left))
            poly[(degree,)+left] += m / ((-2)**sum(pairs)*denominator)
    return {k: v for k, v in poly.items() if v}


def check_heat(m, fourth):
    # Now the first variable is v itself, and the other three are natural reports Y.
    edges = range(1, 4)
    unit = (0, 0, 0, 0)
    one = {unit: Fraction(1)}
    variable = [{tuple(int(i == j) for i in range(4)): Fraction(1)} for j in range(4)]
    v = variable[0]
    vv = multiply(v, v)
    vvv = multiply(v, vv)

    def derivative(p, i):
        return {a[:i]+(a[i]-1,)+a[i+1:]: a[i]*b for a, b in p.items() if a[i]}

    @lru_cache(maxsize=None)
    def power(p, i, j):
        if p == 1:
            return m(i, j)
        return sum(power(p-1, i, k)*m(k, j) for k in edges)

    def linear(i, j):
        return add({unit: m(i, j)}, v, -power(2, i, j))

    @lru_cache(maxsize=None)
    def wick(indices):
        if not indices:
            return one
        i, rest = indices[0], indices[1:]
        result = multiply(variable[i], wick(rest))
        for a, j in enumerate(rest):
            q = add(v if i == j else {}, vv, m(i, j))
            result = add(result, multiply(q, wick(rest[:a]+rest[a+1:])), -1)
        return result

    phi, expected = {}, {}
    for i, j in product(edges, repeat=2):
        phi = add(phi, multiply(linear(i, j), wick((i, j))), Fraction(1, 2))
        contraction = sum(fourth(i, j, k, l)*power(3, k, l) for k, l in product(edges, repeat=2))
        quadratic = add(add({}, v, -2*power(3, i, j)), vv, power(4, i, j))
        quadratic = add(quadratic, vvv, -contraction)
        expected = add(expected, multiply(quadratic, wick((i, j))), Fraction(1, 2))
    for i in edges:
        cubic = {}
        for j, k, l in product(edges, repeat=3):
            entry = fourth(i, j, k, l)
            phi = add(phi, wick((i, j, k, l)), entry/24)
            cubic = add(cubic, wick((j, k, l)), entry)
            for a in edges:
                expected = add(expected, multiply(linear(i, a), wick((a, j, k, l))), entry/6)
        expected = add(expected, multiply(cubic, cubic), Fraction(1, 72))

    actual = derivative(phi, 0)
    for i in edges:
        p = derivative(phi, i)
        actual = add(actual, add(derivative(p, i), multiply(p, p)), Fraction(1, 2))
    # Equality modulo functions of v, exactly as in reverse (7).
    assert all(key[1:] == (0, 0, 0) for key in add(actual, expected, -1))


def check(weights):
    m = square(weights)
    one = {(0, 0, 0, 0): Fraction(1)}
    p = density(m)
    inverse = one
    for _ in range(4):
        inverse = add(one, multiply(inverse, add(one, p, -1)))
    edges = range(1, 4)

    def fourth(i, j, k, l):
        return (m(i, j, k, l)-m(i, j)*m(k, l)-m(i, k)*m(j, l)-m(i, l)*m(j, k))

    check_heat(m, fourth)
    for i in edges:
        q = density(m, (i,))
        actual = integral(multiply(multiply(q, q), inverse))
        expected = []
        for power in range(1, 5):
            value = 0
            for mid in product(edges, repeat=power):
                path = (i,)+mid+(i,)
                value += prod(m(a, b) for a, b in zip(path, path[1:]))
            expected.append((-1)**(power-1)*value)
        for j, k, l in product(edges, repeat=3):
            entry = fourth(i, j, k, l)
            expected[2] += entry*entry/6
            for a in edges:
                expected[3] -= entry*(m(j, a)*fourth(i, a, k, l)/2
                                      + m(i, a)*fourth(a, j, k, l)/3)
        assert actual == expected, (weights, i, actual, expected)
    q = density(m, (0,))
    posterior_square = multiply(multiply(q, q), inverse)
    info = add({k: v/2 for k, v in posterior_square.items()},
               {k: v/12 for k, v in multiply(multiply(posterior_square, posterior_square), inverse).items()})
    c1 = sum(m(0, i)**2 for i in edges)/2
    c2 = c1*c1-sum(m(0, i)*m(i, j)*m(0, j) for i, j in product(edges, repeat=2))/2
    assert integral(info)[:2] == [c1, c2]


if __name__ == "__main__":
    for weights in ((1, 1, 1, 1), (2, 2, 2, 2), (1, 2, 4, 3), (3, 1, 5, 7)):
        check(weights)
    print("Exact checks passed for 12 edge expansions, 4 single-spin expansions and 4 reverse heat identities.")
    for path in sorted(Path(__file__).parent.glob("*.md")):
        body = path.read_text()
        assert body.count("$$") % 2 == 0, path
        for number, line in enumerate(body.splitlines(), 1):
            assert line.replace("$$", "").count("$") % 2 == 0, (path, number)
            for link in re.findall(r"\]\(([^()]+)\)", line):
                if not link.startswith(("https://", "http://", "#")):
                    assert (path.parent / link.split("#")[0]).is_file(), (path, number, link)
    print("Local Markdown links and math delimiters passed.")
