"""Exact temporal-gauge coefficients with one incident long leg."""
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache


def scale(a, u):
    return tuple(a * e for e in u)


def plus(u, v):
    return tuple(x + y for x, y in zip(u, v))


def solve(q, shift=Q(0), equal=False):
    # Basis (e, U, r, z, f), r^2=-|U|^2, z^2=0, r.z=1, f^2=1.
    height = q * (q - 1) * (1 - 4 * shift**2)
    long = Q(2 * q - 1, 2) + shift
    e, u, r, z, f = (tuple(Q(i == j) for i in range(5)) for j in range(5))
    p = plus(u, r)
    zero = scale(0, e)
    middle = plus(u, scale((2*q-1) * shift, e))
    center = [scale(Q(-1, 2), e), middle, scale(Q(1, 2), e)]

    def dot(x, y):
        return (x[0] * y[0] + height * (x[1] * y[1] - x[2] * y[2])
                + x[2] * y[3] + x[3] * y[2] + x[4] * y[4])

    @lru_cache(None)
    def triples(m):
        return tuple((i, j, m - i - j) for i in range(m + 1)
                     for j in range(m - i + 1))

    def compute(a):
        field = {(0, 0, 0): {(j, j): center[j] for j in range(3)},
                 (1, 0, 0): {(1, 0): a},
                 (0, 1, 0): {(0, 2): p},
                 (0, 0, 1): {(2, 0): p if equal else z}}
        top = (1, q, q - 1)
        indices = product(range(2), range(q + 1), range(q))
        for idx in sorted(indices, key=sum):
            if sum(idx) < 2:
                continue
            force = {}
            for split in product(*(triples(m) for m in idx)):
                pieces = tuple(zip(*split))
                if idx in pieces:
                    continue
                aa, bb, cc = (field[d] for d in pieces)
                for (i, j), x in aa.items():
                    for (jj, k), y in bb.items():
                        if jj != j:
                            continue
                        for (kk, l), r in cc.items():
                            if kk != k:
                                continue
                            term = plus(plus(scale(dot(x, y), r),
                                             scale(-2 * dot(x, r), y)),
                                        scale(dot(y, r), x))
                            force[i, l] = plus(force.get((i, l), zero), term)
            if idx == top:
                return force.get((1, 2), zero)
            omega = idx[1] + idx[2] - idx[0] * long
            assert omega
            field[idx] = {}
            for (i, j), rhs in force.items():
                if rhs == zero:
                    continue
                d = plus(center[i], scale(-1, center[j]))
                field[idx][i, j] = scale(
                    1 / (omega**2 - dot(d, d)),
                    plus(rhs, scale(-dot(d, rhs) / omega**2, d)))
        raise AssertionError("top coefficient not reached")

    return dot(f, compute(f))


def predicted(q, shift=Q(0)):
    height = q * (q - 1) * (1 - 4 * shift**2)
    prefix = Q(1)
    value = Q(1)
    coefficient = Q(1)
    for j in range(1, q + 1):
        coefficient *= Q((2*j-3-2*shift)*(j-1-q), j*(2*j+1-2*q-2*shift))
        prefix += coefficient
        value += prefix**2
    assert prefix == 0
    return 2 * height * value / (2**(q-1) * coefficient)


def parallel(q, shift):
    height = q * (q - 1) * (1 - 4 * shift**2)
    a = Q(2 * q - 1, 2) + shift
    b = Q(2 * q - 1, 2) - shift
    value = -2 * height
    for k in range(1, 2*q-1):
        value *= Q(-2 * height, (k-a)**2 - (b if k % 2 else a)**2)
    return value


if __name__ == "__main__":
    for q in range(2, 7):
        for shift in (Q(0), Q(1, 4), Q(-1, 3)):
            answer = solve(q, shift)
            assert answer == predicted(q, shift)
            other = solve(q, shift, equal=True)
            assert other == parallel(q, shift)
            print(q, shift, answer, other)
