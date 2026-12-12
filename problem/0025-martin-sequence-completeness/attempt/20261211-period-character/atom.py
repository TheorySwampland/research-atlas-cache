"""Finite checks of the triangle-product theorem. Run with uv run --with networkx python atom.py."""

from functools import lru_cache
from itertools import combinations
from math import factorial, isqrt

import networkx as nx

from response import transitions

# graph6 names in the original order of the Panzer--Schnetz list at arXiv:1603.04289v2.
LABEL = {
    3: ["D~{"],
    4: ["E}lw"],
    5: ["F}hXw"],
    6: ["G}hPW{", "G}gqW{", "G}KsY[", "GrXc{w"],
    7: [
        "H}hPOkN",
        "H}hOpKN",
        "H}goqKN",
        "H}gWqKf",
        "H}MIPKV",
        "H}MHQKV",
        "H}KgsLF",
        "H{dQ`[m",
        "H{dPa[m",
        "H{dPiWj",
        "H{Sy`UF",
    ],
}
# Initial representatives from geng -q -d4 -D4 n. Completeness is checked below by orbit sizes.
ALL = [
    "D~{",
    "E]~o",
    "FFzvO",
    "FUzro",
    "G?~vf_",
    "GCzvbo",
    "GEnfbW",
    "GEnbvG",
    "GQzTrg",
    "GQyurg",
    "H?zVf_{",
    "H?zTv`s",
    "HCrfbo{",
    "HCpvbqk",
    "HCpvV_{",
    "HCpvRqs",
    "HCZbmqw",
    "HCZVRqs",
    "HCZTv`k",
    "HCXk~bo",
    "HCY^N`w",
    "HEhfcxk",
    "HEhethk",
    "HEherik",
    "HEhbtjK",
    "HQhVTh[",
]


def graph(name):
    return nx.from_graph6_bytes(name.encode("ascii"))


@lru_cache(None)
def labelled_count(ds):
    if not ds:
        return 1
    d, *others = ds
    total = 0
    for nbrs in combinations(range(len(others)), d):
        t = tuple(
            sorted((w - int(i in nbrs) for i, w in enumerate(others)), reverse=True)
        )
        if not t or t[-1] >= 0:
            total += labelled_count(t)
    return total


