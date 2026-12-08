"""Exact finite-graph checks of contact deletion, inverse counting and the one-step detour."""

from collections import Counter, deque
from fractions import Fraction
from itertools import combinations, product
from math import comb

from check_protected_face import fk_table
from check_region_gluing import groups


class Leaf:
    def __init__(self, edges, root):
        self.edges = edges
        self.root = root
        self.incident = [
            sum(1 << i for i, edge in enumerate(edges) if site in edge)
            for site in range(7)
        ]
        self.paths = []
        for mask in range(1 << len(edges)):
            neighbors = [[] for _ in self.incident]
            for i, (left, right) in enumerate(edges):
                if mask & (1 << i):
                    neighbors[left].append(right)
                    neighbors[right].append(left)
            routes = {root: (root,)}
            queue = deque([root])
            while queue:
                site = queue.popleft()
                for neighbor in neighbors[site]:
                    if neighbor not in routes:
                        routes[neighbor] = (*routes[site], neighbor)
                        queue.append(neighbor)
            self.paths.append(routes)

    def additions(self, mask, other_face, endpoints):
        routes = self.paths[mask]
        result = {}
        for w in other_face - routes.keys() - endpoints:
            if mask & self.incident[w]:
                continue
            for i, (a, b) in enumerate(self.edges):
                if (a == w and b in routes) or (b == w and a in routes):
                    result[w] = 1 << i
                    break
        return result


def check_switch():
    face = set(range(6))
    left_edges = [(0, 1), (1, 2), (2, 3), (2, 4), (1, 5), (4, 6), (6, 3), (1, 4)]
    mirror = [5, 4, 3, 2, 1, 0, 6]
    right_edges = [(mirror[a], mirror[b]) for a, b in left_edges]
    leaves = (Leaf(left_edges, 0), Leaf(right_edges, 5))
    endpoints = {0, 5}
    host = [(a, b, 1) for a, b in left_edges] + [(a+7, b+7, 1) for a, b in right_edges]
    # Conditioning three actual exterior connections open couples the leaf marginals.
    wires = [(0, 7), (2, 9), (4, 11)]
    law, common, available = {}, {}, {}
    for lm, rm in product(range(1 << len(left_edges)), range(1 << len(right_edges))):
        left, right = leaves[0].paths[lm], leaves[1].paths[rm]
        overlap = face.intersection(left, right)
        if not overlap or 0 in right or 5 in left:
            continue
        pair = (lm, rm)
        common[pair] = overlap
        # Activity one gives unnormalised FK weight 2**(number of components).
        labels = groups(14, host, lm | (rm << len(left_edges)), wires)
        law[pair] = 2**len(set(labels))
        available[pair] = (
            leaves[0].additions(lm, face.intersection(right), endpoints),
            leaves[1].additions(rm, face.intersection(left), endpoints),
        )

    inverse_weights = Counter()
    max_jump = max_batch = 0
    for pair, overlap in common.items():
        paths = [leaf.paths[mask] for leaf, mask in zip(leaves, pair)]
        x = min(overlap, key=lambda z: (sum(len(p[z]) for p in paths), z))
        for w in overlap - {x}:
            side = int(w in paths[0][x])
            assert w not in paths[side][x]
            changed = list(pair)
            changed[side] &= ~leaves[side].incident[w]
            out = tuple(changed)
            assert x in common[out] and common[out] < overlap
            assert w in available[out][side]
            max_jump = max(max_jump, len(overlap) - len(common[out]))
            inverse_weights[out, side, w] += law[pair]

        for side, candidates in enumerate(available[pair]):
            max_batch = max(max_batch, len(candidates))
            for size in range(1, len(candidates) + 1):
                for subset in combinations(candidates, size):
                    changed = list(pair)
                    changed[side] |= sum(candidates[w] for w in subset)
                    out = tuple(changed)
                    assert common[out] == overlap.union(subset)
                    assert law[pair] <= law[out] * 2**size
                    for w in subset:
                        assert changed[side] & leaves[side].incident[w] == candidates[w]

    for (out, side, w), total in inverse_weights.items():
        degree = leaves[side].incident[w].bit_count()
        assert total <= (2**degree-1) * law[out]

    max_n = max(map(len, common.values()))
    assert max_n >= 4 and max_jump >= 2 and max_batch >= 2
    for side, k, b in product(range(2), range(1, max_n+1), range(1, max_batch+1)):
        moment = sum(mass * comb(len(available[pair][side]), b)
                     for pair, mass in law.items() if len(common[pair]) <= k)
        assert moment <= 2**b * comb(k+b, b) * sum(law.values())
    check_grafted_contacts(leaves, common)
    return len(law), max_n, max_jump, max_batch


