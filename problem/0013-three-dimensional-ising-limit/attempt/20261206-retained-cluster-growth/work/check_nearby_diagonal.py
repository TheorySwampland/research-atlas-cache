"""Exact FK checks for capturing a connected pair and pricing a missed shell."""

from collections import defaultdict
from fractions import Fraction as Q
from math import prod

from check_protected_face import fk_table
from check_seam_price import partition


def clusters(labels):
    parts = defaultdict(set)
    for x, label in enumerate(labels):
        parts[label].add(x)
    return parts.values()


def test_graph():
    # Two possible entrances from the same exterior component, including parallel bonds.
    n = 6
    edges = [(0, 1, Q(1, 3)), (0, 2, Q(1, 5)), (1, 2, Q(2, 5)),
             (1, 3, Q(1, 4)), (1, 3, Q(2, 7)), (2, 4, Q(1, 2)),
             (3, 4, Q(2, 5)), (4, 5, Q(1, 3))]
    u, v = (3, 1, 0, 5, 2, 4), (0, 4, 1, 2, 0, 3)
    root = 0
    rows = fk_table(n, edges)
    for B in ({0}, {0, 1}, {0, 1, 2}, {0, 1, 2, 3, 4}):
        interior = [e for e in edges if e[0] in B and e[1] in B]
        outer_edges = [e for e in edges if e[0] not in B and e[1] not in B]
        inside, removed = fk_table(n, interior), fk_table(n, outer_edges)
        h = min(sum(p for _, g, p in inside if g[w] == g[root]) for w in B)
        outside_bits = sum(1 << i for i, e in enumerate(edges) if e not in interior)
        reports = defaultdict(list)
        for mask, labels, prob in rows:
            reports[mask & outside_bits].append((labels, prob))

        # This includes exterior reports which identify several vertices of B.
        for seen, completions in reports.items():
            visible = partition(n, edges, seen)
            touches = {visible[w] for w in B}
            for x in range(n):
                if visible[x] not in touches:
                    continue
                contacts = {w for w in B if visible[w] == visible[x]}
                hit = sum(p for _, g, p in inside if any(g[w] == g[root] for w in contacts))
                for y in range(n):
                    both = sum(p for g, p in completions if g[x] == g[y] == g[root])
                    joined = sum(p for g, p in completions if g[x] == g[y])
                    assert both >= hit * joined

        def score(c, capped):
            far = sum(v[x] for x in c)
            return sum(u[x] for x in c) * (int(far >= 3) if capped else far)

        for capped in (False, True):
            total = rooted = touched = priced = Q(0)
            for _, labels, p in rows:
                for c in clusters(labels):
                    weight = p * score(c, capped)
                    total += weight
                    if root in c:
                        rooted += weight
                    if c & B:
                        touched += weight
                        continue
                    # exp(2J) multiplies under addition of parallel couplings.
                    exp_2j = defaultdict(lambda: Q(1))
                    for z, w, t in edges:
                        if z in B and w in c:
                            exp_2j[z] *= (1 + t) / (1 - t)
                        if w in B and z in c:
                            exp_2j[w] *= (1 + t) / (1 - t)
                    inverse_miss = prod((1 + q) / 2 for q in exp_2j.values())
                    priced += weight * (inverse_miss - 1)
            cut = sum(p * sum(score(c - B, capped) for c in clusters(g)) for _, g, p in removed)
            assert total >= cut >= total - touched
            assert rooted >= h * touched
            assert touched >= priced


def test_sharp_path():
    t = Q(1, 5)
    for r in range(1, 6):
        edges = [(i, i + 1, t) for i in range(r + 1)]
        rows = fk_table(r + 2, edges)
        pair_mass = sum(p for _, g, p in rows if g[r] == g[r + 1])
        assert pair_mass == t
        distance_law = defaultdict(Q)
        for _, labels, p in rows:
            if labels[r] == labels[r + 1]:
                nearest = next(i for i, v in enumerate(labels) if v == labels[r])
                distance_law[nearest] += p / pair_mass
        for k in range(r + 1):
            assert sum(p for d, p in distance_law.items() if d <= k) == t ** (r - k)
        assert sum(p * t**d for d, p in distance_law.items()) == t**r * (1 + r * (1 - t))


def test_several_missed_arms():
    # Two unlinked target vertices force the product miss price to be exact for this source.
    t, t2 = Q(1, 5), Q(2, 5)
    edges = [(2, 0, t), (2, 1, t2)]
    hit = sum(p for _, g, p in fk_table(3, edges) if g[2] in (g[0], g[1]))
    assert hit / (1 - hit) == 1 / ((1 - t) * (1 - t2)) - 1


