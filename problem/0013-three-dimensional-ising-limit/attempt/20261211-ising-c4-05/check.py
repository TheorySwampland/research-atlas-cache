"""Finite twists in a reflection-symmetric ferromagnet.

Use uv run --no-project python -B check.py
"""
from fractions import Fraction
from itertools import product


def swap_table(edges, n=4):
    conf = list(product((-1, 1), repeat=n))

    def amplitude(s):
        value = 1
        for i, j, weight in edges:
            if s[i] == s[j]:
                value *= weight
        return value

    psi = {s: amplitude(s) for s in conf}
    norm = sum(w * w for w in psi.values())

    def swap(A):
        numerator = 0
        for s, x in psi.items():
            for t, y in psi.items():
                u = tuple(t[i] if A >> i & 1 else s[i] for i in range(n))
                v = tuple(s[i] if A >> i & 1 else t[i] for i in range(n))
                numerator += x * y * psi[u] * psi[v]
        return Fraction(numerator, norm * norm)

    return [swap(A) for A in range(1 << n)]


def test_chain():
    for weight in (2, 3, 4, 5, 6, 8):
        table = swap_table([(0, 1, weight), (1, 2, 2), (2, 3, weight)])
        diff = table[1] * table[7] - table[3] * table[5]
        print(weight, *[table[i] for i in (1, 7, 3, 5)], diff)


if __name__ == "__main__":
    test_chain()
