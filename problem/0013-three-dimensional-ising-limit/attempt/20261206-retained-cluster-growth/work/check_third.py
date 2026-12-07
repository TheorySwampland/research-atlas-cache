"""Small graph checks for face clearing, translations, propagation, and mass tails."""

from fractions import Fraction
from itertools import combinations
from collections import Counter

from check_layer import independent_subsets, partition
from check_heavy import transmission


def component(size, edges, root):
    labels = partition(size, edges)
    return {i for i, label in enumerate(labels) if label == labels[root]}


def check_clearance():
    face = {0, 1, 2, 3}
    # Both an attached outside site and a possible internal detour are available.
    edges = [(0, 1), (0, 2), (1, 3), (2, 3), (1, 4), (3, 4)]
    route_to_zero = {0: [], 1: [(1, 0)], 2: [(2, 0)], 3: [(3, 1), (1, 0)]}
    for mask in range(1 << len(edges)):
        opened = [e for i, e in enumerate(edges) if mask & (1 << i)]
        for root in range(5):
            before = component(5, opened, root)
            if not before & face:
                continue
            anchor = min(before & face)
            route = route_to_zero[anchor] + [(0, 1), (0, 2)]
            path_sites = {v for edge in route for v in edge}
            added = path_sites - before
            kept = [e for e in opened if not (set(e) & added)]
            assert component(5, kept + route, root) == before | path_sites

    points = [(x, y) for x in range(4) for y in range(2)]
    def shape(mask):
        return {p for i, p in enumerate(points) if mask & (1 << i)}
    shapes = [(s, {x // 2 for x, _ in s}) for s in map(shape, range(1, 256))]
    for s, tiles_s in shapes:
        for t, tiles_t in shapes:
            if tiles_s & tiles_t:
                assert any(max(abs(x-u), abs(y-v)) < 2 for x, y in s for u, v in t)


def best_paths(n, edges):
    p = [[Fraction(i == j) for j in range(n)] for i in range(n)]
    for i, j, probability in edges:
        p[i][j] = p[j][i] = probability
    for k in range(n):
        for i in range(n):
            for j in range(n):
                p[i][j] = max(p[i][j], p[i][k] * p[k][j])
    return p


def check_coarsening():
    for m in range(1, 8):
        for n in range(1, 8):
            assert transmission(m + n) >= 1 - (1 - transmission(m)) * (1 - transmission(n))
    masses = [3, 8, 4, 7, 1]
    octants = [0, 0, 1, 1, 2]
    possible = [(0, 2, 4), (0, 3, 3), (1, 2, 2), (1, 3, 5), (2, 4, 2), (0, 4, 2)]
    group = [0, 0, 1, 2, 3]

    def scores(weights, boxes, multibonds):
        graph = [(u, v, transmission(n)) for (u, v), n in multibonds.items()
                 if weights[u] > 2 and weights[v] > 2]
        paths = best_paths(len(weights), graph)
        half_cross = best_cross = Fraction(0)
        half_total = best_total = sum(w*w for w in weights)
        for u, v in combinations(range(len(weights)), 2):
            p = paths[u][v]
            h = weights[u] * weights[v] if p >= Fraction(1, 2) else 0
            j = 2 * weights[u] * weights[v] * p
            half_total += h
            best_total += j
            if boxes[u] != boxes[v]:
                half_cross += h
                best_cross += j
        return half_cross, best_cross, half_total, best_total

    for mask in range(1 << len(possible)):
        fine, coarse = {}, {}
        for k, (u, v, n) in enumerate(possible):
            if mask & (1 << k):
                fine[u, v] = n
                edge = tuple(sorted((group[u], group[v])))
                coarse[edge] = coarse.get(edge, 0) + n
        low = scores(masses, octants, fine)
        high = scores([11, 4, 7, 1], [0, 1, 1, 2], coarse)
        assert all(x <= y for x, y in zip(low, high))


def check_fractional_charge():
    a = [4, 8, 3, 7, 5]
    edges = [(0, 1, Fraction(4,5)), (0, 2, Fraction(2,3)), (1, 3, Fraction(3,4)),
             (2, 3, Fraction(3,4)), (3, 4, Fraction(4,5)), (1, 4, Fraction(1,2))]
    q, threshold = Fraction(1,2), 15
    p = best_paths(len(a), edges)
    quarter = tail = Fraction(0)
    for opened, chance in independent_subsets(edges):
        labels = partition(len(a), opened)
        for i, mass in enumerate(a):
            grown = sum(w for j, w in enumerate(a) if labels[j] == labels[i])
            quarter += float(chance) * mass * (grown**0.25 - mass**0.25)
            tail += chance * mass * (mass < threshold <= grown)
    fractional_floor = integral = 0.0
    first_cross = Fraction(0)
    for i, mass in enumerate(a):
        others = sorted((p[i][j], w) for j, w in enumerate(a) if i != j)
        reachable = sum(w for prob, w in others if prob >= q)
        fractional_floor += float(q) * mass * ((mass + reachable)**0.25 - mass**0.25)
        previous = mass
        for prob, w in reversed(others):
            integral += mass * float(prob) * ((previous+w)**0.25 - previous**0.25)
            previous += w
        deficit = threshold - mass
        chord = max(0, (q * reachable - deficit) / (reachable - deficit)) if reachable > deficit else 0
        partner = max((prob for prob, w in others if w >= deficit), default=0)
        first_cross += mass * max(chord, partner)
    assert 0 < first_cross <= tail
    assert 0 < fractional_floor <= integral + 1e-10 <= quarter + 1e-9


def fk_graphs(size, edges):
    states = []
    for mask in range(1 << len(edges)):
        opened = [edge for i, edge in enumerate(edges) if mask & (1 << i)]
        labels = partition(size, opened)
        weight = Fraction(2**len(set(labels)), 2**len(opened))
        states.append((opened, labels, weight))
    total = sum(w for _, _, w in states)
    return [(opened, labels, w / total) for opened, labels, w in states]


def check_free_cube_increment():
    interior = [(0, 1), (1, 2), (3, 4), (4, 5)]
    seams = [(0, 3), (1, 4), (2, 5)]
    thresholds = (2, 4, 6)
    base = native = credit = 0.
    t_base, t_native, t_credit = (dict.fromkeys(thresholds, Fraction(0)) for _ in range(3))
    for _, labels, chance in fk_graphs(6, interior):
        mass = Counter(labels)
        neighbors = {u: Counter() for u in mass}
        for x, y in seams:
            neighbors[labels[x]][labels[y]] += 1
            neighbors[labels[y]][labels[x]] += 1
        for u, a in mass.items():
            base += float(chance) * a**1.25
            total = a
            missed = dict.fromkeys(thresholds, Fraction(1))
            for v, n in sorted(neighbors[u].items(), key=lambda pair: -pair[1]):
                p = Fraction(3**n - 2**n, 3**n + 2**n)
                b = mass[v]
                credit += float(chance * a * p) * ((total + b)**.25 - total**.25)
                total += b
                for m in thresholds:
                    if a < m <= a + b:
                        missed[m] *= 1 - p
            for m in thresholds:
                t_base[m] += chance * a * (a >= m)
                t_credit[m] += chance * a * (1 - missed[m])
    lifted = 0.
    for opened, labels, chance in fk_graphs(6, interior + seams):
        mass = Counter(labels)
        native += float(chance) * sum(a**1.25 for a in mass.values())
        for m in thresholds:
            t_native[m] += chance * sum(a for a in mass.values() if a >= m)
        internal = [e for e in opened if e in interior]
        raw = partition(6, internal)
        retained = partition(6, [e for e in internal if e != (0, 1)])
        raw_mass, pruned_mass = Counter(raw), Counter(retained)
        for x in range(6):
            partners = set()
            for i, j in seams:
                if retained[x] == retained[i]:
                    partners.add(retained[j])
                if retained[x] == retained[j]:
                    partners.add(retained[i])
            a_star = raw_mass[raw[x]]
            w = sum(pruned_mass[u] for u in partners)
            lifted += float(chance) * .2 * ((a_star + w)**.25 - a_star**.25)
    assert 0 < credit <= native - base + 1e-12
    assert 0 < lifted <= native - base + 1e-12
    assert all(0 < t_credit[m] <= t_native[m] - t_base[m] for m in thresholds)


if __name__ == "__main__":
    check_clearance()
    check_coarsening()
    check_fractional_charge()
    check_free_cube_increment()
    print("Checked local surgeries, shifts, coarsening, 64 opening states and 128 coupled-box FK states.")
