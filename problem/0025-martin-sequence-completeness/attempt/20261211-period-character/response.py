"""Exact open Wick response of the two exteriors, with four formal null points."""

from collections import Counter
from functools import lru_cache

from example import EXAMPLE


def pair(i, j):
    return (min(i, j), max(i, j))


@lru_cache(None)
def transitions(m):
    if not any(m):
        return (((), 1),)
    x = next(i for i, v in enumerate(m) if v)
    b = list(m)
    b[x] -= 1
    accum = Counter()
    for j, q in enumerate(b):
        if not q or j == x:
            continue
        b[j] -= 1
        if 2 * max(b) <= sum(b):
            for tail, t in transitions(tuple(b)):
                accum[tuple(sorted(tail + (pair(x, j),)))] += q * t
        b[j] += 1
    return tuple(accum.items())


def unfold(terms, u):
    out = Counter()
    for edges, C in terms.items():
        incident = Counter()
        rest = []
        for i, j in edges:
            if i == u:
                incident[j] += 1
            elif j == u:
                incident[i] += 1
            else:
                rest.append((i, j))
        keys = sorted(incident, key=incident.get, reverse=True)
        for row, w in transitions(tuple(incident[j] for j in keys)):
            new = [pair(keys[i], keys[j]) for i, j in row]
            out[tuple(sorted(rest + new))] += C * w
    return out


def boundary(l, r):
    u, bd, order = {
        31: (3, (1, 2, 6, 7), (5, 9, 10, 4, 8)),
        35: (1, (2, 3, 4, 5), (7, 9, 6, 8, 10)),
    }[l]
    edges = tuple(sorted(e for e in EXAMPLE[l] if u not in e and e != bd[:2])) * r
    terms = Counter({edges: 1})
    for v in order:
        terms = unfold(terms, v)
    result = Counter()
    for t, w in terms.items():
        i, j, k, f = bd
        a, b, c = (t.count(pair(i, n)) for n in [j, k, f])
        assert (
            t.count(pair(k, f)) == a + r
            and b == t.count(pair(j, f))
            and c == t.count(pair(j, k))
        )
        result[a, b, c] += w
    return dict(sorted(result.items()))


def verify_double(r):
    from itertools import combinations, combinations_with_replacement
    from math import comb, prod
    from math import factorial as f

    edges = [(0, 4), (1, 4), (4, 5), (4, 6), (2, 5), (3, 5), (5, 6)]
    raw = Counter({tuple(sorted(edges * r)): 1})
    ref = unfold(unfold(raw, 4), 5)
    alt = Counter()
    for g in combinations_with_replacement(combinations(range(4), 2), r):
        d = Counter(u for edge in g for u in edge)
        p = Counter(g)
        i, j = p[0, 1], p[2, 3]
        s = sum(
            comb(r, k) * comb(r - k, l) * comb(i, k) * comb(j, l)
            for k in range(i + 1)
            for l in range(j + 1)
        )
        s2 = sum(
            comb(i, l) * comb(r + l, l) * comb(r - i + j, r - l) for l in range(i + 1)
        )
        assert s == s2
        ex = [(u, 6) for u in range(4) for k in range(r - d[u])]
        denom = prod(map(f, tuple(p.values()) + tuple(r - d[u] for u in range(4))))
        z, rem = divmod(f(r) ** 7 * s, denom)
        assert not rem
        alt[tuple(sorted(list(g) + ex))] = z
    assert ref == alt
    return len(alt)


def minimum_sets(label, pair0):
    from itertools import combinations

    u, bd = {31: (3, (1, 2, 6, 7)), 35: (1, (2, 3, 4, 5))}[label]
    pair1 = {bd[i] for i in pair0}
    inside = sorted(set(range(1, 11)) - {u} - set(bd))
    D = {}
    for k in range(6):
        for subset in combinations(inside, k):
            union = set(subset) | pair1
            D[subset] = 2 * k - sum(
                set(e) <= union and set(e) != pair1 for e in EXAMPLE[label]
            )
    return [a for a, b in D.items() if b == min(D.values())]


if __name__ == "__main__":
    for r in range(1, 5):
        print("Double star", r, verify_double(r))
    for r in (1, 2):
        q = boundary(31, r)
        assert q == boundary(35, r)
        print("Equal response", r, q)
    for j in (31, 35):
        for k in (2, 1):
            print("Collision", j, (0, k), minimum_sets(j, (0, k)))
