"""Exact exchange property and a bracket zero outside the split facet."""
from itertools import combinations


def physical_sets(n):
    pairs = [{i, i % n + 1} for i in range(1, n + 1)]
    return {frozenset(a | b) for a, b in combinations(pairs, 2) if not a & b}


def minor(x, y):
    return x[0] * y[1] - x[1] * y[0]


for n in range(6, 33):
    sets = physical_sets(n)
    for s in sets:
        for i in s:
            assert any((s - {i}) | {j} in sets for j in range(1, n + 1) if j not in s)

c = [(0, -1), (0, 0), (1, 0), (0, 0), (0, 0), (1, 0), (1, 0)]
kernel = [1, -6, 15, -20, 15, -6, 1]
assert all(sum(kernel[j - 1] * j**p for j in range(1, 8)) == 0 for p in range(6))
assert all(minor(x, y) >= 0 for x, y in combinations(c, 2))
zeros = {
    tuple(sorted(s))
    for s in physical_sets(7)
    if all(minor(c[i - 1], c[j - 1]) == 0
           for i, j in combinations(sorted(set(range(1, 8)) - s), 2))
}
assert len(zeros) == 10 and (1, 2, 4, 5) in zeros
shifted = [(15*x - d, 15*y) for (x, y), d in zip(c, kernel)]
assert shifted[2] == (0, 0)
assert minor(shifted[0], shifted[4]) == -225 < 0
assert minor(shifted[0], shifted[1]) == 90 > 0
print("Exchange property passed for 6 <= n <= 32; extra-zero fixture passed.")
