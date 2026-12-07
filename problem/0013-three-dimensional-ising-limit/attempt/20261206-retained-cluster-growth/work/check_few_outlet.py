"""Exact checks for finite outlet witnesses, selected loop parities, and stopped energy."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import atanh, comb, isclose, prod, tanh

from check_protected_face import fk_table
from check_seam_price import ising, partition


def parity_product(mask, factors):
    return prod(x for i, x in enumerate(factors) if mask >> i & 1)


def path_rows(n, edges, start, end):
    adjacent = [[] for _ in range(n)]
    for i, (u, v, _) in enumerate(edges):
        adjacent[u].append((v, i))
        adjacent[v].append((u, i))

    def walk(u, visited, bits):
        if u == end:
            yield bits
            return
        for v, i in adjacent[u]:
            if not visited >> v & 1:
                yield from walk(v, visited | (1 << v), bits | (1 << i))

    return list(walk(start, 1 << start, 0))


def verify_cycle_constraints():
    edges = [(0, 1, Q(1, 3)), (1, 2, Q(2, 5)), (2, 3, Q(1, 4)),
             (0, 3, Q(1, 2)), (1, 3, Q(3, 7)), (0, 2, Q(1, 5))]
    n = 4
    t = [r for _, _, r in edges]
    all_weights = [parity_product(mask, t) for mask in range(1 << len(edges))]
    states = ising(n, edges)
    z = sum(w for _, w in states)
    exact = sum(w*s[0]*s[3] for s, w in states)/z
    paths = path_rows(n, edges, 0, 3)
    base = max(paths, key=all_weights.__getitem__)
    zeros = set()
    for mask in range(1 << len(edges)):
        boundary = 0
        for i, (u, v, _) in enumerate(edges):
            if mask >> i & 1:
                boundary ^= (1 << u) ^ (1 << v)
        if not boundary:
            zeros.add(mask)

    def score(space):
        return sum(all_weights[base ^ f] for f in space) / sum(all_weights[f] for f in space)

    spaces = {frozenset({0})}
    for cycle in zeros:
        spaces |= {space | {x ^ cycle for x in space} for space in spaces}
    for space in spaces:
        value = score(space)
        assert all_weights[base] <= value <= exact
        for cycle in zeros - space:
            assert value <= score(space | {x ^ cycle for x in space})
    assert score(zeros) == exact
    for alternate in paths:
        cycle = base ^ alternate
        if cycle:
            assert score({0, cycle}) == (all_weights[base] + all_weights[alternate]) / (1 + all_weights[cycle])
    g = []
    for i, (u, v, _) in enumerate(edges):
        alternative = max((all_weights[p] for p in path_rows(n, edges, u, v) if not p >> i & 1), default=0)
        g.append((t[i]+alternative)/(1+t[i]*alternative))
    assert all_weights[base] <= max(parity_product(p, g) for p in paths) <= exact


def matching(vertices, weights):
    if not vertices:
        return Q(1)
    a, *rest = vertices
    return max(weights[a, b] * matching([v for v in rest if v != b], weights) for b in rest)


def verify_quartet_and_budget():
    n = 6
    edges = [(0, 1, Q(1, 2)), (1, 2, Q(1, 3)), (1, 3, Q(4, 7)),
             (2, 4, Q(2, 5)), (2, 5, Q(3, 4))]
    d = [Q(1, 5), Q(0), Q(2, 7), Q(4, 5), Q(1, 2), Q(1, 3)]
    states = ising(n, edges)
    t = [e[2] for e in edges]
    pair = {(i,j): parity_product(path_rows(n, edges, i, j)[0], t) for i in range(n) for j in range(n)}
    neighbors = [[] for _ in range(n)]
    for a, b, r in edges:
        neighbors[a].append((b, r))
        neighbors[b].append((a, r))

    for k in (0, 2, 4, 6):
        for subset in combinations(range(n), k):
            spin = sum(w*prod(s[i] for i in subset) for s, w in states) / sum(w for _, w in states)
            assert spin == matching(subset, pair)
    for y in range(n):
        other = [i for i in range(n) if i != y and d[i]]
        best = [Q(-1)] * (len(other) + 1)
        for k in range(len(other) + 1):
            for selected in combinations(other, k):
                numer, denom = Q(0), Q(0)
                for size in range(k+1):
                    for subset in combinations(selected, size):
                        coeff = prod(d[i] for i in subset)
                        if size % 2:
                            numer += coeff * matching((y, *subset), pair)
                        else:
                            denom += coeff * matching(subset, pair)
                response = (d[y] + numer/denom)/(1+d[y]*numer/denom)
                rows = [(s, w*prod(1+d[i]*s[i] for i in (y, *selected))) for s, w in states]
                assert response == sum(w*s[y] for s, w in rows) / sum(w for _, w in rows)
                best[k] = max(best[k], response)

        def budget(v, parent):
            increments = [atanh(d[v])] if d[v] and v != y else []
            for w, bond in neighbors[v]:
                if w == parent:
                    continue
                cumulative = old_sent = 0.0
                for inc in budget(w, v):
                    cumulative += inc
                    sent = atanh(bond*tanh(cumulative))
                    increments.append(sent-old_sent)
                    old_sent = sent
            return sorted(increments, reverse=True)

        gains = budget(y, -1)
        for k, value in enumerate(best):
            assert isclose(float(value), tanh(atanh(d[y]) + sum(gains[:k])), abs_tol=1e-12)


def verify_bypass():
    n = 5
    edges = [(0, 1, Q(1, 2)), (1, 3, Q(1, 4)), (0, 2, Q(2, 5)),
             (2, 3, Q(1, 2)), (1, 2, Q(1, 3)), (3, 4, Q(1, 5))]
    native = (Q(1, 4), Q(1, 2), Q(0), Q(2, 3), Q(2, 5))
    t = [e[2] for e in edges]
    gamma = max(path_rows(n, edges, 0, 3), key=lambda m: parity_product(m,t))
    p = parity_product(gamma, t)
    exact = normalizer = hit = priced = Q(0)
    for mask, groups, prob in fk_table(n, edges):
        y_comp = groups[0]
        multi = Q(1)
        price = Q(1)
        for label in set(groups):
            ids = [i for i,g in enumerate(groups) if g == label]
            factor = (prod(1+native[i] for i in ids)+prod(1-native[i] for i in ids)) / 2
            multi *= factor
            if label == y_comp:
                price = 1/factor
        same = int(groups[3] == y_comp)
        path_open = int(mask & gamma == gamma)
        assert path_open <= same
        exact += prob*same
        normalizer += prob*multi
        hit += prob*multi*same
        priced += prob*multi*price*(same-path_open)
    hit /= normalizer
    priced /= normalizer
    assert p < p+priced <= exact <= hit
    for a in (Q(0), Q(1, 5), Q(7, 8)):
        b = Q(3, 5)
        def response(x):
            return (a+b*x)/(1+a*b*x)
        chord = b*(1-a*a)/((1+a*b*p)*(1+a*b))
        tangent = b*(1-a*a)/(1+a*b*p)**2
        assert response(p)+chord*priced <= response(exact) <= response(p)+tangent*(hit-p)


def verify_adaptive_energy():
    edges = [(0, 1, Q(1, 3)), (1, 2, Q(2, 5)), (0, 3, Q(1, 2)),
             (2, 3, Q(1, 4)), (1, 3, Q(1, 5)), (2, 4, Q(3, 7)), (3, 4, Q(1, 6))]
    fk = fk_table(5, edges)

    def even(labels, sites):
        odd = set()
        for i in sites:
            odd.symmetric_difference_update((labels[i],))
        return int(not odd)

    def expectation(rows, sites):
        return sum(p*even(g, sites) for _,g,p in rows) / sum(p for _,_,p in rows)

    for sites, other in [((0,3),(2,4)), ((0,1,3,4),(2,3))]:
        union = set(sites)^set(other)
        original = expectation(fk,union)-expectation(fk,sites)*expectation(fk,other)
        variation = within = Q(0)

        def reveal(rows, queried, depth):
            nonlocal variation, within
            prob = sum(p for _,_,p in rows)
            first_open = bool(rows[0][0] & 1)
            if depth == 0:
                i = 0
            elif depth == 1:
                i = 2 if first_open else 5
            elif depth == 2 and first_open:
                i = 4
            else:
                conditional = expectation(rows,union)-expectation(rows,sites)*expectation(rows,other)
                assert conditional >= 0
                within += prob*conditional
                return
            assert i not in queried
            shut = [r for r in rows if not r[0]>>i & 1]
            opened = [r for r in rows if r[0]>>i & 1]
            q = sum(p for _,_,p in opened)/prob
            du = expectation(opened,sites)-expectation(shut,sites)
            dv = expectation(opened,other)-expectation(shut,other)
            assert du >= 0 and dv >= 0
            variation += prob*q*(1-q)*du*dv
            reveal(shut, queried | {i}, depth+1)
            reveal(opened, queried | {i}, depth+1)

        reveal(fk, set(), 0)
        assert within + variation == original and within <= original


def verify_marked_surface():
    # A small two-layer face with a target strictly across it.
    n = 7
    sources, targets = (0, 1, 2), (5, 6)
    seam = (0, 1, 2)
    edges = [(0,3,Q(1,4)),(1,4,Q(1,3)),(2,5,Q(2,5)),
             (0,1,Q(1,2)),(1,2,Q(2,7)),(3,4,Q(1,5)),(4,5,Q(1,2)),(5,6,Q(1,3))]
    rows = fk_table(n, edges)
    masks = [sum(1 << i for i in mark) for k in range(4) for mark in combinations(seam,k)]
    native = Q(0)
    restricted, captured = defaultdict(Q), defaultdict(Q)
    histogram = defaultdict(Q)
    for mask, g, prob in rows:
        parts = {label: {i for i,l in enumerate(g) if l == label} for label in set(g)}
        weights = {l: len(c.intersection(sources))*len(c.intersection(targets)) for l,c in parts.items()}
        native += prob * sum(weights.values())
        for l,w in weights.items():
            o = sum(int(bool(mask >> i & 1)) for i in seam if g[edges[i][0]] == l)
            histogram[o] += prob*w
        for f in masks:
            touched = {g[edges[i][0]] for i in seam if f & mask & (1 << i)}
            captured[f] += prob*sum(weights[l] for l in touched)
            after = partition(n, edges, mask & ~f)
            endpoints = {after[v] for i in seam if f & mask & (1 << i) for v in edges[i][:2]}
            for u in sources:
                for x in targets:
                    if after[u] == after[x]:
                        restricted[f] += prob
                        if g[u] in touched:
                            assert after[u] in endpoints
    assert histogram[0] == 0 and sum(histogram.values()) == native
    for k in range(4):
        group = [m for m in masks if m.bit_count() == k]
        expected = sum(w*(1-Q(comb(3-o,k),comb(3,k))) for o,w in histogram.items())
        assert expected == sum(captured[m] for m in group)/len(group)
    for f in masks:
        surviving = [e for i,e in enumerate(edges) if not f >> i & 1]
        fresh = sum(prob * sum(g[u] == g[x] for u in sources for x in targets)
                    for _,g,prob in fk_table(n, surviving))
        assert fresh <= restricted[f] <= native

    # Compare each report-conditional mean with a zero-field forest score.
    reports = defaultdict(list)
    for mask,g,prob in rows:
        first = 1 << 3
        seen = first | (1 << (4 if mask & first else 7))
        reports[seen, mask & seen].append((g, prob))
    for (seen, opened), sample in reports.items():
        labels = partition(n,edges,opened)
        forest_edges = []
        # Bundles between known groups add their Ising couplings.
        odds = defaultdict(lambda: Q(1))
        for i,(u,v,t) in enumerate(edges):
            u,v = sorted((labels[u], labels[v]))
            if u != v and not seen >> i & 1:
                odds[u,v] *= (1+t)/(1-t)
        for (u,v),od in sorted(odds.items(), key=lambda item: -item[1]):
            forest_label = partition(n,forest_edges,(1 << len(forest_edges))-1)
            if forest_label[u] != forest_label[v]:
                forest_edges.append((u,v,(od-1)/(od+1)))
        known = sum(labels[u] == labels[x] for u in sources for x in targets)
        values = [e[2] for e in forest_edges]
        tree = sum(sum(parity_product(path,values) for path in path_rows(n,forest_edges,labels[u],labels[x]))
                   for u in sources for x in targets)
        exact = sum(p*sum(g[u]==g[x] for u in sources for x in targets) for g,p in sample) / sum(p for _,p in sample)
        assert known <= tree <= exact


if __name__ == "__main__":
    verify_quartet_and_budget()
    verify_cycle_constraints()
    verify_bypass()
    verify_adaptive_energy()
    verify_marked_surface()
    print("Verified optimal budgets, quartet moments, cycle spaces, bypass, stopped energy and face marking.")
