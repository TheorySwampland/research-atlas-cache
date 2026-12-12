"""Finite exact checks for gate-proof.md. Run with uv run python -B gate-proof.py."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, prod
from math import factorial as fac


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def two(n, i, j):
    return choose(n, i) * choose(n - i, j)


def triangle(r, diagonal):
    return sum(
        fac(r)
        * prod(choose(t, a) for t, a in zip(diagonal, g))
        // (fac(r - sum(g)) * prod(fac(a) for a in g))
        for g in product(*(range(t + 1) for t in diagonal))
        if sum(g) <= r
    )


def matrices(r):
    for a, b, c, d in product(range(r + 1), repeat=4):
        n = (
            (a, b, r - a - b),
            (c, d, r - c - d),
            (r - a - c, r - b - d, a + b + c + d - r),
        )
        if min(map(min, n)) < 0:
            continue
        weight = fac(r) ** 3 // prod(fac(x) for row in n for x in row)
        yield n, weight * triangle(r, (a, d, n[2][2]))


def homogeneous_and_moments(r):
    """Equations (6),(7) directly, and (3) separately in powers of X-1,W-1."""
    q, g = Counter(), Counter()
    for n, weight in matrices(r):
        a, b, _ = n[0]
        c, h, _ = n[1]
        d = n[2][2]
        for m, i, j in product(range(r + 1), range(b + 1), range(c + 1)):
            k = a + i + j
            term = (
                choose(b, i)
                * choose(r - b, m - i)
                * choose(c, j)
                * choose(r - c, m - j)
            )
            if term:
                q[d, m, k] += weight * term
        for i, j, k, l, t in product(
            range(a + 1), range(b + 1), range(c + 1), range(h + 1), range(r + 1)
        ):
            term = (
                choose(a, i)
                * choose(b, j)
                * choose(c, k)
                * choose(h, l)
                * choose(r, t)
                * choose(2 * r - j - l - t, r)
                * choose(2 * r - k - l - t, r)
            )
            if term:
                g[i + j + k + l, t] += weight * term

    expanded = Counter()
    for (i, j), value in g.items():
        for x, w in product(range(i + 1), range(j + 1)):
            expanded[x, w] += (
                value * choose(i, x) * choose(j, w) * (-1) ** (i + j - x - w)
            )

    projected = Counter()
    for (d, m, k), value in q.items():
        assert q[r - d, r - m, r - d - m + k] == value
        assert q[m, d, k] == value
        h, t = r + d - k, r - d - m + k
        for i, j in product(range(h + 1), range(t + 1)):
            s = m + i + j
            if s <= r:
                projected[k + i, r - s] += (
                    value * choose(h, i) * choose(t, j) * choose(r, s)
                )
    assert projected == expanded
    for (x, w), value in projected.items():
        assert projected[2 * r - x - w, w] == value
    return q


def original_coefficient(r, n, k, i, j):
    """Equation (14)."""
    R = r + n - k
    z = Fraction()
    for h, a, b in product(range(min(n, R) + 1), range(j + 1), range(j + 1)):
        z += Fraction(
            choose(n, h) ** 2
            * choose(n - h, k - i)
            * two(k, a, b)
            * two(j, j - a, j - b)
            * choose(R - h, r - h - a)
            * choose(R - h, r - h - b),
            choose(r, a) * choose(r, b),
        )
    return z


@cache
def final_coefficient(r, n, k, i, j):
    """Equation (17)."""
    s, t, R = k - i, k - j, r + n - k
    u, v = n - s, n - t
    if min(s, t, u, v, 2 * n - k) < 0:
        return Fraction()
    z = Fraction()
    for a, b in product(range(min(u, v) + 1), repeat=2):
        if a + b <= 2 * n - k:
            z += Fraction(
                (-1) ** (a + b)
                * fac(R - a)
                * fac(R - b)
                * fac(n + u - a - b)
                * fac(n + v - a - b),
                fac(a)
                * fac(b)
                * fac(n - a)
                * fac(n - b)
                * fac(u - a)
                * fac(u - b)
                * fac(v - a)
                * fac(v - b)
                * fac(2 * n - k - a - b),
            )
    return z * Fraction(fac(k) * fac(n) ** 2, fac(r) ** 2 * fac(s) * fac(t))


def check(r):
    direct = homogeneous_and_moments(r)
    basis = Counter()
    checked = 0
    for n in range(r + 1):
        g = r - n
        for k, i, j in product(range(r + n + 1), range(r + 1), range(r + 1)):
            b = final_coefficient(r, n, k, i, j)
            assert b == original_coefficient(r, n, k, i, j)
            checked += 1
            if b:
                for h in range(k + 1):
                    basis[i, j, g + h] += (
                        b * choose(r, g) ** 2 * choose(k, h) * (-1) ** (k - h)
                    )
    solved = Counter()
    for (i, j, h), b in basis.items():
        if b:
            for d, m in product(range(i, r + 1), range(j, r + 1)):
                solved[d, m, h] += (
                    b
                    * choose(d, i)
                    * choose(m, j)
                    * choose(r, d) ** 2
                    * choose(r, m) ** 2
                )
    assert solved == direct
    print(
        f"r={r}  basis comparisons={checked}  nonzero homogeneous terms={len(direct)}"
    )


if __name__ == "__main__":
    for index in range(1, 6):
        check(index)
