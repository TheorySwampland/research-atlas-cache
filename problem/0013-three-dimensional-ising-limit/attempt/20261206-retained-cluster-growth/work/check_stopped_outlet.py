"""Rational checks for the stopped response, the local change of measure, and variance loss."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import prod

from check_pair_matching import parallel
from check_protected_face import determinant, fk_table
from check_seam_price import ising, partition


def solve(matrix, right):
    size = len(right)
    rows = [list(row) + [b] for row, b in zip(matrix, right, strict=True)]
    for j in range(size):
        pivot = next(i for i in range(j, size) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        scale = rows[j][j]
        rows[j] = [x / scale for x in rows[j]]
        for i in range(size):
            if i != j:
                scale = rows[i][j]
                rows[i] = [x - scale * y for x, y in zip(rows[i], rows[j], strict=True)]
    return [row[-1] for row in rows]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def sub(matrix, ids):
    return [[matrix[i][j] for j in ids] for i in ids]


def check_psd(matrix):
    for n in range(1, len(matrix) + 1):
        for ids in combinations(range(len(matrix)), n):
            assert determinant(sub(matrix, ids)) >= 0


def correlation(n, edges):
    states = ising(n, edges)
    total = Q(sum(p for _, p in states))
    return [[sum(s[i] * s[j] * p for s, p in states) / total for j in range(n)] for i in range(n)]


def field_partition(n, edges, strengths, excluded=()):
    kept = [e for e in edges if e[0] not in excluded and e[1] not in excluded]
    states = ising(n, kept)
    total = Q(sum(p for _, p in states))
    return (
        sum(
            p * prod(1 + t * s[z] for z, t in strengths.items() if z not in excluded)
            for s, p in states
        )
        / total
    )


def check_component_price():
    n = 5
    edges = [
        (0, 1, Q(1, 3)),
        (1, 2, Q(2, 5)),
        (0, 2, Q(1, 4)),
        (2, 3, Q(1, 2)),
        (3, 4, Q(1, 5)),
        (0, 4, Q(2, 7)),
    ]
    mass = (4, 2, 7, 3, 9)
    native = {0: Q(1, 2), 1: Q(2, 5), 3: Q(1, 3)}
    cool = {z: t * Q(4, 5) for z, t in native.items()}
    tips = tuple(cool)
    g = correlation(n, edges)
    f = [dot(g[z], mass) for z in tips]
    a = sub(g, tips)
    for i, z in enumerate(tips):
        a[i][i] += cool[z] ** (-2) - 1
    projection_squared = dot(f, solve(a, f))
    direction = {z: mass[z] * cool[z] ** 2 for z in tips}
    diagonal = sum(mass[z] * v for z, v in direction.items())
    direct = sum(mass[z] * cool[z] for z in tips)
    normalizer = field_partition(n, edges, native)
    free_events, pinned_events = defaultdict(Q), defaultdict(Q)
    projected = pinned_upper = free_upper = free_return = priced_return = pinned_return = Q(0)
    cut_site = 1
    retained_bits = sum(1 << i for i, (u, v, _) in enumerate(edges) if cut_site not in (u, v))
    free_cut = priced_cut = Q(0)
    for mask, labels, prob in fk_table(n, edges):
        surviving = partition(n, edges, mask & retained_bits)
        parts = [
            tuple(i for i, l in enumerate(labels) if l == label) for label in sorted(set(labels))
        ]

        def multiplier(c):
            return (
                prod(1 + native[z] for z in c if z in native)
                + prod(1 - native[z] for z in c if z in native)
            ) / Q(2)

        tilted = prob * prod(multiplier(c) for c in parts) / normalizer
        for c in parts:
            free_events[c] += prob
            pinned_events[c] += tilted
            m = sum(mass[z] for z in c)
            ports = [z for z in c if z in tips]
            price = 1 / multiplier(c)
            fragments = defaultdict(int)
            for z in c:
                if z != cut_site:
                    fragments[surviving[z]] += mass[z]
            destroyed = m*m-sum(w*w for w in fragments.values())
            free_cut += prob*destroyed
            priced_cut += tilted*price*destroyed
            v_sum = sum(direction[z] for z in ports)
            b = sum(direction[z] * (2 * (m - mass[z]) - v_sum + direction[z]) for z in ports)
            assert b >= 0
            projected += tilted * price * b
            q = sum(cool[z] ** 2 / (1 - cool[z] ** 2) for z in ports)
            free_upper += prob * m * m * q / (1 + q)
            pinned_upper += tilted * m * m * q / (1 + q)
            earned = m * parallel(cool[z] for z in ports)
            base = sum(mass[z] * cool[z] for z in ports)
            assert earned >= base
            free_return += prob * earned
            priced_return += tilted * price * (earned - base)
            pinned_return += tilted * earned
    assert diagonal < diagonal + projected <= projection_squared <= free_upper <= pinned_upper
    assert direct < direct + priced_return <= free_return <= pinned_return
    g_cut = correlation(n, [edge for i, edge in enumerate(edges) if retained_bits >> i & 1])
    v_full = sum(mass[i]*mass[j]*g[i][j] for i in range(n) for j in range(n))
    v_cut = sum(mass[i]*mass[j]*g_cut[i][j] for i in range(n) for j in range(n)
                if cut_site not in (i, j))
    assert 0 < priced_cut <= free_cut <= v_full-v_cut <= dot(g[cut_site], mass)**2
    for c, p0 in free_events.items():
        p1 = pinned_events[c]
        outside = field_partition(n, edges, native, c)
        inside = field_partition(n, edges, native, set(range(n)) - set(c))
        assert p1 == p0 * multiplier(c) * outside / normalizer
        assert 1 <= inside <= multiplier(c)
        assert p1 * inside / multiplier(c) <= p0


def check_collision():
    n = 4
    edges = [(0, 1, Q(1, 3)), (1, 2, Q(1, 4)), (2, 3, Q(2, 5)), (0, 3, Q(1, 5))]
    chance = {0: Q(1, 3), 1: Q(3, 5), 2: Q(2, 7), 3: Q(1, 2)}
    mass = (2, 1, 7, 3)
    exponential = paid = first = loss_cap = Q(0)
    for _, labels, p in fk_table(n, edges):
        for bits in range(1 << n):
            marked = [z for z in range(n) if bits >> z & 1]
            prob = p * prod(t if z in marked else 1 - t for z, t in chance.items())
            counted = defaultdict(int)
            loaded = defaultdict(int)
            for i, c in enumerate(labels):
                loaded[c] += mass[i]
                counted[c] += int(i in marked)
            excess = len(marked) - sum(k > 0 for k in counted.values())
            exponential += prob * 2**excess
            first += prob * sum(loaded[c] * k for c, k in counted.items())
            paid += prob * sum(loaded[c] for c, k in counted.items() if k)
            loss_cap += prob * max(loaded.values()) * excess
    assert exponential == field_partition(n, edges, chance)
    assert 0 < first - paid <= loss_cap
    g = correlation(n, edges)
    assert first == sum(chance[z] * dot(g[z], mass) for z in range(n))
    pair_weight = sum(chance[i] * chance[j] * g[i][j] for i, j in combinations(range(n), 2))
    fourth_bound = sum(
        g[i][j] * g[k][l] for (i, j, k, l) in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))
    )
    assert exponential <= 1 + pair_weight + prod(chance.values()) * fourth_bound


def check_deletion():
    n = 6
    edges = [
        (0, 1, Q(1, 3)),
        (0, 2, Q(1, 2)),
        (1, 2, Q(2, 5)),
        (1, 3, Q(3, 7)),
        (2, 4, Q(1, 5)),
        (3, 5, Q(1, 4)),
        (4, 5, Q(1, 3)),
        (1, 5, Q(1, 6)),
    ]
    g = correlation(n, edges)
    for boundary in ((0,), (0, 3), (1, 3, 4), (0, 2, 4, 5)):
        outside = [u for u in range(n) if u not in boundary]
        cut = [e for e in edges if e[0] in outside and e[1] in outside]
        free = correlation(n, cut)
        cross = [[g[i][j] for j in boundary] for i in outside]
        fit = [solve(sub(g, boundary), row) for row in cross]
        gap = [
            [free[i][j] - g[i][j] + dot(cross[k], fit[l]) for l, j in enumerate(outside)]
            for k, i in enumerate(outside)
        ]
        check_psd(gap)

    # Finite detector arms on 0 and 1 can pay for deleting their mutual bond.
    sites = (0, 1)
    soft_t = Q(3, 4)
    assert soft_t**2 / (1 - soft_t**2) > edges[0][2] / (1 - edges[0][2])
    a = sub(g, sites)
    for i in range(2):
        a[i][i] += soft_t ** (-2) - 1
    cut = correlation(n, edges[1:])
    for mass in ((1, 2, 3, 4, 5, 6), (0, 2, -1, 3, 0, -2)):
        f = [dot(g[z], mass) for z in sites]
        delta = sum(mass[i] * mass[j] * (g[i][j] - cut[i][j]) for i in range(n) for j in range(n))
        assert dot(f, solve(a, f)) >= delta


def check_inverse_derivative():
    n = 5
    edges = [(0, 1, Q(1, 3)), (1, 2, Q(2, 5)), (2, 3, Q(1, 4)), (3, 0, Q(1, 2)), (3, 4, Q(2, 7))]
    states = ising(n, edges)
    z = Q(sum(p for _, p in states))
    g = correlation(n, edges)
    for u, v, _ in edges:
        fourth = [
            [sum(p * s[i] * s[j] * s[u] * s[v] for s, p in states) / z for j in range(n)]
            for i in range(n)
        ]
        deficit = [
            [
                g[i][u] * g[v][j] + g[i][v] * g[u][j] + g[i][j] * g[u][v] - fourth[i][j]
                for j in range(n)
            ]
            for i in range(n)
        ]
        check_psd(deficit)


def check_reflection():
    n = 7
    inner = [(0, 1, Q(1, 3)), (1, 2, Q(2, 7))]
    half = [(3, 4, Q(1, 4)), (3, 0, Q(1, 5)), (3, 1, Q(2, 5)), (3, 2, Q(1, 2)), (4, 2, Q(1, 3))]
    reflect = lambda x: x + 2 if x in (3, 4) else x
    edges = inner + half + [(reflect(u), reflect(v), t) for u, v, t in half]
    g = correlation(n, edges)
    c = sum(w * v * g[x][y] for x, w in ((3, 2), (4, 1)) for y, v in ((5, 2), (6, 1)))
    f = [2 * g[3][i] + g[4][i] for i in range(3)]
    hard = dot(f, solve(sub(g, range(3)), f))
    assert c / 2 <= hard < c


if __name__ == "__main__":
    check_component_price()
    check_collision()
    check_deletion()
    check_inverse_derivative()
    check_reflection()
    print(
        "Exact checks passed for component feedback, projection bounds, Schur complements and reflection."
    )
