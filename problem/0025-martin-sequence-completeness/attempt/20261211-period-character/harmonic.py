"""Check the fixed-degree change of variables on a basis, using rational numbers."""

from fractions import Fraction
from math import comb, prod
from math import factorial as f


def indices(r):
    for i in range(r + 1):
        for j in range(r + 1 - i):
            yield (i, j, r - i - j)


def factorials(b):
    return prod(f(i) for i in b)


def point(n, add):
    r = sum(add)
    degrees = [m + i for i, m in zip(add, n)]
    if max(degrees) > 2 * r:
        return 0
    return factorials(degrees) // factorials(2 * r - x for x in degrees)


def compressed(n, b):
    r = sum(b)
    v = [r - i + j for i, j in zip(n, b)]
    if min(v) < 0:
        return 0
    return f(r) * factorials(n) // (factorials(b) * factorials(v))


def laplacian_term(c, powers, d):
    # Coefficient of L^d after replacing y by G0*x, and dividing by d! (r+1)_d.
    r = sum(powers)
    total = Fraction()
    for a in indices(d):
        rem = [k - (d - i) for k, i in zip(powers, a)]
        if min(rem) < 0:
            continue
        v = prod(c[i] ** k for i, k in enumerate(rem))
        total += Fraction(
            v * factorials(powers) * f(r), factorials(rem) * factorials(a) * f(r + d)
        )
    return total


def check(r):
    pts = [(1, a, b) for a in range(r + 1) for b in range(r + 1 - a)]
    I = list(indices(r))
    for x in pts:
        y = [sum(x) - v for v in x]
        L = x[0] * x[1] + x[1] * x[2] + x[2] * x[0]
        H = {
            v: sum(L**d * laplacian_term(y, v, d) for d in range(r // 2 + 1)) for v in I
        }
        K = {v: f(r) // factorials(v) * prod(u**k for u, k in zip(x, v)) for v in I}
        for n in indices(3 * r):
            assert sum(point(n, a) * K[a] for a in I) == sum(
                compressed(n, b) * H[b] for b in I
            )
    print(r, len(I), comb(3 * r + 2, 2))


if __name__ == "__main__":
    for m in range(1, 6):
        check(m)
