"""Recompute (5) in arc.md from K4 and the triangular Schur complement."""

import functools
import operator
from collections import Counter
from itertools import combinations, product
from math import comb, factorial, prod

from response import boundary, unfold

EDGES = tuple(combinations(range(4), 2))
# Three edges on four vertices fail to form a tree exactly for a triangle.
TREES = tuple(t for t in combinations(EDGES, 3) if len(set(sum(t, ()))) == 4)


def rooted_vector(tree, root):
    reached = {root}
    out = set()
    while len(reached) < 4:
        for i, j in tree:
            if i in reached and j not in reached:
                reached.add(j)
                out.add((j, i))
            elif j in reached and i not in reached:
                reached.add(i)
                out.add((i, j))
    return tuple(int(e in tree) for e in EDGES) + tuple(
        int((0, i) in out) for i in (1, 2, 3)
    )


OPTIONS = {i: [rooted_vector(t, i) for t in TREES] for i in (0, 1, 2)}


def extend(d, root, r, remaining):
    new = Counter()
    for x, w in d.items():
        for y in OPTIONS[root]:
            t = tuple(a + b for a, b in zip(x, y))
            if max(t[:6]) > r or min(t[:6]) + remaining < r:
                continue
            new[t] += w
    return new


def tree_histogram(r):
    d = Counter({(0,) * 9: 1})
    for k in range(r):
        d = extend(d, 1, r, 2 * r - k - 1)
    results = Counter()
    for h in range(r + 1):
        entries = d
        for k in range(r):
            entries = extend(entries, 0 if k < h else 2, r, r - k - 1)
        for t, value in entries.items():
            results[t[-3:] + (h,)] += value * comb(r, h) ** 2
    return results


def triangle_factor(r, diagonal):
    return sum(
        factorial(r)
        * prod(comb(t, b) for t, b in zip(diagonal, g))
        // (factorial(r - sum(g)) * prod(factorial(b) for b in g))
        for g in product(*(range(i + 1) for i in diagonal))
        if sum(g) <= r
    )


def matrix_histogram(r):
    result = Counter()
    for a, b, c, d in product(range(r + 1), repeat=4):
        m = [
            [a, b, r - a - b],
            [c, d, r - c - d],
            [r - a - c, r - b - d, a + b + c + d - r],
        ]
        if min(functools.reduce(operator.iadd, m, [])) < 0:
            continue
        mult = factorial(r) ** 3 // prod(factorial(i) for row in m for i in row)
        mult *= triangle_factor(r, [a, d, m[2][2]])
        for i, j, k in product(range(b + 1), range(d + 1), range(m[2][1] + 1)):
            h = r - i - j - k
            result[a + i, c + j, r - a - c + k, h] += (
                mult * comb(b, i) * comb(d, j) * comb(m[2][1], k) * comb(r, h)
            )
    return result


def polynomials(r, H):
    left, right = Counter(), Counter()
    for (x, y, z, t), value in H.items():
        for k in range(r + 1):
            left[x + k] += value * comb(y, k) * comb(2 * r - y, r - k)
            right[z + k] += value * comb(y + t, k) * comb(2 * r - y - t, r - k)
    return left, right


def verify_triangle(r):
    e = ((6, 7), (6, 8), (7, 8)) + tuple((i, 6 + i // 2) for i in range(6))
    terms = Counter({tuple(sorted(e * r)): 1})
    for i in [6, 7, 8]:
        terms = unfold(terms, i)
    for monomial, value in terms.items():
        n = Counter(monomial)
        h = [n[i, i + 1] for i in (0, 2, 4)]
        assert value * prod(factorial(count) for count in n.values()) == factorial(
            r
        ) ** 9 * triangle_factor(r, h)
    return len(terms)


def verify(r):
    H = tree_histogram(r)
    assert matrix_histogram(r) == H
    A, B = polynomials(r, H)
    for label, poly in [(31, A), (35, B)]:
        total = sum(poly.values())
        assert total == sum(H.values()) * comb(2 * r, r)
        assert 8 * sum(k * v for k, v in poly.items()) == 7 * r * total
        if r <= 2:
            baseline = boundary(label, r)
            for i in range(2 * r + 1):
                assert poly[i] * factorial(r) ** 10 == baseline[i, 2 * r - i, 0]
    print(r, len(H), verify_triangle(r), all(A[i] == B[i] for i in range(2 * r + 1)))


if __name__ == "__main__":
    for index in range(1, 4):
        verify(index)
