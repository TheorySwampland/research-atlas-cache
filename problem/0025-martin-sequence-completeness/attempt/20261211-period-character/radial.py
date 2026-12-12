"""Exact conical integral of the first radial term."""

from fractions import Fraction
from itertools import permutations, product


def evaluation(n=1, m=1):
    return sum(
        sector(sig, perm, n, m)
        for sig in product((1, -1), repeat=4)
        for perm in permutations(range(4))
    )


def sector(sig, perm, n, m):
    total = Fraction()

    def vec(i):
        return [sig[i] * int(k <= perm[i]) for k in range(4)]

    def dif(i, j):
        s = 1 if sig[i] * (1 + perm[i]) > sig[j] * (1 + perm[j]) else -1
        u = [(a - b) * s for a, b in zip(vec(i), vec(j))]
        return (s, u)

    def ab(i):
        return [t * sig[i] for t in vec(i)]

    def length_diff(i, j):
        return [u - v for u, v in zip(ab(i), ab(j))]

    def tri(i, j, q, h):
        return [
            q * (v + w) + (q - h) * d for v, w, d in zip(ab(i), ab(j), dif(i, j)[1])
        ]

    for a, b in product((1, -1), repeat=2):
        w = [
            sum(v)
            for v in zip(tri(0, 1, n, a), tri(2, 3, m, b), dif(0, 2)[1], dif(1, 3)[1])
        ]
        K = Fraction(16 * a * b * dif(0, 1)[0] * dif(2, 3)[0], n * n * m * m)
        for v in w:
            assert v > 0
            K /= v
        for i, x in enumerate(length_diff(0, 1)):
            for j, y in enumerate(length_diff(2, 3)):
                total += K * x * y * (1 + int(i == j)) / (w[i] * w[j])
    return total


if __name__ == "__main__":
    q = evaluation()
    assert q == Fraction(26087, 2592)
    print(q)
