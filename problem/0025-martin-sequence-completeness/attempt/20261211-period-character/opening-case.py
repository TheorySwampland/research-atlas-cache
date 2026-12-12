"""First and second Martin term tests of the four-vertex openings of 31/35."""

from collections import Counter, defaultdict
from itertools import combinations, permutations

import networkx as nx

from response import EXAMPLE, pair, unfold

PAIRS = [
    ((1, 2, 3, 6), (1, 4, 2, 3)),
    ((1, 3, 6, 7), (1, 4, 2, 3)),
    ((1, 4, 10, 6), (2, 3, 7, 6)),
    ((3, 10, 6, 7), (2, 8, 3, 6)),
    ((5, 9, 6, 7), (2, 8, 3, 6)),
    ((5, 10, 6, 8), (1, 8, 2, 4)),
    ((1, 6, 5, 10), (2, 4, 6, 8)),
    ((1, 6, 7, 2), (2, 4, 5, 3)),
]


def candidate(l, r, subset):
    g = nx.Graph(EXAMPLE[l])
    terms = Counter({tuple(sorted(EXAMPLE[l] * r)): 1})
    while len(g) > 4:
        u = min(
            set(g) - set(subset),
            key=lambda v: (g.degree(v), sum(w in subset for w in g[v])),
        )
        g.add_edges_from(combinations(g[u], 2))
        g.remove_node(u)
        terms = unfold(terms, u)
    return {
        tuple(m.count(pair(subset[0], j)) for j in subset[1:]): w
        for m, w in terms.items()
    }


def representative(l):
    g = nx.Graph(EXAMPLE[l])
    perms = list(nx.isomorphism.GraphMatcher(g, g).isomorphisms_iter())
    return [
        s
        for s in combinations(range(1, 11), 4)
        if s == min(tuple(sorted(p[i] for i in s)) for p in perms)
    ]


def canonical(t):
    return min(
        tuple(sorted((tuple(m[i] for i in p), x) for m, x in t.items()))
        for p in permutations(range(3))
    )


def verify():
    tables = {}
    for l in [31, 35]:
        book = defaultdict(list)
        for s in representative(l):
            k = canonical(candidate(l, 1, s))
            book[k].append(s)
        tables[l] = book
        print(l, len(book), sum(map(len, book.values())))
    common = tables[31].keys() & tables[35].keys()
    print("total common", len(common))
    assert len(common) == 6
    pairs = {(s, v) for k in common for s in tables[31][k] for v in tables[35][k]}
    assert pairs == {(tuple(sorted(s)), tuple(sorted(t))) for s, t in PAIRS}
    counts = [set(), set()]
    for s, t in PAIRS:
        for r in (1, 2):
            u = candidate(31, r, s)
            assert u == candidate(35, r, t)
            counts[r - 1].add(canonical(u))
            if r == 1:
                print(s, t, u)
    assert [len(c) for c in counts] == [6, 6]


if __name__ == "__main__":
    verify()
