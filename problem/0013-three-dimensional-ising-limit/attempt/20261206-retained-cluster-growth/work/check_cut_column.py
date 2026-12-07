"""Verify a local deletion price, the column trace, and the cubic tree bound."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import atanh, isclose, prod, sinh, sqrt, tanh

from check_protected_face import fk_table
from check_seam_price import ising, partition


def blocks(labels):
    return {frozenset(i for i, v in enumerate(labels) if v == k) for k in labels}


def cycle_count(labels, opened):
    n = len(labels)
    wires = [(min(c), i, 1) for c in blocks(labels) for i in c if i != min(c)]
    all_edges = wires + opened
    full = partition(n, all_edges, (1 << len(all_edges)) - 1)
    return len(opened) - len(set(labels)) + len(set(full)), full


def verify_local_deletion():
    n = 5
    base = [(0, 1, Q(1, 3)), (1, 2, Q(1, 4)), (0, 2, Q(2, 7)), (2, 3, Q(1, 5))]
    extra = [(0, 2, Q(2, 5)), (0, 3, Q(1, 2)), (1, 4, Q(1, 3)), (2, 4, Q(1, 5))]
    probability, priced, restored = defaultdict(Q), defaultdict(Q), defaultdict(Q)
    for _, g, p in fk_table(n, base):
        for c in blocks(g):
            probability[c] += p

    @lru_cache(None)
    def local_laws(c):
        inside = [e for e in base if e[0] in c and e[1] in c]
        return fk_table(n, inside), ising(n, inside)

    for mask, _, p in fk_table(n, base + extra):
        labels = partition(n, base, mask)
        opened = [e for i, e in enumerate(extra, len(base)) if mask >> i & 1]
        wired, _ = cycle_count(labels, opened)
        for c in blocks(labels):
            separated = [v if i not in c else i + n for i, v in enumerate(labels)]
            split, joined = cycle_count(separated, opened)
            rank = wired - split
            assert rank == len(c) - len({joined[i] for i in c})
            priced[c] += p / 2**rank
            fresh, spins = local_laws(c)
            local = Q(0)
            for _, g, w in fresh:
                reglued = [v if i not in c else g[i] + n for i, v in enumerate(labels)]
                b, _ = cycle_count(reglued, opened)
                local += w / 2**(wired - b)
            spin_price = sum(w for s, w in spins if all(
                s[i] == s[j] for i, j in combinations(c, 2) if joined[i] == joined[j]
            )) / sum(w for _, w in spins)
            assert spin_price == local
            restored[c] += local * p

    def spin_z(edges):
        return sum(w for _, w in ising(n, edges))

    full_ratio = spin_z(base + extra) / spin_z(base)
    for c, chance in probability.items():
        split_base = [e for e in base if (e[0] in c) == (e[1] in c)]
        split_ratio = spin_z(split_base + extra) / spin_z(split_base)
        assert restored[c] == chance * split_ratio / full_ratio
        assert priced[c] <= restored[c] <= chance
    assert any(priced[c] < restored[c] < probability[c] for c in probability)


def verify_column_trace():
    # Global labels 0..2 are shared spins, with 0 the selected root.
    sections = [
        ([0, 1, 2, 3], [(0, 3, Q(1, 4)), (1, 3, Q(2, 5)), (2, 3, Q(1, 3))], [0, 2, 0, 5]),
        ([0, 1, 2, 4], [(0, 3, Q(1, 2)), (1, 3, Q(1, 3)), (2, 3, Q(1, 6))], [0, 0, 1, 4]),
        ([0, 2, 5], [(0, 2, Q(1, 5)), (1, 2, Q(1, 4))], [0, 3, 6]),
    ]
    all_edges, all_mass, tables = [], defaultdict(int), []
    for ids, edges, mass in sections:
        all_edges.extend((ids[a], ids[b], t) for a, b, t in edges)
        for i, m in zip(ids, mass, strict=True):
            all_mass[i] += m
        states = ising(len(ids), edges)
        z = sum(w for _, w in states)
        weight, inserted = {}, {}
        for subset in range(8):
            if any(h not in ids for h in range(3) if subset >> h & 1):
                continue
            ids_to_read = [ids.index(h) for h in range(3) if subset >> h & 1]
            weight[subset] = sum(w * prod(s[i] for i in ids_to_read) for s, w in states) / z
            inserted[subset] = sum(w * prod(s[i] for i in ids_to_read) * sum(
                m * a for m, a in zip(mass, s, strict=True)
            ) for s, w in states) / z
        tables.append((weight, inserted))

    def coefficient(source, boundary):
        current = {0: Q(1)}
        for i, (weight, inserted) in enumerate(tables):
            updated = defaultdict(Q)
            for a, x in current.items():
                for b, y in (inserted if i == source else weight).items():
                    updated[a ^ b] += x*y
            current = updated
        return current[boundary]

    exact_states = ising(6, all_edges)
    exact = sum(w * s[0] * sum(m * s[i] for i, m in all_mass.items())
                for s, w in exact_states) / sum(w for _, w in exact_states)
    denominator = coefficient(None, 0)
    assert denominator > 1
    assert sum(coefficient(i, 1) for i in range(len(tables))) / denominator == exact
    assert sum(table[1][1] for table in tables) < exact


def tree_read(graph, field, root):
    # Return magnetization, capacity, and the minimizing outlet distribution.
    def visit(v, parent, w):
        h, c = field[v], sinh(field[v])
        branches = []
        if c > 0:
            branches.append((w*c, {v: 1.0}))
        for child, t in graph[v]:
            if child == parent:
                continue
            h_child, c_child, flow = visit(child, v, w*t)
            h += atanh(t*tanh(h_child))
            delivered = t*c_child / sqrt(1 + (1-t*t)*c_child*c_child)
            c += delivered
            if delivered:
                branches.append((w*delivered, flow))
        combined = {i: mass*b/(w*c) for b, law in branches for i, mass in law.items()}
        return h, c, combined

    h, c, flow = visit(root, -1, 1.0)
    lower = c/sqrt(1+c*c)
    if not flow:
        assert c == h == 0
        return 0.0, 0.0
    assert isclose(sum(flow.values()), 1.0)

    def energy(v, parent, w):
        own = flow.get(v, 0.0)
        mass = own
        cost = own**3 / (w*sinh(field[v]))**2 if own else 0
        for child, t in graph[v]:
            if child == parent:
                continue
            below, local = energy(child, v, w*t)
            mass += below
            cost += local + ((1-t*t)/(w*t)**2)*below**3
        return mass, cost

    _, e = energy(root, -1, 1.0)
    assert isclose(c**-2, e, rel_tol=2e-12)
    m = tanh(h)
    assert lower <= m + 1e-12 and m <= sqrt(1.5)*lower + 1e-12
    return m, lower


def verify_tree_capacity():
    edges = [(0, 1, Q(1, 5)), (1, 2, Q(4, 5)), (1, 3, Q(99, 100)),
             (2, 4, Q(1, 3)), (2, 5, Q(2, 5))]
    q = [Q(1, 4), Q(0), Q(1, 7), Q(2, 5), Q(0), Q(9, 10)]
    graph = defaultdict(list)
    for a, b, t in edges:
        graph[a].append((b, float(t)))
        graph[b].append((a, float(t)))
    field = [atanh(t) for t in q]
    states = [(s, w * prod(1 + t*v for t, v in zip(q, s, strict=True))) for s, w in ising(6, edges)]
    for y in range(6):
        m, _ = tree_read(graph, field, y)
        assert isclose(m, float(sum(s[y]*w for s, w in states)/sum(w for _, w in states)))
        other = field.copy()
        other[y] = 0.0
        _, response = tree_read(graph, other, y)
        direct = float(q[y])
        increment = (1-direct**2)*response/(1+direct*response)
        assert sqrt(2/3)*(m-direct)-1e-12 <= increment <= m-direct+1e-12

    single_field = [0.0]*6
    single_field[5] = 1.2
    m, lower = tree_read(graph, single_field, 0)
    assert isclose(m, lower) and isclose(m, tanh(1.2)*float(Q(1,5)*Q(4,5)*Q(2,5)))
    for t in (0.02, 0.2, 0.8, 0.999):
        for x in (0.001, 0.1, 1.0, 5.0, 100.0):
            assert atanh(t*tanh(x)) <= t*x/sqrt(1+(2/3)*(1-t*t)*x*x) + 1e-14


def verify_metric_and_pruning():
    edges = [(0, 1, Q(2, 3)), (1, 2, Q(2, 5)), (0, 3, Q(1, 3)),
             (3, 2, Q(3, 4)), (2, 4, Q(1, 2)), (3, 4, Q(3, 7))]
    n = 5
    q = [Q(0), Q(0), Q(1, 3), Q(1, 2), Q(1, 4)]
    p = [[Q(int(i == j)) for j in range(n)] for i in range(n)]
    for u, v, t in edges:
        p[u][v] = p[v][u] = t
    for w in range(n):
        for u in range(n):
            for v in range(n):
                p[u][v] = max(p[u][v], p[u][w]*p[w][v])
    law = {2: Q(1, 4), 3: Q(1, 4), 4: Q(1, 2)}
    energy_plus_one = Q(0)
    for i in law:
        for j in law:
            for k in law:
                overlap = min(p[u][v] / (p[0][u]*p[0][v])
                              for u, v in ((i, j), (i, k), (j, k)))
                energy_plus_one += law[i]*law[j]*law[k]*overlap
    energy_plus_one += sum(w**3*(1-q[z]**2)/(p[0][z]*q[z])**2 for z, w in law.items())

    def magnetization(graph, t_fields):
        rows = [(s, w * prod(1 + a*b for a, b in zip(s, t_fields, strict=True)))
                for s, w in ising(n, graph)]
        return sum(s[0]*w for s, w in rows) / sum(w for _, w in rows)

    assert magnetization(edges, q)**2 * energy_plus_one >= 1

    # On a tree, d(a,z) is the attenuation of its unique path.
    tree = [edges[i] for i in (0, 1, 2, 4)]
    q[0] = Q(1, 6)
    native = magnetization(tree, q)
    hard = list(tree)
    hard[0] = (*hard[0][:2], Q(1))
    hard[3] = (*hard[3][:2], Q(1))
    keep = tree[0][2] * tree[3][2]
    assert native - q[0] >= keep * (magnetization(hard, q) - q[0])
    dropped = list(q)
    dropped[2] = dropped[4] = Q(0)
    cost = tree[0][2] * tree[1][2] * (q[2] + tree[3][2] * q[4])
    assert 0 <= native - magnetization(tree, dropped) <= cost
    cap_fields = [min(Q(1, 5), v) for v in q]
    assert magnetization(tree, cap_fields) >= min(cap_fields[i]/q[i] for i in range(n) if q[i]) * native


def verify_separated_ports():
    n, t = 6, Q(1, 4)
    edges = [(u, v, t) for u, v in ((0, 1), (1, 2), (0, 3), (1, 4),
             (2, 4), (3, 5), (4, 5), (3, 4))]
    pair_in = pair_out = disjoint = Q(0)
    small = defaultdict(Q)
    for mask, complete, p in fk_table(n, edges):
        pair_in += p * (complete[0] == complete[1])
        pair_out += p * (complete[3] == complete[4])
        if not mask & 1:
            continue
        # Query the second edge only when the first edge reached vertex 1.
        root = {0, 1, 2} if mask & 2 else {0, 1}
        observed = {0, 1}
        arms = [(i, v if u in root else u) for i, (u, v, _) in enumerate(edges)
                if i not in observed and (u in root) != (v in root)]
        passive_mask = mask
        for i, _ in arms:
            passive_mask &= ~(1 << i)
        passive = partition(n, edges, passive_mask)
        if passive[3] != passive[4]:
            continue
        count = sum(passive[w] == passive[3] for _, w in arms)
        for k in (2, 3, 4):
            if count <= k:
                small[k] += p
        if complete[0] != complete[3]:
            disjoint += p
    assert disjoint <= pair_in * pair_out
    for k in (2, 3, 4):
        miss = 2 / (1 + ((1+t)/(1-t))**k)
        assert 0 < miss * small[k] <= disjoint


if __name__ == "__main__":
    verify_local_deletion()
    verify_column_trace()
    verify_tree_capacity()
    verify_metric_and_pruning()
    verify_separated_ports()
    print("Verified local cut prices, column trace, tree capacity, pruning and separated ports.")
