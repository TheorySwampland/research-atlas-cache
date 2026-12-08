"""Exact checks of face-trace erasure and the two energy return identities."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

from check_protected_face import fk_table
from check_region_gluing import groups


def erase(side, edges, mask, root, w):
    layer = side**2
    labels = groups(side**3, edges, mask)
    component = {i for i, tag in enumerate(labels) if tag == labels[root]}
    inward = {w+layer}
    spokes = set()
    for k, (i, j, _) in enumerate(edges):
        if w not in (i, j):
            continue
        other = i+j-w
        if other < layer:
            inward.add(other+layer)
            if mask & (1 << k):
                spokes.add(frozenset((other, other+layer)))
    patch = inward | {w}
    new = mask
    for k, (i, j, _) in enumerate(edges):
        ends = {i, j}
        if not (ends & patch):
            continue
        edge = 1 << k
        take = w not in ends and (ends <= inward or frozenset(ends) in spokes
                                  or bool(mask & edge) and ends <= component)
        if take:
            new |= edge
        else:
            new &= ~edge
    result = groups(side**3, edges, new)
    after = {i for i, tag in enumerate(result) if tag == result[root]}
    assert after - patch == component - patch and inward <= after
    assert {i for i in after if i < layer} == {i for i in component if i < layer} - {w}
    assert result.count(result[w]) == 1
    return new


def grid(side):
    coords = list(product(range(side), repeat=3))
    return [(i, j, 1) for i, a in enumerate(coords) for j, b in enumerate(coords[:i])
            if sum(abs(x-y) for x, y in zip(a, b)) == 1]


def check_erasure():
    side = 2
    edges = grid(side)
    total = 0
    for mask in range(1 << len(edges)):
        labels = groups(8, edges, mask)
        for root in range(4):
            for w in range(4):
                if w != root and labels[root] == labels[w]:
                    erase(side, edges, mask, root, w)
                    total += 1
    # The deleted sites are articulation points on a straight surface path.
    # Every other face vertex must remain in the root cluster after both changes.
    side = 7
    edges = grid(side)
    strip = set(range(3*side, 4*side))
    mask = sum(1 << k for k, (i, j, _) in enumerate(edges) if i in strip and j in strip)
    root, x, y = 3*side, 3*side+1, 3*side+5
    for first, second in ((x, y), (y, x)):
        changed = erase(side, edges, mask, root, first)
        changed = erase(side, edges, changed, root, second)
        labels = groups(side**3, edges, changed)
        assert labels[first+side**2] == labels[root] == labels[second+side**2]
        assert {i for i in range(side**2) if labels[i] == labels[root]} == strip - {x, y}
    return total


def check_energy():
    # exp(2J)=2 at each edge. Given an overlap q, the induced coupling is 2J.
    n = 6
    edges = [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)]
    spins = list(product((-1, 1), repeat=n))
    weights = {s: 2**sum(s[i] == s[j] for i, j in edges) for s in spins}
    z = sum(weights.values())
    probes = [(e, f) for e, f in combinations(edges, 2)] + [(e, e) for e in edges]
    cov, first, second = {}, defaultdict(Q), defaultdict(Q)

    def mean(sites):
        return Q(sum(w*prod(s[i] for i in sites) for s, w in weights.items()), z)

    for e, f in probes:
        a, b = e
        c, d = f
        cov[e, f] = mean((*e, *f)) - mean(e)*mean(f)
        cross = mean((a,c))*mean((b,d)) + mean((a,d))*mean((b,c))
        assert 0 <= cov[e,f] <= cross

    base = fk_table(n, [(a, b, Q(1,3)) for a, b in edges])
    equality = defaultdict(Q)
    product_mean = defaultdict(Q)
    for _, labels, probability in base:
        for e in edges:
            a, b = e
            equality[e] += probability * (labels[a] == labels[b])
        for e, f in probes:
            a, b = e
            c, d = f
            if labels[a] != labels[b] and {labels[a], labels[b]} == {labels[c], labels[d]}:
                first[e,f] += probability
            product_mean[e,f] += probability * (labels[a] == labels[b] and labels[c] == labels[d])
    for e, f in probes:
        outer = product_mean[e,f] - equality[e]*equality[f]
        assert outer >= 0 and cov[e,f] == first[e,f] + outer

    overlap_second = overlap_fourth = Q(0)
    for q in spins:
        qweight = Q(sum(weights[s]*weights[tuple(x*y for x,y in zip(s,q))] for s in spins), z*z)
        overlap_second += qweight * sum(q)**2
        overlap_fourth += qweight * sum(q)**4
        doubled = [(i, j, Q(3,5)) for i, j in edges if q[i] == q[j]]
        for _, labels, probability in fk_table(n, doubled):
            tags = {}
            for e in edges:
                a, b = e
                if q[a] != q[b]:
                    tags[e] = (labels[a], labels[b]) if q[a] == 1 else (labels[b], labels[a])
            for e, f in probes:
                if e in tags and tags[e] == tags.get(f):
                    second[e,f] += 2*qweight*probability
    assert all(cov[pair] == second[pair] for pair in probes)
    assert any(0 < first[pair] < second[pair] for pair in probes)
    labels_law = defaultdict(Q)
    for _, labels, weight in base:
        labels_law[tuple(labels)] += weight
    total = cross = conditional_fourth_floor = Q(0)
    for left, wl in labels_law.items():
        for right, wr in labels_law.items():
            parts = tuple(zip(left, right))
            masses = Counter(parts)
            inside = (Counter(parts[:3]), Counter(parts[3:]))
            square = sum(m*m for m in masses.values())
            total += wl*wr*square
            cross += wl*wr*(square-sum(m*m for child in inside for m in child.values()))
            conditional_fourth_floor += wl*wr*square*square
    assert total == overlap_second == sum(mean((i,j))**2 for i in range(n) for j in range(n))
    assert cross == 2*sum(mean((i,j))**2 for i in range(3) for j in range(3,n))
    assert conditional_fourth_floor <= overlap_fourth <= 9*overlap_second**2
    return len(probes)


def check_fractional_split():
    p = 1.75
    def gain(values):
        return sum(values)**p - sum(v**p for v in values)

    vectors = tuple(product(range(3), repeat=4))
    for a, b in product(vectors, repeat=2):
        together = tuple(x+y for x, y in zip(a, b))
        assert gain(together) + 1e-11 >= gain(a) + gain(b)
    for cells in vectors:
        children = (sum(cells[:2]), sum(cells[2:]))
        increments = gain(children) + gain(cells[:2]) + gain(cells[2:])
        assert abs(sum(cells)**p - sum(x**p for x in cells) - increments) < 1e-11


if __name__ == "__main__":
    print("Local erasures verified:", check_erasure())
    print("Exact FK and opposite-overlap covariance checks:", check_energy())
    print("Independent intersection, block split, and fourth-moment identities verified.")
    check_fractional_split()
    print("Fractional gains under merging and dyadic telescoping verified.")
