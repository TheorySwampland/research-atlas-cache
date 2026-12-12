"""Finite exact checks for side.md. Run with uv run python -B side.py."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, factorial


def C(n, k):
    return comb(n, k) if 0 <= k <= n else 0


@cache
def S(r, a, b):
    return sum(
        C(a, i) * C(b, j) * C(r, i) * C(r - i, j)
        for i in range(a + 1)
        for j in range(b + 1)
    )


def pair(r, diagonal):
    """Two labelled binary columns with marginal multiplicities i,j."""
    for a, b, c in product(range(r + 1), repeat=3):
        d = r - a - b - c
        if d < 0:
            continue
        m = C(r, a) * C(r - a, b) * C(r - a - b, c)
        yield a + b, a + c, a, m * (S(r, a, d) if diagonal else S(r, b, c))


@cache
def hyp(n, i, j):
    """Unnormalised distribution of intersection in a random bijection."""
    return tuple(
        (k, C(i, k) * C(n - i, j - k) * factorial(j) * factorial(n - j))
        for k in range(max(0, i + j - n), min(i, j) + 1)
    )


def right(r):
    """Direct double-block expansion of graph 35, divided by (r!)^10."""
    tmp = Counter()
    for (i, j, a, m), (p, q, b, n) in product(pair(r, True), pair(r, False)):
        tmp[2 * r - i - p, 2 * r - j - q, a + b] += (
            m * n * C(r, i) * C(r, j) * C(r, p) * C(r, q)
        )
    out = Counter()
    for (i, j, a), m in tmp.items():
        for k, n in hyp(2 * r, i, j):
            out[a + k] += m * n
    assert all(v % factorial(r) ** 2 == 0 for v in out.values())
    return [out[k] // factorial(r) ** 2 for k in range(2 * r + 1)]


def q_polynomial(r, i):
    """The coefficients of Q_i(lambda;1,1) by the constant term of root.md (9)."""
    poly = Counter()
    for a, b in product(range(i + 1), range(r - i + 1)):
        base = C(i, a) * C(r - i, b) * C(r, a + b)
        for h in range(a + b + 1):
            weight = base * C(a + b, h) ** 2
            for p, q in product(range(r - b + 1), range(r - a + 1)):
                u = C(r - b, p) * C(r - a, r - h - p)
                v = C(r - a, q) * C(r - b, r - h - q)
                poly[2 * r - h - p - q] += weight * u * v
    return +poly


def W(r, i, j):
    return C(i + j, i) * C(2 * r - i - j, r - i)


def project(r, poly):
    return sum(Fraction((-1) ** j * value, C(2 * r, j)) for j, value in enumerate(poly))


def polynomial_forms(r):
    """Multiply the four-variable forms (2) and (3) literally."""
    zero = (0,) * 5
    one = Counter({zero: 1})
    x, y, z, w, X = (
        Counter({tuple(int(i == j) for i in range(5)): 1}) for j in range(5)
    )

    def mul(*factors):
        row = one
        for f in factors:
            out = Counter()
            for a, u in row.items():
                for b, v in f.items():
                    e = tuple(i + j for i, j in zip(a, b))
                    if max(e[:4]) <= r:
                        out[e] += u * v
            row = out
        return row

    def L(*args):
        result = Counter()
        for inds in product(range(r + 1), repeat=len(args)):
            if sum(inds) == r:
                weight = factorial(r)
                for i in inds:
                    weight //= factorial(i)
                terms = mul(*(a for a, n in zip(args, inds) for _ in range(n)))
                for key, value in terms.items():
                    result[key] += weight**2 * value
        return result

    def d(a, b):
        return one + a + b + mul(X, a, b)

    def diag(obj):
        return [obj[r, r, r, r, k] for k in range(2 * r + 1)]

    p = d(z, w)
    q = d(x + z, y + w)
    e = mul(one + x + z, one + y + w)
    formula2 = mul(L(z, w, p), L(mul(X, x, y), p, q), L(q, e))
    a, b = d(x, y), d(z, w)
    formula3 = mul(
        L(mul(X, x, y), one, a), L(z, w, b), L(mul(a, b), mul(d(x, w), d(z, y)))
    )
    return diag(formula2), diag(formula3)


def verify(r):
    rng = range(r + 1)
    central = C(r, r // 2) if r % 2 == 0 else 0
    result = Fraction(central**8, C(2 * r, r))
    poly35 = right(r)
    assert project(r, poly35) == result
    if r <= 3:
        assert polynomial_forms(r) == (poly35, poly35)

    q = []
    for i in rng:
        poly = q_polynomial(r, i)
        if i == 0:
            expected = Counter()
            for k, j in product(rng, repeat=2):
                expected[r - k + j] += C(r, k) ** 2 * C(r, j) ** 2 * W(r, k, j)
            assert poly == expected
        q.append(
            sum(Fraction((-1) ** (r + j) * v, C(2 * r, j)) for j, v in poly.items())
        )
    assert q[0] == Fraction(central**4, C(2 * r, r))
    left = sum(
        C(r, i) ** 2 * C(r, j) ** 2 * W(r, i, j) * q[i]
        for i, j in product(rng, repeat=2)
    )
    assert left == result
    for i in rng:
        b = 2 * i**3 - 3 * r * i**2 + (r**2 - r) * i + Fraction(r * r, 2)
        assert (r - i) ** 3 * q[(i + 1) % (r + 1)] - i**3 * q[i - 1] + b * q[i] == 0
        if r % 2 == 0:
            predicted = q[0] * sum(
                Fraction(C(2 * k, k) * C(r // 2, k) ** 2 * C(k, i - k), C(r, k))
                for k in range(r // 2 + 1)
            )
            assert predicted == (-1) ** i * C(r, i) ** 2 * q[i]
    print(f"r={r}  projection={result}  recurrence checked at {r + 1} indices")


if __name__ == "__main__":
    for index in range(1, 13):
        verify(index)