def check_grafted_contacts(leaves, common):
    preserved_external_contact = False
    for size in (2, 3, 4):
        for points in combinations(range(1, 5), size):
            patch = {*points, 6}
            masks = []
            for leaf in leaves:
                inside = sum(1 << i for i, edge in enumerate(leaf.edges) if set(edge) <= patch)
                touches = sum(1 << i for i, edge in enumerate(leaf.edges) if set(edge) & patch)
                labels = groups(7, [(a, b, 1) for a, b in leaf.edges], inside)
                if len({labels[w] for w in patch}) != 1:
                    break
                masks.append((inside, touches))
            if len(masks) != 2:
                continue
            for pair, old in common.items():
                anchors = old.intersection(points)
                if not anchors:
                    continue
                x = min(anchors)
                changed = []
                for leaf, mask, (inside, touches) in zip(leaves, pair, masks):
                    route = leaf.paths[mask][x]
                    entry = next({u, v} for u, v in zip(route, route[1:]) if v in patch and u not in patch)
                    edge = next(i for i, e in enumerate(leaf.edges) if set(e) == entry)
                    changed.append((mask & ~touches) | inside | (1 << edge))
                new = common[tuple(changed)]
                assert set(points) <= new <= old.union(points)
                assert len(new) <= size + len(old) - 1
                preserved_external_contact |= bool(new.difference(points))
    assert preserved_external_contact


def check_detour():
    # Test every right-leaf configuration on the cube, including every boundary tie.
    sites = list(product(range(2), repeat=3))
    edges = [(i, j, 1) for i, a in enumerate(sites) for j, b in enumerate(sites[:i])
             if sum(abs(x-y) for x, y in zip(a, b)) == 1]
    states = [groups(len(sites), edges, mask) for mask in range(1 << len(edges))]
    for y, (i, j, k) in enumerate(sites):
        if k != 0:
            continue
        close = sum(1 << index for index, (a, b, _) in enumerate(edges) if y in (a, b))
        inward = sites.index((i, j, 1))
        bypass = set()
        for a, b, _ in edges:
            if y not in (a, b):
                continue
            lateral = b if a == y else a
            if lateral == inward:
                continue
            xx, yy, _ = sites[lateral]
            deeper = sites.index((xx, yy, 1))
            bypass.update((frozenset((lateral, deeper)), frozenset((deeper, inward))))
        force = sum(1 << index for index, (a, b, _) in enumerate(edges) if {a, b} in bypass)
        for mask, old in enumerate(states):
            new = states[(mask | force) & ~close]
            assert new.count(new[y]) == 1
            for a, b in combinations((x for x in range(len(sites)) if x != y), 2):
                assert old[a] != old[b] or new[a] == new[b]


def check_host_comparison():
    # The same two four-site leaves live in a free and a wired host.
    width = 4
    t = Fraction(1, 3)
    left = [(i, i+1, t) for i in range(width-1)]
    right = [(i+width, j+width, w) for i, j, w in left]
    seam = [(i, i+width, t) for i in range(width)]
    edges = left + right + seam
    boundary = (1, 6)
    u, v = 0, 3
    roots = (u, v+width)
    probabilities = []
    for wires in ([], [boundary]):
        totals = Counter()
        for mask, labels, weight in fk_table(2*width, edges, wires):
            inner = groups(2*width, left + right, mask)
            a = {z for z in range(width) if inner[z] == inner[u]}
            b = {z for z in range(width) if inner[z+width] == inner[v+width]}
            n = len(a & b)
            if v not in a and u not in b:
                for cap in (1, 2):
                    if 1 <= n <= cap:
                        totals[cap] += weight
            arm = any(labels[root] == labels[w] for root in roots for w in boundary)
            if arm:
                if n:
                    totals["possible_arm"] += weight
                if labels[roots[0]] == labels[roots[1]]:
                    totals["connected_arm"] += weight
        probabilities.append(totals)
    free, wired = probabilities
    assert free[1] != wired[1]
    assert all(abs(free[k] - wired[k]) <= wired["possible_arm"] for k in (1, 2))
    assert t * wired["possible_arm"] <= wired["connected_arm"]


if __name__ == "__main__":
    summary = check_switch()
    check_detour()
    check_host_comparison()
    print("Endpoint-exclusive states, largest overlap, largest deletion, largest insertion batch:", *summary)
    print("All FK switch counts, 4096 cube detours and the free–wired comparison verified.")
