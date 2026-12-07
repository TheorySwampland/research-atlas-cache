"""Exact checks of bridge counts, short-route pricing and marked magnetization moments."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod

from check_protected_face import fk_table
from check_seam_price import ising, partition


def parallel(tangents):
    combined = Q(0)
    for t in tangents:
        combined = (combined + t) / (1 + combined * t)
    return combined


def check_count():
    # Three potential relays, two passive edges, and two parallel arms to site 2.
    passive = [(2, 3, Q(1, 4)), (3, 4, Q(2, 5))]
    arms = [
        (0, 2, Q(1, 3)),
        (0, 2, Q(1, 5)),
        (1, 2, Q(1, 4)),
        (0, 3, Q(1, 2)),
        (1, 3, Q(1, 3)),
        (0, 4, Q(1, 4)),
        (1, 4, Q(2, 5)),
    ]
    for direct in ([], [(0, 1, Q(2, 7))]):
        edges = passive + arms + direct
        pinned = fk_table(5, edges, [(0, 1)])
        native = fk_table(5, edges)
        f = sum(weight for _, labels, weight in native if labels[0] == labels[1])
        counts = []
        tail_prediction = defaultdict(Q)
        mean_prediction = Q(0)
        for (mask, _, weight), (other, labels, p) in zip(pinned, native, strict=True):
            assert mask == other and weight == p * (1 + int(labels[0] == labels[1])) / (1 + f)
            clusters = partition(5, passive, mask)
            touched = defaultdict(set)
            shut = defaultdict(lambda: [Q(1), Q(1)])
            for bit, (terminal, z, t) in enumerate(arms, len(passive)):
                shut[clusters[z]][terminal] *= (1 - t) / (1 + t)
                if mask >> bit & 1:
                    touched[clusters[z]].add(terminal)
            count = sum(len(roots) == 2 for roots in touched.values())
            counts.append((count, weight, p))
            w = [(1 - j) * (1 - k) / (1 + j * k) for j, k in shut.values()]
            mean_prediction += weight * sum(w)
            for flags in product((False, True), repeat=len(w)):
                prob = prod(v if flag else 1 - v for v, flag in zip(w, flags, strict=True))
                tail_prediction[sum(flags)] += weight * prob
            has_direct = bool(direct and mask >> (len(edges) - 1) & 1)
            assert (labels[0] == labels[1]) == (has_direct or count > 0)
        q = sum(weight for n, weight, _ in counts if n)
        d = sum(n * weight for n, weight, _ in counts)
        assert d == mean_prediction == 2 * sum(n * p for n, _, p in counts) / (1 + f)
        assert d / (1 + d) <= q <= d
        assert f == parallel([q / (2 - q)] + [t for _, _, t in direct])
        for n in range(4):
            assert sum(w for m, w, _ in counts if m == n) == tail_prediction[n]
            assert sum(w for m, w, _ in counts if m >= n) <= q**n


def check_three():
    direct = (0, 1, Q(1, 3))
    left = [(0, 2, Q(1, 4)), (0, 3, Q(2, 5))]
    middle = [(2, 4, Q(1, 3)), (2, 5, Q(2, 7)), (3, 4, Q(1, 2))]
    right = [(4, 1, Q(1, 3)), (5, 1, Q(1, 5))]
    exterior = [(2, 6, Q(1, 2)), (3, 6, Q(2, 5))]
    edges = [direct] + left + middle + right + exterior
    e3 = without_direct = Q(0)
    lookup = {(a, b): i for i, (a, b, _) in enumerate(edges)}
    paths = [[lookup[0, u], lookup[u, v], lookup[v, 1]] for u, v, _ in middle]
    for mask, labels, weight in fk_table(7, edges):
        if any(all(mask >> i & 1 for i in path) for path in paths):
            assert labels[0] == labels[1]
            e3 += weight
            if not mask & 1:
                without_direct += weight
    t = direct[2]
    assert without_direct == (1 - t) * e3 / (1 + t)
    for factor in (Q(1), Q(4, 5)):
        lower = [(a, b, factor * z) for a, b, z in edges[: -len(exterior)]]
        f = sum(w for _, labels, w in fk_table(6, lower) if labels[0] == labels[1])
        floor = solo = Q(0)
        for flags in product((False, True), repeat=len(left)):
            kept = {u for flag, (_, u, _) in zip(flags, left, strict=True) if flag}
            probability = prod(
                factor * z if flag else 1 - factor * z
                for flag, (_, _, z) in zip(flags, left, strict=True)
            )
            series = [
                factor * z * parallel(factor * k for u, v, k in middle if u in kept and v == tip)
                for tip, _, z in right
            ]
            floor += probability * parallel([factor * t, *series])
            solo += probability * parallel(series)
        retention = min(factor * (1 + z) / 2 for _, _, z in left + middle + right)
        assert f >= floor >= factor * t + (1 - factor * t) * solo
        assert solo >= retention**3 * e3
        assert floor - factor * t >= retention**3 * without_direct > 0


def check_geometry_floor():
    # Both left tips reach the first right tip. exp(-2*g(2J)) = 9/16 there,
    # so the half-chord and its Laplace transform are exactly rational.
    direct = Q(1, 3)
    t1, t2 = Q(1, 4), Q(2, 5)
    middle = Q(1, 3)
    right = Q(7, 15)
    other_series = Q(2, 7) * Q(1, 5)
    shared_series = parallel((middle, middle)) * right
    assert (1 - shared_series) / (1 + shared_series) == Q(9, 16)
    color_one = Q(3, 4) * (1 - other_series) / (1 + other_series)
    color_two = Q(3, 4)
    laplace = (1 - t1 + t1 * color_one) * (1 - t2 + t2 * color_two)
    direct_shut = (1 - direct) / (1 + direct)
    bound = (1 - direct_shut * laplace) / (1 + direct_shut * laplace)
    exact_star = Q(0)
    for first, second in product((False, True), repeat=2):
        probability = (t1 if first else 1 - t1) * (t2 if second else 1 - t2)
        shared = parallel([middle] * sum((first, second))) * right
        exact_star += probability * parallel((direct, shared, other_series if first else Q(0)))
    assert direct < bound < exact_star


def check_rank():
    # Roots 0 and 3 are fixed singletons in their leaves. Joining either competing
    # pair (1,2) or (4,5) makes the corresponding root lose its deterministic tie.
    inside = [(1, 2, Q(1, 3)), (4, 5, Q(2, 5))]
    route = [(0, 4, Q(1, 4)), (5, 1, Q(1, 3)), (2, 3, Q(1, 5))]
    outside = [(0, 6, Q(1, 2)), (6, 3, Q(1, 3))]
    rows = fk_table(7, inside + route + outside)
    f = sum(p for _, labels, p in rows if labels[0] == labels[3])
    ranks = [(labels, p) for mask, labels, p in rows if mask & 3 == 0]
    f_rank = sum(p for labels, p in ranks if labels[0] == labels[3]) / sum(p for _, p in ranks)
    assert outside[0][2] * outside[1][2] == f_rank < f


def check_frontier():
    n = 9
    masses = (9, 2, 7, 4, 3, 8, 1, 6, 5)
    edges = [(i, i + 1, Q(1 + i % 2, 4)) for i in range(n - 1)] + [(4, 7, Q(1, 3))]
    gamma = Q(4, 5)
    short = rank_bound = host = original_star = cooler_star = Q(0)
    for mask, labels, weight in fk_table(n, edges):
        known = 0
        balls = {}
        for seed in (0, 2):
            reached, layer = {seed}, {seed}
            for _ in range(3):
                following = set()
                for e, (u, v, _) in enumerate(edges):
                    if u in layer or v in layer:
                        known |= 1 << e
                        if mask >> e & 1:
                            following.update((u, v))
                layer = following - reached
                reached.update(layer)
            balls[seed] = sum(masses[z] for z in reached)
        anchor = max(balls, key=balls.get)
        b = balls[anchor]
        partial = partition(n, edges, mask & known)
        cluster = {z for z in range(n) if partial[z] == partial[anchor]}
        base = sum(masses[z] for z in cluster)
        outside_mask = sum(
            1 << i for i, (u, v, _) in enumerate(edges) if u not in cluster and v not in cluster
        )
        passive = partition(n, edges, mask & outside_mask)
        sizes = defaultdict(int)
        arms = defaultdict(list)
        for z in range(n):
            if z not in cluster:
                sizes[passive[z]] += masses[z]
        for e, (u, v, t) in enumerate(edges):
            if not known >> e & 1 and ((u in cluster) != (v in cluster)):
                tip = v if u in cluster else u
                arms[passive[tip]].append(t)
        native = base + sum(sizes[c] * parallel(ts) for c, ts in arms.items())
        cooler = base + sum(sizes[c] * parallel(gamma * t for t in ts) for c, ts in arms.items())
        ranked = sorted(
            (sum(masses[z] for z in range(n) if labels[z] == c) for c in set(labels)), reverse=True
        )
        top = ranked[:3]
        rounded = min(m for m in top if m >= b) if b >= top[-1] else b
        host_mass = sum(masses[z] for z in range(n) if labels[z] == labels[anchor])
        assert b <= rounded <= host_mass and b <= base <= host_mass
        short += weight * b
        rank_bound += weight * rounded
        host += weight * host_mass
        original_star += weight * native
        cooler_star += weight * cooler
    assert original_star == host > cooler_star
    assert (
        cooler_star
        >= (1 - gamma) * short + gamma * host
        >= (1 - gamma) * short + gamma * rank_bound
        > short
    )


def check_finite_arms():
    core = [(0, 1, Q(1, 3)), (1, 2, Q(2, 5))]
    left = [(3, 0, Q(1, 4)), (3, 1, Q(1, 2))]
    right = [(4, 1, Q(2, 7)), (4, 2, Q(3, 5))]
    masses = (3, 2, 7)

    def two_point(size, bonds):
        states = ising(size, bonds)
        z = sum(p for _, p in states)
        return [
            [sum(p * s[a] * s[b] for s, p in states) / z for b in range(size)] for a in range(size)
        ]

    g = two_point(3, core)
    a = [[g[x][y] + (1 - t * t) / (t * t) * (x == y) for _, y, _ in left] for _, x, t in left]
    b = [[g[x][y] + (1 - t * t) / (t * t) * (x == y) for _, y, _ in right] for _, x, t in right]
    det = a[0][0] * a[1][1] - a[1][0] * a[0][1]
    inverse = [[a[1][1] / det, -a[0][1] / det], [-a[1][0] / det, a[0][0] / det]]

    def form(x, y):
        return sum(x[i] * inverse[i][j] * y[j] for i in range(2) for j in range(2))

    f = [sum(masses[z] * g[x][z] for z in range(3)) for _, x, _ in left]
    root = two_point(4, core + left)[3]
    assert sum(masses[z] * root[z] for z in range(3)) ** 2 >= form(f, f) > 0
    probability = two_point(5, core + left + right)[3][4]
    cross = [[g[x][y] for _, x, _ in left] for _, y, _ in right]
    excess = [
        [probability**2 * b[i][j] - form(cross[i], cross[j]) for j in range(2)] for i in range(2)
    ]
    assert min(excess[0][0], excess[1][1]) >= 0
    assert excess[0][0] * excess[1][1] >= excess[1][0] * excess[0][1]


def check_field():
    weights = (1, 2, 3, 1)
    arms = [(0, 4, Q(1, 3)), (1, 4, Q(2, 7)), (2, 4, Q(1, 4)), (3, 4, Q(2, 5))]
    internal = [(0, 2, Q(1, 5)), (1, 3, Q(1, 3))]
    second = fourth = positive = squared_variance = Q(0)
    for mixing, sealed, edges in [(Q(1, 3), (1, 2), internal), (Q(2, 3), (3,), internal[:1])]:
        full = ising(5 + len(sealed), edges + arms)
        z = sum(p for _, p in full)
        total = [
            (
                sum(w * s[i] for i, w in enumerate(weights))
                + sum(w * s[5 + i] for i, w in enumerate(sealed)),
                p / z,
            )
            for s, p in full
        ]
        v = sum(x * x * p for x, p in total)
        m4 = sum(x**4 * p for x, p in total)
        h = sum(w * w for w in sealed)
        k = sum(w**4 for w in sealed)
        sector = {}
        for tail in product((-1, 1), repeat=3):
            signs = (1, *tail)
            base = prod(1 + t * signs[a] * signs[b] for a, b, t in edges)
            sector[signs] = base * sum(
                prod(1 + signs[a] * spin * t for a, _, t in arms) for spin in (-1, 1)
            )
        zs = sum(sector.values())
        fk = fk_table(5, edges + arms)
        moments = {}
        for order in (2, 4):
            value = Q(0)
            for sites in product(range(4), repeat=order):
                via_spins = sum(p * prod(s[i] for i in sites) for s, p in sector.items()) / zs
                via_fk = sum(
                    p
                    for _, labels, p in fk
                    if all(sum(labels[i] == g for i in sites) % 2 == 0 for g in set(labels))
                )
                assert via_spins == via_fk
                value += prod(weights[i] for i in sites) * via_spins
            moments[order] = value
        m2, m4_boundary = moments[2], moments[4]
        assert v == h + m2
        assert m4 == 3 * h * h - 2 * k + 6 * h * m2 + m4_boundary
        second += mixing * v
        fourth += mixing * m4
        squared_variance += mixing * v * v
        positive += mixing * (2 * k + 3 * m2 * m2 - m4_boundary)
    assert squared_variance > second**2
    assert 3 * second**2 - fourth == positive - 3 * (squared_variance - second**2)


if __name__ == "__main__":
    check_count()
    check_three()
    check_geometry_floor()
    check_rank()
    check_frontier()
    check_finite_arms()
    check_field()
    print(
        "Exact checks passed for bridge counts, short routes, rank selection, frontier return and four marks."
    )
