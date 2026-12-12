"""Exact tests of projective-plane frames for the 31/35 equality.

Run with uv run --with networkx python frame.py.
The labels are the Panzer--Schnetz table (arXiv:1603.04289v2).
"""

from collections import Counter, defaultdict
from itertools import combinations

import networkx as nx

from example import EXAMPLE


def decompletions(G):
    seen = []
    for v in sorted(G):
        H = G.copy()
        H.remove_node(v)
        if not any(nx.is_isomorphic(H, j) for j in seen):
            yield v, H
            seen.append(H)


def covers(H):
    """Yield unordered simple cycle double covers with h cycles."""
    edges = sorted(tuple(sorted(e)) for e in H.edges)
    n = len(edges)
    h = n - len(H) + 1
    cycles = sorted((len(c), c) for c in nx.simple_cycles(H))
    sides, incident = [], [[] for _ in edges]
    for i, (k, c) in enumerate(cycles):
        side = {}
        for u, v in zip(c, c[1:] + c[:1]):
            e = edges.index((min(u, v), max(u, v)))
            side[e] = 1 if u < v else -1
            incident[e].append(i)
        sides.append(side)
    cap = [2] * n
    chosen = []

    def extend(rem, total, forbidden):
        if not rem:
            if total == 0:
                yield tuple(cycles[i][1] for i in chosen), [sides[i] for i in chosen]
            return
        maxlen = total - 3 * (rem - 1)
        if maxlen < 3:
            return
        opts = []
        for e, k in enumerate(cap):
            if k:
                good = []
                for i in incident[e]:
                    if cycles[i][0] > maxlen:
                        break
                    if i not in forbidden and all(cap[j] for j in sides[i]):
                        good.append(i)
                if len(good) < k:
                    return
                opts.append((len(good), k, good))
        if not opts:
            return
        _, k, good = min(opts)
        banned = forbidden.copy()
        for i in good:
            banned.add(i)
            for j in sides[i]:
                cap[j] -= 1
            chosen.append(i)
            yield from extend(rem - 1, total - len(sides[i]), banned)
            chosen.pop()
            for j in sides[i]:
                cap[j] += 1

    yield from extend(h, 2 * n, set())


def signed(sides):
    """Row i is circulation around cycle i. Test row independence by signed incidence."""
    G = nx.MultiGraph()
    G.add_nodes_from(range(len(sides)))
    for e in sorted(set().union(*sides)):
        (a, s), (b, t) = [(i, row[e]) for i, row in enumerate(sides) if e in row]
        G.add_edge(a, b, sign=-s * t, label=e)
    for component in nx.connected_components(G):
        root = next(iter(component))
        color = {root: 1}
        for a, b in nx.bfs_edges(G, root):
            color[b] = color[a] * next(iter(G[a][b].values()))["sign"]
        if all(
            color[a] * color[b] == d["sign"]
            for a, b, d in G.subgraph(component).edges(data=True)
        ):
            return None
    return G


def flipped(G):
    """x_a - sign*x_b in axes a,b. Half-edges have one axis."""
    edges = [(a, b, d["sign"], 1) for a, b, d in G.edges(data=True)]
    return edges + [(v, -1, 0, 4 - G.degree(v)) for v in G if G.degree(v) != 4]


def fingerprint(edges):
    """Weighted collinear triples, refined point by point."""
    n = len(edges)
    lines = []
    for i, j, k in combinations(range(n), 3):
        vertices = {v for m in (i, j, k) for v in edges[m][:2]}
        vertices.discard(-1)
        if (
            len(vertices) == 2
            or len(vertices) == 3
            and edges[i][2] * edges[j][2] * edges[k][2] == 1
            and all(sum(v in edges[m][:2] for m in (i, j, k)) == 2 for v in vertices)
        ):
            lines.append((i, j, k))
    profile = [[edges[i][3]] for i in range(n)]
    for line in lines:
        for i in line:
            profile[i].append(tuple(sorted(edges[j][3] for j in line if j != i)))
    return tuple(sorted((v[0], tuple(sorted(v[1:]))) for v in profile))


def main():
    book = {}
    for label, edges in EXAMPLE.items():
        result = defaultdict(list)
        for v, H in decompletions(nx.Graph(edges)):
            found = Counter()
            for cycles, sides in covers(H):
                S = signed(sides)
                if S is None:
                    continue
                assert nx.is_connected(S)
                F = flipped(S)
                key = fingerprint(F)
                result[key].append((v, cycles, F))
                found[tuple(sorted(4 - len(c) for c in cycles if len(c) != 4))] += 1
            print(label, v, sum(found.values()), dict(found))
        book[label] = result
    common = book[31].keys() & book[35].keys()
    assert not common
    print("Common profiles", len(common))
    for key in sorted(common):
        print(key, "multiplicities", len(book[31][key]), len(book[35][key]))


if __name__ == "__main__":
    main()