def test_independent_plane():
    # Distances 1, 2 and 3 share edges and a cycle. Several weak outlets may all be reached.
    n = 5
    edges = [(0, 1, Q(1, 5)), (1, 2, Q(1, 3)), (0, 3, Q(3, 7)),
             (2, 3, Q(2, 5)), (2, 4, Q(1, 2)), (3, 4, Q(1, 4))]
    field = (Q(1, 6), Q(0), Q(1, 4), Q(2, 5), Q(1, 3))
    rows = fk_table(n, edges)
    keep = [(1 + t) / 2 for _, _, t in edges]
    lam = min(keep)

    def response(vertices):
        odds = prod((1 + field[z]) / (1 - field[z]) for z in vertices)
        return Q(odds - 1) / (odds + 1)

    def multiplier(c):
        return (prod(1 + field[z] for z in c) + prod(1 - field[z] for z in c)) / 2

    passive = [Q(0)] * n
    independent = [Q(0)] * n
    profile = Q(0)
    free_near = priced_all = native_far = normalizer = Q(0)
    near, far = (2, 0, 4, 1, 0), (0, 3, 2, 2, 5)
    for mask, labels, fk_prob in rows:
        distance = [n] * n
        distance[0] = 0
        fidelity = [Q(0)] * n
        fidelity[0] = Q(1)
        for _ in range(n - 1):
            for i, (v, w, _) in enumerate(edges):
                if mask >> i & 1:
                    distance[v] = min(distance[v], distance[w] + 1)
                    distance[w] = min(distance[w], distance[v] + 1)
                    fidelity[v] = max(fidelity[v], keep[i] * fidelity[w])
                    fidelity[w] = max(fidelity[w], keep[i] * fidelity[v])
        product_prob = prod(t if mask >> i & 1 else 1 - t for i, (_, _, t) in enumerate(edges))
        for k in range(n):
            hit = response(i for i in range(n) if distance[i] <= k)
            passive[k] += fk_prob * hit
            independent[k] += product_prob * hit

        cutoffs = sorted({Q(0), *fidelity})
        profile += fk_prob * sum(
            (right - left) * response(i for i in range(n) if fidelity[i] >= right)
            for left, right in zip(cutoffs, cutoffs[1:])
        )

        parts = list(clusters(labels))
        tilted = fk_prob * prod(multiplier(c) for c in parts)
        normalizer += tilted
        for c in parts:
            near_mass = sum(near[i] for i in c)
            far_mass = sum(far[i] for i in c)
            total_mass = near_mass + far_mass
            direct = sum((near[i] + far[i]) * field[i] for i in c)
            hit = response(c)
            free_near += fk_prob * near_mass * hit
            priced_all += tilted * (direct + (total_mass * hit - direct) / multiplier(c))
            native_far += tilted * far_mass * hit

    for r in range(n):
        lower = passive[0] + sum(lam**k * (passive[k] - passive[k - 1]) for k in range(1, r + 1))
        assert passive[r] >= independent[r] >= lower
    assert independent[-1] >= profile
    assert free_near >= (priced_all - native_far) / normalizer


def test_second_ring():
    # Enumerate an independent product graph conditioned on the first ring at site zero.
    from math import comb

    n = 5
    edges = [(0, 1, Q(1, 3)), (0, 2, Q(1, 5)), (1, 2, Q(2, 5)),
             (1, 3, Q(1, 2)), (2, 3, Q(1, 4)), (1, 4, Q(2, 7)), (3, 4, Q(1, 3))]
    field = (Q(1, 5), Q(0), Q(1, 4), Q(2, 5), Q(1, 2))
    decay = [(1 - t) / (1 + t) for t in field]
    t_edge = defaultdict(Q, {(a, b): t for a, b, t in edges} | {(b, a): t for a, b, t in edges})
    reports = defaultdict(list)
    marginals = [Q(0)] * n
    for mask in range(1 << len(edges)):
        graph = [set() for _ in range(n)]
        prob = Q(1)
        for i, (a, b, t) in enumerate(edges):
            if mask >> i & 1:
                graph[a].add(b)
                graph[b].add(a)
                prob *= t
            else:
                prob *= 1 - t
        first = frozenset({0} | graph[0])
        reached = set(first).union(*(graph[i] for i in first))
        y = prod(decay[i] for i in reached)
        reports[first].append((prob, y))
        for i in reached:
            marginals[i] += prob

    for a in range(1, n):
        assert marginals[a] == 1 - (1 - t_edge[0, a]) * prod(
            1 - t_edge[0, d] * t_edge[d, a] for d in range(n) if d not in (0, a)
        )

    for first, rows in reports.items():
        total = sum(p for p, _ in rows)
        exact = sum(p * (1 - y) / (1 + y) for p, y in rows) / total
        outside = set(range(n)) - first
        q = {a: 1 - prod(1 - t_edge[d, a] for d in first - {0}) for a in outside}
        moments = []
        lower = Q(0)
        for k in range(9):
            moment = (prod(decay[d] for d in first) ** k
                      * prod(1 - q[a] * (1 - decay[a] ** k) for a in outside))
            assert moment == sum(p * y**k for p, y in rows) / total
            moments.append(moment)
            if k:
                lower += sum((-1)**i * comb(k, i) * moments[i] for i in range(k + 1)) / 2**k
                assert (1 - Q(1, 2**k)) * exact <= lower <= exact

    for ell in range(1, 5):
        no_mark = Q(0)
        for mask in range(0, 1 << n, 2):  # site zero must be unmarked
            marked = {a for a in range(n) if mask >> a & 1}
            prob = prod(1 - decay[a]**ell if a in marked else decay[a]**ell for a in range(n))
            direct = prod(1 - t_edge[0, a] for a in marked)
            via = prod(1 - t_edge[0, d] * (1 - prod(1 - t_edge[d, a] for a in marked))
                       for d in set(range(1, n)) - marked)
            no_mark += prob * direct * via
        assert no_mark == sum(p * y**ell for rows in reports.values() for p, y in rows)


if __name__ == "__main__":
    test_graph()
    test_sharp_path()
    test_several_missed_arms()
    test_independent_plane()
    test_second_ring()
    print("Verified exact capture, shell odds, localized price, plane thinning, and second-ring moments.")
