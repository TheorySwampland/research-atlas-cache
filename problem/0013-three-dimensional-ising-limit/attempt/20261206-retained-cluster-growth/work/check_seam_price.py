"""Exact finite-graph checks for pricing a softened FK contact and a two-port region."""

from fractions import Fraction as Q
from itertools import product
from math import prod


def partition(n, edges, mask):
    groups = list(range(n))
    for i, (a, b, _) in enumerate(edges):
        if mask >> i & 1:
            old, new = groups[b], groups[a]
            groups = [new if g == old else g for g in groups]
    return groups


def fk_records(masses, seeds, edges):
    rows = []
    for mask in range(1 << len(edges)):
        group = partition(len(masses), edges, mask)
        weight = 2 ** len(set(group)) * prod(
            2 * t / (1 - t) for i, (_, _, t) in enumerate(edges) if mask >> i & 1
        )
        size = {g: sum(w for w, h in zip(masses, group) if h == g) for g in group}
        marked = {group[i] for i in seeds}
        rows.append((mask, Q(weight), group, size, marked, max(size[g] for g in marked)))
    return rows


def mean(rows, read):
    return sum(r[1] * read(r) for r in rows) / sum(r[1] for r in rows)


def check_price():
    edges = [(0, 1, Q(1, 5)), (0, 2, Q(2, 5)), (1, 2, Q(1, 4)),
             (2, 3, Q(1, 3)), (3, 4, Q(1, 5)), (3, 5, Q(1, 2)), (4, 5, Q(2, 7))]
    rows = fk_records([2, 7, 5, 4, 8, 1, 11], (0, 4, 6), edges)
    physical = lambda row: row[-1]
    cases = 0
    for order in ([0, 3, 6, 1], [3, 1, 0, 6], [6, 1, 3, 0]):
        prefixes = [(Q(1), rows)]
        cost = 0
        for i in order:
            a, b, t = edges[i]
            next_layer = []
            for chance, conditional in prefixes:
                closed = [r for r in conditional if not (r[0] >> i & 1)]
                opened = [r for r in conditional if r[0] >> i & 1]
                connected = lambda r: r[2][a] == r[2][b]
                g = mean(closed, connected)
                q = t * (1 + g) / (1 + t * g)
                assert q == mean(conditional, lambda r: r[0] >> i & 1)

                def merger(r):
                    ga, gb = r[2][a], r[2][b]
                    if ga == gb or not ({ga, gb} & r[4]):
                        return 0
                    return max(0, r[3][ga] + r[3][gb] - physical(r))

                df = mean(opened, physical) - mean(closed, physical)
                cov = mean(closed, lambda r: physical(r) * connected(r)) - mean(closed, physical) * g
                assert cov >= 0
                assert df == (mean(closed, merger) + cov) / (1 + g)
                if i == 3:
                    assert g == 0 and df > 0
                cost += chance * (q - t) * df
                next_layer.extend(((chance * (1 - t), closed), (chance * t, opened)))
                cases += 1
            prefixes = next_layer
        floor = sum(chance * mean(conditional, physical) for chance, conditional in prefixes)
        assert mean(rows, physical) - floor == cost > 0
    return cases


def ising(n, edges):
    return [(s, prod(1 + t * s[a] * s[b] for a, b, t in edges))
            for s in product((-1, 1), repeat=n)]


def path_prefix_bound(n, edges, start, end, steps):
    graph = [[] for _ in range(n)]
    for a, b, t in edges:
        graph[a].append((b, t))
        graph[b].append((a, t))

    def extend(site, seen, left):
        if site == end or left == 0:
            return Q(1)
        return sum(t * extend(w, seen | {w}, left - 1) for w, t in graph[site] if w not in seen)

    return min(1, extend(start, {start}, steps))


