"""Regression tests for finite identities. Run with uv run script/check.py."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
import json

from oracle import Graph, bits, check_psd, components, inverse, subsets, union_of


def ladder(depth, gap=False):
    # Positive sites 0,...,p-1. Mirror sites p,...,2p-1. Plane sites last.
    p = 2*depth
    edges = [(2*p, 2*p+1, 3, 2)]
    for side in (0, p):
        for k in range(depth):
            i = side + 2*k
            if not gap:
                edges.append((i, i+1, 3+k, 2))
            for j in range(2):
                prev = i-2+j if k else 2*p+j
                edges.append((i+j, prev, 2+j+k, 1+j))
    return Graph(2*p+2, edges), p


def test_fold(graph, p, checks):
    """Test Section 3 by comparing three different current distributions."""
    sites = range(p)
    half = (1 << p) - 1
    plane = graph.full ^ ((1 << (2*p)) - 1)
    image = [i-p if p <= i < 2*p else i for i in range(graph.n)]
    folded_edges = [(image[i], image[j]) for i, j, *_ in graph.edges]
    folded = Counter()
    n0 = graph.current(0)
    for mask, mass in enumerate(n0):
        if mass:
            table = components(graph.n, folded_edges, mask)
            folded[table] += mass
    z, g = graph.spin(graph.full)
    zh = graph.spin(half)[0]
    attachment = Counter()
    for table, mass in folded.items():
        attachment[union_of(table, plane) & half] += mass
    for x, y in product(sites, repeat=2):
        avg = sum(mass*graph.spin(half ^ attached)[1][x][y]
                  for attached, mass in attachment.items())
        assert avg == sum(n0)*(g[x][y] - g[x][y+p])
        checks["folded_covariance"] += 1
    vacuum = graph.pair_law(0)
    denom = sum(n0)**2
    assert sum(vacuum.values()) == denom
    for marks in subsets(half):
        # Two full currents, revealed from W, and the folded single current.
        full_law, folded_law = Counter(), Counter()
        for table, mass in vacuum.items():
            full_law[union_of(table, marks)] += mass
        for table, mass in folded.items():
            u = union_of(table, marks)
            if not u & plane:
                folded_law[u] += mass
        reach = F(sum(m for u, m in full_law.items() if u & plane), denom)
        pin_sum = sum(g[w][w+p] for w in bits(marks))
        assert reach <= 2*pin_sum
        checks["plane_reach"] += 1
        assert set(folded_law) == {u for u in full_law if not u & plane}
        total_half = F(0)
        for u in folded_law:
            h = graph.spin(graph.full ^ u ^ (u << p))[0] / z
            v = (graph.spin(graph.full ^ u)[0] / z)**2
            w = (graph.spin(half ^ u)[0] / zh)**2
            assert v <= h and h*h <= v*w
            assert F(folded_law[u], sum(n0))*v == F(full_law[u], denom)*h
            total_half += F(folded_law[u], sum(n0))*w/h
            checks["exterior_ratio"] += 1
        assert total_half == 1
        for x in sites:
            b = x + p
            actual_pin = F(sum(mass for a, mass in attachment.items()
                               if a >> x & 1 and not a & marks), sum(n0))
            predicted_pin = sum(F(mass, sum(n0)) *
                                graph.spin(graph.full ^ u ^ (u << p))[1][x][b]
                                for u, mass in folded_law.items())
            assert actual_pin == predicted_pin
            restricted = {}
            for y in sites:
                restricted[y] = sum(F(mass, denom)*graph.spin(graph.full ^ u)[1][x][y+p]
                                    for u, mass in full_law.items() if not u & plane)
            assert actual_pin <= restricted[x] + g[x][b]*reach
            checks["avoidance_comparison"] += 1
            for y, v in product(sites, repeat=2):
                norm = g[y][p+y] + g[v][p+v] - 2*g[y][p+v]
                assert (restricted[y]-restricted[v])**2 <= g[x][b]*norm
                checks["endpoint_gram"] += 1
    # Compare the removal identity to an independent ordinary sourced-pair sum.
    for x in sites:
        b = p+x
        source = graph.pair_law((1 << x) ^ (1 << b))
        counts = Counter()
        for table, mass in source.items():
            counts[table[x]] += mass
        for marks in subsets(half):
            pred = sum(F(mass, denom)*graph.spin(graph.full ^ union_of(table, marks))[1][x][b]
                       for table, mass in vacuum.items())
            actual = F(sum(mass for k, mass in counts.items() if not k & marks), denom)
            assert pred == actual
            checks["removal"] += 1
            # Directly enumerate the restricted source law, then reconstruct
            # the same restricted weight from the two-vacuum remainder.
            restricted = sum(F(mass, denom) for table, mass in source.items()
                             if not union_of(table, marks) & plane)
            restored = F(0)
            for table, mass in vacuum.items():
                u = union_of(table, marks)
                if not u & plane:
                    restored += F(mass, denom)*graph.spin(graph.full ^ u)[1][x][b]
            assert restored == restricted
            checks["restricted_source"] += 1
            if graph.n <= 6:
                test_visits(graph, x, b, marks, counts, vacuum, denom, checks)


def test_visits(graph, x, b, marks, counts, vacuum, denom, checks):
    # Holding the marks fixed checks every positive mixture of these records.
    residual = Counter()
    for table, mass in vacuum.items():
        residual[graph.full ^ union_of(table, marks)] += mass
    for y in range(graph.n):
        one = sum(mass for k, mass in counts.items() if not k & marks and k >> y & 1)
        via_deletion = F(0)
        bound = [F(0)] * graph.n
        for live, mass in residual.items():
            g = graph.spin(live)[1]
            via_deletion += mass*g[x][y]*g[y][b]
            for z in range(graph.n):
                bound[z] += mass*g[y][z]*(g[x][y]*g[z][b] + g[x][z]*g[y][b])
        assert one == via_deletion and one <= denom
        checks["weighted_single_visit"] += 1
        for z in range(graph.n):
            two = sum(mass for k, mass in counts.items()
                      if not k & marks and (k >> y) & (k >> z) & 1)
            assert two <= bound[z]
            checks["weighted_double_visit"] += 1


def test_deletion(graph, checks):
    """Verify the dual form of deletion for every source, using exact PSD."""
    prec = inverse(graph.spin(graph.full)[1])
    for mask in subsets(graph.full):
        live = list(bits(mask))
        g = graph.spin(mask)[1]
        after = inverse([[g[x][y] for y in live] for x in live])
        diff = [[prec[x][y] - after[i][j] for j, y in enumerate(live)]
                for i, x in enumerate(live)]
        check_psd(diff)
        checks["precision_comparison"] += 1


def test_encounter(graph, weights, checks):
    """All endpoint pairs including repetitions, grouped by the two root sets."""
    sites = range(graph.n)
    z, g = graph.spin(graph.full)
    potential = [sum(g[x][y]*weights[y] for y in sites) for x in sites]
    variance = sum(a*b for a, b in zip(weights, potential))
    moment4 = sum(mass*sum(a*b for a, b in zip(sig, weights))**4
                  for sig, mass in graph.spin_states(graph.full))/z
    deficit = 3*variance**2 - moment4
    trials = Counter()
    n0 = graph.current(0)
    for i, j in product(sites, repeat=2):
        f = weights[i]*weights[j]
        if not f:
            continue
        for mask, a in enumerate(graph.current((1 << i) ^ (1 << j))):
            if not a:
                continue
            red = graph.row(mask)[i]
            for other, b in enumerate(n0):
                if b:
                    trials[red, graph.row(mask | other)[i]] += f*a*b
    total = sum(trials.values())
    assert total == variance*sum(n0)**2
    whole, both = Counter(), Counter()
    for (red, root), mass in trials.items():
        whole[root] += mass
        for site in bits(root):
            both[site] += mass
    hit = 0
    good = Counter()
    for (red, root), a in trials.items():
        for other, b in whole.items():
            if red & other:
                hit += a*b
                for site in bits(root & other):
                    good[site] += a*b
    assert hit*variance**2 <= deficit*total**2
    for x in sites:
        assert both[x]*variance == potential[x]**2*total
        assert 3*good[x] >= 2*both[x]**2
        checks["conditional_encounter"] += 1
    for u in (list(weights), [1]*graph.n, list(range(graph.n))):
        cost = sum(u[x]*u[y]*g[x][y]**2 for x, y in product(sites, repeat=2))
        gain = sum(u[x]*potential[x]**2 for x in sites)
        assert 9*deficit*cost >= gain**2
        checks["cumulant_bound"] += 1


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    checks = Counter()
    for depth, gap in [(1, False), (2, False), (2, True)]:
        graph, p = ladder(depth, gap)
        test_fold(graph, p, checks)
        if depth == 1:
            test_deletion(graph, checks)
            for f in ([1]*6, [0, 1, 2, 3, 0, 5], [1, 0, 0, 0, 0, 0]):
                test_encounter(graph, f, checks)
    # A graph with a triangle, a bridge and a disconnected nontrivial component.
    graph = Graph(6, [(0, 1, 4, 3), (1, 2, 2, 1), (0, 2, 3, 2),
                      (2, 3, 5, 4), (4, 5, 7, 3)])
    test_deletion(graph, checks)
    test_encounter(graph, [1, 3, 2, 1, 3, 2], checks)
    test_encounter(graph, [1, 0, 2, 1, 0, 0], checks)
    print(json.dumps(dict(checks), sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
