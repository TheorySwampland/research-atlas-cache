"""Exact finite-graph checks for a protected tile and the wired port response."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

from check_region_gluing import groups
from check_seam_price import ising


def fk_table(n, edges, wires=()):
    rows = []
    for mask in range(1 << len(edges)):
        label = groups(n, edges, mask, wires)
        weight = 2**len(set(label)) * prod(
            2*t/(1-t) for i, (_, _, t) in enumerate(edges) if mask >> i & 1
        )
        rows.append((mask, label, Q(weight)))
    z = sum(w for _, _, w in rows)
    return [(m, g, w/z) for m, g, w in rows]


def determinant(matrix):
    if not matrix:
        return Q(1)
    return sum((-1)**i * v * determinant([r[:i] + r[i+1:] for r in matrix[1:]])
               for i, v in enumerate(matrix[0]) if v)


def verify_ports():
    # Two sites in each boundary group, two interior sites and nonuniform interactions.
    edges = [(0, 4, Q(1, 3)), (1, 4, Q(1, 4)), (1, 5, Q(2, 5)), (2, 4, Q(1, 5)),
             (2, 5, Q(2, 7)), (3, 5, Q(1, 2)), (4, 5, Q(1, 3))]
    spins = ising(6, edges)
    z = sum(w for _, w in spins)
    states = list(product((-1, 1), repeat=2))
    joint = defaultdict(Q)
    for s, w in spins:
        joint[s[:2], s[2:4]] += w/z
    pa = [sum(joint[a, b] for b in states) for a in states]
    pb = [sum(joint[a, b] for a in states) for b in states]

    def hit(wires):
        return sum(w for _, g, w in fk_table(6, edges, wires)
                   if set(g[:2]) & set(g[2:4]))

    a, b = hit([(0, 1)]), hit([(2, 3)])
    both = hit([(0, 1), (2, 3)])
    assert a*b <= both**2
    # Centered indicator bases with one outcome omitted span all mean-zero functions.
    def covariance(probs):
        return [[p*int(i == j)-p*q for j, q in enumerate(probs[:3])]
                for i, p in enumerate(probs[:3])]
    u, v = covariance(pa), covariance(pb)
    cross = [[joint[x, y]-pa[i]*pb[j] for j, y in enumerate(states[:3])]
             for i, x in enumerate(states[:3])]
    block = [row + c for row, c in zip(u, cross)]
    block.extend(list(c) + [a*b*y for y in row] for c, row in zip(zip(*cross), v))
    for size in range(1, 7):
        for sub in combinations(range(6), size):
            assert determinant([[block[i][j] for j in sub] for i in sub]) >= 0

    mark = lambda s: 3*s[4] + 11*s[5]
    fixed = [(s, w) for s, w in spins if s[:2] == (1, 1)]
    magnetization = sum(w*mark(s) for s, w in fixed) / sum(w for _, w in fixed)
    f = [sum(w*mark(s)*s[i] for s, w in spins)/z for i in (0, 1)]
    g = sum(w*s[0]*s[1] for s, w in spins)/z
    projection_sq = (f[0]**2 - 2*g*f[0]*f[1] + f[1]**2)/(1-g*g)
    assert 0 < projection_sq <= magnetization**2


def verify_deletion():
    # Two four-site leaves; each tile contains two rungs. The removed leaf
    # cluster depends on the leaf bonds, before choosing which tile to use.
    leaf = [(i, i+1, Q(1, 3)) for i in (0, 1, 2, 4, 5, 6)]
    rungs = [(i, i+4, Q(2, 5)) for i in range(4)]
    host = fk_table(8, leaf+rungs)
    interior = defaultdict(Q)
    for m, _, w in host:
        interior[m & 63] += w
    for tile in ((0, 1), (2, 3)):
        sites = (*tile, *(i+4 for i in tile))
        bonds = [rungs[i] for i in tile]
        def witness(inner_mask, opened, removed):
            edges = [leaf[i] for i in range(6) if inner_mask >> i & 1
                     and leaf[i][0] in sites and leaf[i][1] in sites]
            edges += [e for i, e in enumerate(bonds) if opened >> i & 1]
            edges = [e for e in edges if not (set(e[:2]) & removed)]
            labels = groups(8, edges, (1 << len(edges))-1)
            return len({labels[x] for x in sites}) == 1
        free_pairs = [e for e in leaf if e[0] in sites and e[1] in sites]
        local = sum(w for _, g, w in fk_table(8, free_pairs + bonds) if len({g[x] for x in sites}) == 1)
        success = preserved = Q(0)
        for inner_mask, mass in interior.items():
            wires = [e[:2] for i, e in enumerate(leaf) if inner_mask >> i & 1]
            inner = groups(8, [], 0, wires)
            seed = max(range(4), key=lambda x: inner[:4].count(inner[x]))
            removed = {x for x in range(8) if inner[x] == inner[seed]}
            kept = [i for i, e in enumerate(bonds) if not (set(e[:2]) & removed)]
            ref = fk_table(8, bonds, wires)
            lower = fk_table(8, [bonds[i] for i in kept], wires)
            intact = sum(w for m, g, w in ref
                         if witness(inner_mask, m, set()) and g[sites[0]] != g[seed])
            after = sum(w for m, _, w in lower
                        if witness(inner_mask, sum(1 << k for i, k in enumerate(kept) if m >> i & 1), removed))
            assert after >= intact
            success += mass * sum(w for m, _, w in ref if witness(inner_mask, m, set()))
            preserved += mass * intact
        assert success >= local and preserved > 0


if __name__ == "__main__":
    verify_ports()
    verify_deletion()
    print("Verified wired response, nonlinear port correlation, and conditional seed deletion on both protected tiles.")