def primitive(G):
    return all(
        nx.cut_size(G, S) > 4
        for k in range(2, len(G) // 2 + 1)
        for S in combinations(G, k)
    )


def cut(G):
    for S in combinations(sorted(G), 3):
        c = list(nx.connected_components(G.subgraph(set(G) - set(S))))
        if len(c) > 1:
            assert len(c) == 2
            return S, c
    return None


def decompose(G, atoms):
    c = cut(G)
    if c is None:
        indices = [lab for lab, g in atoms.items() if nx.is_isomorphic(G, g)]
        assert len(indices) == 1
        return indices
    S, parts = c
    assert not G.subgraph(S).number_of_edges()
    result = []
    for W in parts:
        H = nx.Graph(G.subgraph(W | set(S)))
        H.add_edges_from(combinations(S, 2))
        assert all(d == 4 for i, d in H.degree()) and primitive(H)
        result += decompose(H, atoms)
    return result


def find_dual(g1, g2):
    for v in g1:
        H = g1.copy()
        H.remove_node(v)
        yes, embedding = nx.check_planarity(H)
        if not yes:
            continue
        faces = {}
        count = 0
        for u, w in embedding.edges():
            if (u, w) in faces:
                continue
            C = embedding.traverse_face(u, w)
            for edge in zip(C, C[1:] + C[:1]):
                faces[edge] = count
            count += 1
        dual = nx.Graph([(faces[i, j], faces[j, i]) for i, j in H.edges()])
        if dual.number_of_edges() != H.number_of_edges() or nx.number_of_selfloops(
            dual
        ):
            continue
        for w in g2:
            F = g2.copy()
            F.remove_node(w)
            if nx.is_isomorphic(dual, F):
                return (v + 1, w + 1)
    raise AssertionError("missing plane-duality witness")


@lru_cache(None)
def martin(G):
    n = len(G)
    if n == 3:
        return 1
    i = min(range(n), key=lambda j: sum(w != 0 for w in G[j]))
    vs = sorted(set(range(n)) - {i}, key=lambda j: -G[i][j])
    m = tuple(G[i][j] for j in vs if G[i][j])
    H = [[G[j][k] for k in vs] for j in vs]
    ans = 0
    for pairs, mult in transitions(m):
        F = [a.copy() for a in H]
        for j, k in pairs:
            F[j][k] += 1
            F[k][j] += 1
        ans += mult * martin(tuple(map(tuple, F)))
    return ans


def value(G, r):
    return martin(tuple(tuple(r * int(G.has_edge(i, j)) for j in G) for i in G))


def verify_sewing(atoms):
    for different, cross, k in ((0, 0, 4), (0, 1, 8), (1, 0, 11), (1, 1, 5)):
        e = [(3, 4), (4, 5), (3, 0), (3, 1), (3, 2), (4, 0), (5, 1), (5, 2)]

        def other(i, different=different):
            if i >= 3:
                return i + 3
            return 1 - i if different and i < 2 else i

        closed = nx.Graph(
            e + [(other(i), other(j)) for i, j in e] + [(4, 7 + cross), (5, 8 - cross)]
        )
        assert nx.is_isomorphic(closed, atoms[7, k])


def verify():
    atoms = {
        (l, i): graph(name) for l, seq in LABEL.items() for i, name in enumerate(seq, 1)
    }
    verify_sewing(atoms)
    for label, g in atoms.items():
        assert len(g) == label[0] + 2 and all(d == 4 for i, d in g.degree())
        assert primitive(g) and cut(g) is None
        triangles = [
            set(combinations(c, 2))
            for c in combinations(sorted(g), 3)
            if g.subgraph(c).number_of_edges() == 3
        ]
        assert any(not (i & j) for i, j in combinations(triangles, 2)) == (
            label != (6, 4)
        )
    for u, v in ((4, 7), (5, 10)):
        print("duality", u, v, find_dual(atoms[7, u], atoms[7, v]))
    names = set()
    for n in range(5, 10):
        L = [graph(g) for g in ALL if ord(g[0]) - 63 == n]
        assert all(all(d == 4 for i, d in g.degree()) for g in L)
        assert not any(nx.is_isomorphic(a, b) for a, b in combinations(L, 2))
        total = 0
        cases = []
        for G in L:
            count = sum(
                1 for _ in nx.isomorphism.GraphMatcher(G, G).isomorphisms_iter()
            )
            assert factorial(n) % count == 0
            total += factorial(n) // count
            if primitive(G):
                labs = decompose(G, atoms)
                names.update(labs)
                cases.append(
                    sorted(10 * a + b if b < 10 else 100 * a + b for a, b in labs)
                )
        assert total == labelled_count((4,) * n)
        print(n, len(L), total, len(cases), cases)
    assert names == set(atoms)
    first = {}
    values = {}
    for k, g in atoms.items():
        one, two = value(g, 1), value(g, 2)
        martin.cache_clear()
        assert two % 4 ** (k[0] - 1) == 0
        print(k, one, two, two // 4 ** (k[0] - 1))
        if k not in [(7, 7), (7, 10)]:
            first[k] = one
            values[k] = two
    small = list(first.values()) + [1, 6**2, 6 * 14, 6 * 34, 6**3, 14**2]
    assert len(set(small)) == len(small) == 22
    for column in [first, values]:
        x = column[7, 3] ** 2 * column[7, 8]
        y = column[4, 1] ** 2 * column[7, 9] ** 2
        assert (x == y) == (column is first)
    # A prime divides exactly one remaining second term. At the end any prime of the last row works.
    while values:
        for lab, n in values.items():
            for p in range(2, 60000):
                if n % p:
                    continue
                if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
                    continue
                if all(m % p for j, m in values.items() if lab != j):
                    print("pivot", lab, p)
                    break
            else:
                continue
            del values[lab]
            break
        else:
            raise AssertionError(values)


if __name__ == "__main__":
    verify()
