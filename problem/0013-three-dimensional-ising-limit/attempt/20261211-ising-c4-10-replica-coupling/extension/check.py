"""Exact finite checks for majority.md, tree.md and boolean.md.

Run with uv run --no-project python -B extension/check.py.
"""

from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import prod


def subsets(mask):
    sub = mask
    while sub:
        yield sub
        sub = (sub - 1) & mask
    yield 0


def df(k):
    return prod(range(k, 0, -2))


def c(l):
    assert l % 2
    return (-1) ** (l // 2) * df(l - 2)


def monomial(mask, x):
    return prod(a for j, a in enumerate(x) if mask >> j & 1)


def majority(k):
    """Test the Fourier expansion at the vertices, grouped by sign count."""
    d = k % 2
    size = (1 << k) - 1
    for positives in range(k + 1):
        x = (1,) * positives + (-1,) * (k - positives)
        total = sum(c(a.bit_count()) * df(k - a.bit_count() - d)
                    * monomial(a, x) for a in subsets(size) if a.bit_count() % 2)
        sign = (sum(x) > 0) - (sum(x) < 0)
        assert total == df(k - d) * sign


def child(i):
    return (i,)


# The root has three children. The first is a three-leaf gate.
shape = ((child(0), child(1), child(2)), child(3), child(4))
n = 5
all_leaves = (1 << n) - 1


@cache
def support(tree):
    if len(tree) == 1:
        return 1 << tree[0]
    return sum(map(support, tree))


def gate_data(tree):
    if tree == shape:
        return Q(1, 5), Q(1, 2**12)
    return Q(2, 3), Q(1, 2**11)


@cache
def weight(tree, mask, use_majority):
    assert mask & ~support(tree) == 0
    if len(tree) == 1:
        return Q(1)
    scale, edge = gate_data(tree)
    k = sum((mask & support(t)).bit_count() % 2 for t in tree)
    d = k % 2
    m = df(k - 1 if use_majority else k + d - 1)
    return m * scale ** (k - d) * edge ** k * prod(
        weight(t, mask & support(t), use_majority) for t in tree)


@cache
def coefficient(tree, mask, use_majority):
    if not mask:
        return Q(1)
    if mask.bit_count() % 2 == 0:
        return Q(0)
    if len(tree) == 1:
        return Q(1)
    children = [t for t in tree if mask & support(t)]
    l = len(children)
    if l % 2 == 0:
        return Q(0)
    scale, edge = gate_data(tree)
    a = edge if use_majority else edge * Q(2, 3)
    return c(l) * scale ** (l - 1) * a**l * prod(
        coefficient(t, mask & support(t), use_majority) for t in children)


def disjoint(tree, a, b):
    if len(tree) == 1:
        return True
    return all(not ((a & support(t)).bit_count() % 2
                    and (b & support(t)).bit_count() % 2)
               and disjoint(t, a, b) for t in tree)


@cache
def response(d, use_majority):
    ww = weight(shape, d, use_majority)
    terms = {a: coefficient(shape, a, use_majority)
             * weight(shape, a ^ d, use_majority) / ww
             for a in subsets(all_leaves) if a.bit_count() % 2
             and (not use_majority or disjoint(shape, a, a ^ d))}
    values = {x: sum(val * monomial(a, x) for a, val in terms.items())
              for x in product((-1, 1), repeat=n)}
    for x, value in values.items():
        for i in range(n):
            if x[i] == -1:
                assert value <= values[x[:i] + (1,) + x[i + 1:]]
        if d.bit_count() % 2:
            assert abs(value) <= 1
            if use_majority:
                assert abs(value) == 1
    return values


# A physical 4-cycle, three different nonzero couplings. The fifth
# leaf is a repeated site, the root probe is at physical site 1.
vertices = (0, 1, 2, 3, 0)
edges = ((0, 1, Q(1, 2)), (1, 2, Q(2, 5)), (2, 3, Q(1, 3)), (3, 0, Q(1, 2)))
states = {x: prod(1 + t * x[a] * x[b] for a, b, t in edges)
          for x in product((-1, 1), repeat=4)}


def leaves(s):
    return tuple(s[j] for j in vertices)


def check_table(use_majority):
    for u in states:
        left = right = Q(0)
        for t, mass in states.items():
            s = tuple(a*b for a, b in zip(t, u))
            mass *= states[s] * t[1]
            for d in subsets(all_leaves):
                if d.bit_count() % 2:
                    w = mass * weight(shape, d, use_majority) * monomial(d, leaves(t))
                    right += w
                    left += w * response(d, use_majority)[leaves(u)]
        assert abs(left) <= right


for k in range(13):
    majority(k)
for version in (False, True):
    for d in range(1 << n):
        response(d, version)
    check_table(version)
print("Exact checks passed for 91 sign counts, 2048 tree values and 32 overlap tables")
