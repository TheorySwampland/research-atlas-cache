"""Independent exact spin and current sums on a finite ferromagnetic graph.

An edge (i, j, a, b) has exp(J_ij) = a/b. A bit set describes a set of
vertices or edges. An absent vertex is omitted from the induced graph.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from math import prod


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def subsets(mask):
    part = mask
    while True:
        yield part
        if part == 0:
            return
        part = (part - 1) & mask


def components(n, edges, support):
    table = [1 << i for i in range(n)]
    for k in bits(support):
        i, j, *_ = edges[k]
        merged = table[i] | table[j]
        for v in bits(merged):
            table[v] = merged
    return tuple(table)


def union_of(table, marks):
    reached = 0
    for i in bits(marks):
        reached |= table[i]
    return reached


def convolve(left, right):
    """OR convolution by subset summation and inversion, in exact integers."""
    a, b = left.copy(), right.copy()
    length = len(a)
    for j in range(length.bit_length() - 1):
        bit = 1 << j
        for m in range(length):
            if m & bit:
                a[m] += a[m ^ bit]
                b[m] += b[m ^ bit]
    out = [x * y for x, y in zip(a, b)]
    for j in range(length.bit_length() - 1):
        bit = 1 << j
        for m in range(length):
            if m & bit:
                out[m] -= out[m ^ bit]
    assert min(out) >= 0 and sum(out) == sum(left) * sum(right)
    return out


class Graph:
    def __init__(self, n, edges):
        self.n = n
        self.edges = tuple(edges)
        self.full = (1 << n) - 1
        self.denom = prod(2 * a * b for _, _, a, b in edges)
        self.spin = cache(self._spin)
        self.row = cache(self._row)
        self.current = cache(self._current)

    def spin_states(self, active):
        edges = [(i, j, a, b) for i, j, a, b in self.edges
                 if active >> i & active >> j & 1]
        denom = prod(a * b for _, _, a, b in edges) << active.bit_count()
        for plus in subsets(active):
            sig = [0] * self.n
            for i in bits(active):
                sig[i] = 1 if plus >> i & 1 else -1
            weight = prod(a*a if sig[i] == sig[j] else b*b for i, j, a, b in edges)
            yield sig, F(weight, denom)

    def _spin(self, active):
        """Return fair-prior Z and the covariance with zero rows at missing sites."""
        z = F(0)
        values = [[F(0)] * self.n for _ in range(self.n)]
        for sig, mass in self.spin_states(active):
            z += mass
            for i in bits(active):
                for j in bits(active):
                    values[i][j] += mass * sig[i] * sig[j]
        return z, [[val / z for val in row] for row in values]

    def _row(self, support):
        return components(self.n, self.edges, support)

    def _current(self, sources):
        """Sum exact weights by support, using even, odd and absent edge sectors."""
        size = 1 << len(self.edges)
        counts = [0] * size
        for odd in range(size):
            parity = 0
            for k in bits(odd):
                i, j, *_ = self.edges[k]
                parity ^= (1 << i) ^ (1 << j)
            if parity != sources:
                continue
            for even in subsets((size - 1) ^ odd):
                mass = 1
                for k, (_, _, a, b) in enumerate(self.edges):
                    if odd >> k & 1:
                        mass *= a*a - b*b
                    elif even >> k & 1:
                        mass *= (a-b)**2
                    else:
                        mass *= 2*a*b
                counts[odd | even] += mass
        z, g = self.spin(self.full)
        if sources:
            i, j = bits(sources)
            z *= g[i][j]
        assert F(sum(counts), self.denom) == z
        return counts

    def pair_law(self, sources):
        """Sourced and sourceless current, grouped by their joint components."""
        masses = convolve(self.current(sources), self.current(0))
        law = defaultdict(int)
        for m, mass in enumerate(masses):
            if mass:
                law[self.row(m)] += mass
        return law


def inverse(matrix):
    n = len(matrix)
    rows = [list(row) + [F(i == j) for j in range(n)]
            for i, row in enumerate(matrix)]
    for i in range(n):
        pivot = rows[i][i]
        assert pivot > 0
        rows[i] = [v / pivot for v in rows[i]]
        for j in range(n):
            if i != j:
                factor = rows[j][i]
                rows[j] = [a - factor*b for a, b in zip(rows[j], rows[i])]
    return [row[n:] for row in rows]


def check_psd(matrix):
    """Exact symmetric Schur elimination, including zero pivots."""
    assert matrix == [list(row) for row in zip(*matrix)]
    for k, row in enumerate(matrix):
        assert row[k] >= 0
        if not row[k]:
            assert all(v == 0 for v in row[k:])
            continue
        for i in range(k+1, len(matrix)):
            for j in range(k+1, len(matrix)):
                matrix[i][j] -= matrix[i][k]*row[j] / row[k]
