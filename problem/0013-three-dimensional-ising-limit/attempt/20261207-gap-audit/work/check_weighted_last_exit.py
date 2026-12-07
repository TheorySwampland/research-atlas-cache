"""Exact checks of the two cut boundaries and the unrestricted prefix count."""
from fractions import Fraction
from functools import cache
from itertools import product

edges = ((0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5))
n = 6
all_edges = (1 << len(edges)) - 1
incident = [[] for _ in range(n)]
for i, (x, y) in enumerate(edges):
    incident[x].append((i, y))
    incident[y].append((i, x))

# Use an inhomogeneous ferromagnet, including on the two cycles.
t = tuple(Fraction(i % 3 + 1, i % 3 + 4) for i in range(len(edges)))
source, weight = [], []
for mask in range(all_edges + 1):
    boundary, value = 0, Fraction(1)
    for i, (x, y) in enumerate(edges):
        if mask & (1 << i):
            boundary ^= (1 << x) ^ (1 << y)
            value *= t[i]
    source.append(boundary)
    weight.append(value)


@cache
def z(graph, boundary=0):
    return sum(weight[mask] for mask in range(all_edges + 1)
               if not mask & ~graph and source[mask] == boundary)


@cache
def g(graph, x, y):
    return z(graph, (1 << x) ^ (1 << y)) / z(graph)


def check_cuts():
    count, largest = 0, Fraction()
    for assignment in product(range(3), repeat=n):
        a_set, b_set, outer = ([x for x in range(n) if assignment[x] == label]
                               for label in (1, 2, 0))
        if not a_set or not b_set or any({assignment[x], assignment[y]} == {1, 2}
                                        for x, y in edges):
            continue
        domain = sum(1 << i for i, (x, y) in enumerate(edges)
                     if x in outer and y in outer)
        for a, b in product(a_set, b_set):
            def charges(root, group):
                return {x: sum(t[i] * g(all_edges, root, y)
                               for i, y in incident[x] if y in group) for x in outer}

            left, right = charges(a, a_set), charges(b, b_set)
            transfer = sum(left[u] * right[v] * g(domain, u, v)
                           for u, v in product(outer, repeat=2))
            ratio = g(all_edges, a, b) / transfer
            assert ratio <= (1 + max(map(len, incident))) ** 2
            largest = max(largest, ratio)
            count += 1
    print("cut-anchor-pairs", count, "largest-left/right-before-degree-factor", largest)


def check_prefixes():
    checked, repeated = 0, 0
    for graph in range(1, all_edges + 1):
        for x, y in product(range(n), repeat=2):
            boundary = (1 << x) ^ (1 << y)
            masses = {}
            for odd in range(all_edges + 1):
                if odd & ~graph or source[odd] != boundary:
                    continue
                at, queried, used = x, 0, 0
                trail = ()
                while True:
                    if at == y:
                        key = (trail, queried, used)
                        masses[key] = masses.get(key, 0) + weight[odd]
                    for i, to in incident[at]:
                        bit = 1 << i
                        if not (graph & bit) or queried & bit:
                            continue
                        queried |= bit
                        if odd & bit:
                            used |= bit
                            at = to
                            trail += (i,)
                            break
                    else:
                        break
            for (_, queried, used), mass in masses.items():
                assert mass == weight[used] * z(graph & ~queried)
            total = sum(masses.values())
            normalizer = z(graph, boundary)
            assert total <= (len(incident[y]) + 1) * normalizer
            checked += len(masses)
            repeated += int(total > normalizer)
    assert repeated
    print("verified-prefix-masses", checked, "graph-endpoint-pairs-with-returns", repeated)


def check_signed_vacuum_clusters():
    # Four-cycle at exp(J)=2. Even edges are positive with probability 1/5.
    ring = [(0, 1), (1, 2), (2, 3), (3, 0)]
    ring_t, rho = Fraction(3, 5), Fraction(1, 5)
    support = {}
    for odd in (0, 15):
        for opened in range(16):
            if odd & ~opened:
                continue
            extra = (opened ^ odd).bit_count()
            value = ring_t ** odd.bit_count() * rho ** extra
            value *= (1 - rho) ** (4 - opened.bit_count())
            support[opened] = support.get(opened, 0) + value / (1 + ring_t ** 4)
    assert sum(support.values()) == 1
    moments = [Fraction(0) for _ in range(16)]
    for red, blue in product(support, repeat=2):
        groups = [{i} for i in range(4)]
        for i, (x, y) in enumerate(ring):
            if not ((red | blue) & (1 << i)):
                continue
            joined = set.union(*(c for c in groups if x in c or y in c))
            groups = [c for c in groups if c.isdisjoint(joined)] + [joined]
        for marks in range(16):
            if all(sum((marks >> i) & 1 for i in c) % 2 == 0 for c in groups):
                moments[marks] += support[red] * support[blue]

    spin_sum = [0] * 16
    for spins in product((-1, 1), repeat=4):
        weight = 4 ** sum(spins[x] == spins[y] for x, y in ring)
        for marks in range(16):
            sign = (-1) ** sum(spins[i] == -1 for i in range(4) if marks & (1 << i))
            spin_sum[marks] += weight * sign
    for marks, moment in enumerate(moments):
        assert moment == Fraction(spin_sum[marks], spin_sum[0]) ** 2
    print("double-vacuum-signed-cluster-moments", len(moments),
          "all-four-spin-moment", moments[-1])


if __name__ == "__main__":
    check_cuts()
    check_prefixes()
    check_signed_vacuum_clusters()