def check_two_port():
    side_a = [(0, 1, Q(1, 5)), (0, 2, Q(1, 4)), (1, 2, Q(1, 3))]
    side_b = [(3, 4, Q(2, 5)), (4, 5, Q(1, 4)), (3, 5, Q(1, 7))]
    weights = (4, 2, 1, 3, 10, 5)
    t1, t2 = Q(1, 3), Q(2, 7)
    base = ising(6, side_a + side_b)
    def avg(rows, read):
        return mean(rows, lambda r: read(r[0]))
    mass_b = lambda s: sum(w * s[i] for i, w in enumerate(weights) if i >= 3)
    def corr(rows, i, j):
        return avg(rows, lambda s: s[i] * s[j])

    for a2, b2 in product((0, 2), (3, 5)):
        a1, b1 = 0, 3
        between = [(a1, b1, t1), (a2, b2, t2)]
        edges = side_a + side_b + between
        full = ising(6, edges)
        g_a, g_b = corr(base, a1, a2), corr(base, b1, b2)
        z = 1 + t1 * t2 * g_a * g_b
        assert sum(r[1] for r in full) == z * sum(r[1] for r in base)
        for x, y in product(range(3), range(3, 6)):
            total = sum(t * corr(base, x, a) * corr(base, b, y) for a, b, t in between)
            assert corr(full, x, y) == total / z
        u = t1 * t2 * g_b
        h1 = t1 * avg(base, lambda s: s[b1] * mass_b(s))
        h2 = t2 * avg(base, lambda s: s[b2] * mass_b(s))
        c1, c2 = (h1 - u * h2) / (1 - u * u), (h2 - u * h1) / (1 - u * u)
        assert min(c1, c2) >= 0
        reduced = ising(3, side_a + [(a1, a2, u)])
        for x in range(3):
            fixed = avg(full, lambda s: s[x] * sum(w * sign for w, sign in zip(weights, s)))
            coarse = avg(reduced, lambda s: s[x] * (sum(weights[i] * s[i] for i in range(3))
                                                    + c1 * s[a1] + c2 * s[a2]))
            assert fixed == coarse
        fk = fk_records(weights, (0, 4), edges)
        assert mean(fk, lambda r: not r[0] >> 6) == (1 - t1) * (1 - t2) / z


def check_adaptive_loop():
    edges = [(0, 1, Q(1, 5)), (1, 2, Q(1, 4)), (2, 0, Q(1, 3)),
             (0, 3, Q(2, 5)), (1, 3, Q(2, 7)), (2, 4, Q(1, 7))]
    n = 5
    parity = []
    for mask in range(1 << len(edges)):
        degree = [0] * n
        weight = Q(1)
        for i, (a, b, t) in enumerate(edges):
            if mask >> i & 1:
                degree[a] ^= 1
                degree[b] ^= 1
                weight *= t
        if not any(degree):
            parity.append((mask, weight))
    loop_z = sum(w for _, w in parity)
    joint = [Q(0)] * (1 << len(edges))
    for draw in range(len(joint)):
        p = prod(t if draw >> i & 1 else 1 - t for i, (_, _, t) in enumerate(edges))
        for loop, weight in parity:
            joint[draw | loop] += p * weight / loop_z
    physical = fk_records([1] * n, (0,), edges)
    fk_z = sum(r[1] for r in physical)
    assert joint == [r[1] / fk_z for r in physical]
    cases = 0
    for i, (a, b, t) in enumerate(edges):
        for seen in range(1 << len(edges)):
            if seen >> i & 1:
                continue
            residual = [link for j, link in enumerate(edges) if j != i and not (seen >> j & 1)]
            g = mean(ising(n, residual), lambda r: r[0][a] * r[0][b])
            for depth in range(1, n + 1):
                assert g <= path_prefix_bound(n, residual, a, b, depth)
            lower = t * g / (1 + t * g)
            for report in {mask & seen for mask, _ in parity}:
                matching = [r for r in parity if r[0] & seen == report]
                actual = mean(matching, lambda r: r[0] >> i & 1)
                assert actual >= lower
                if not seen:
                    assert actual == lower
                cases += 1
    return cases


if __name__ == "__main__":
    price = check_price()
    check_two_port()
    parity = check_adaptive_loop()
    print(f"Exact checks passed for {price} FK prefixes, 4 two-port geometries and {parity} parity queries.")
