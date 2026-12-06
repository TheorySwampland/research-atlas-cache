# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Check the two deletion identities and the four-window lower bounds by finite sums."""

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import prod, sqrt

SITES = range(6)
EDGES = [(0, 4, F(1, 4)), (1, 4, F(1, 5)), (2, 5, F(2, 7)), (3, 5, F(1, 3)),
         (4, 5, F(2, 9)), (1, 5, F(1, 6)), (2, 4, F(1, 3))]
CORE = (4, 5)
PAIRINGS = ((0, 1, 2, 3), (0, 2, 1, 3))
MARKS = {4: (0, F(1, 9)), 3: (1, F(1, 11)), 5: (1, F(1, 11))}


@lru_cache(None)
def moments(removed):
    states = list(product((-1, 1), repeat=len(SITES)))
    def weight(spins):
        return prod((1 + t * spins[i] * spins[j] for i, j, t in EDGES
                     if i not in removed and j not in removed), start=F(1))
    weights = [weight(spins) for spins in states]
    z = sum(weights)
    def moment(*vertices):
        if any(i in removed for i in vertices):
            return F(0)
        return sum(w * prod(spins[i] for i in vertices) for spins, w in zip(states, weights)) / z
    g = [[moment(i, j) for j in SITES] for i in SITES]
    k = sum(g[0][i]*g[j][l] for i,j,l in ((1,2,3), (2,1,3), (3,1,2))) - moment(0,1,2,3)
    return g, k


def parity(sources):
    records = []
    for mask in range(1 << len(EDGES)):
        edges = [edge for i, edge in enumerate(EDGES) if mask & (1 << i)]
        boundary = 0
        for u, v, _ in edges:
            boundary ^= (1 << u) | (1 << v)
        if boundary == sources:
            records.append((mask, prod((t for _, _, t in edges), start=F(1))))
    z = sum(weight for _, weight in records)
    return [(mask, weight/z) for mask, weight in records]


@lru_cache(None)
def full_pair(sources):
    result = defaultdict(F)
    for a, wa in parity(sources):
        for b, wb in parity(0):
            fixed = a | b
            choices = [j for j in range(len(EDGES)) if not (fixed >> j) & 1]
            for bits in product((0, 1), repeat=len(choices)):
                mask, mass = fixed, wa * wb
                for j, bit in zip(choices, bits):
                    p = EDGES[j][2]**2
                    mask |= bit << j
                    mass *= p if bit else 1-p
                result[mask] += mass
    assert sum(result.values()) == 1
    return result


@lru_cache(None)
def cluster(mask, x):
    seen = {x}
    while True:
        new = set(seen)
        for j, (u, v, _) in enumerate(EDGES):
            if mask & (1 << j) and (u in seen or v in seen):
                new.update((u,v))
        if new == seen:
            return frozenset(seen)
        seen = new


def mark_law():
    records = []
    for chosen in product((0, 1), repeat=len(MARKS)):
        sites = [x for x, yes in zip(MARKS, chosen) if yes]
        mass = prod(p if yes else 1-p for (_, p),yes in zip(MARKS.values(), chosen))
        strata = frozenset(MARKS[x][0] for x in sites)
        records.append((sites, mass, strata))
    return records


def domain_law():
    by_stratum = defaultdict(lambda: defaultdict(F))
    for mask, mass in full_pair(0).items():
        for sites, probability, strata in mark_law():
            removed = frozenset().union(*(cluster(mask,x) for x in sites))
            by_stratum[strata][removed] += mass * probability
    return by_stratum


def t_value(g):
    return sum(prod(g[i][x] for i in range(4)) for x in CORE)


def denominator(g, g2, pairing):
    i, j, k, l = pairing
    def arm(a, b, x, y):
        return g[a][x]*g[b][y] + g[a][y]*g[b][x]
    return sum(g2[x][y]*arm(i,j,x,y)*arm(k,l,x,y) for x in CORE for y in CORE)


def lower_bound(target, d):
    return float(target)**2 / sum(sqrt(float(value)) for value in d)**2 if all(d) else 0.0


def conservative(law):
    g, _ = moments(frozenset())
    total = sum(law.values())
    law = {r:w/total for r,w in law.items()}
    g2 = [[sum(w*moments(r)[0][x][y]**2 for r,w in law.items()) for y in SITES] for x in SITES]
    losses = sum(prod(g[k][x] for k in range(4) if k!=i) *
                 (g[i][x]-sum(w*moments(r)[0][i][x] for r,w in law.items()))
                 for i in range(4) for x in CORE)
    lower = lower_bound(max(t_value(g)-losses, 0), [denominator(g,g2,p) for p in PAIRINGS])
    actual = sum(w*moments(r)[1] for r,w in law.items())
    assert lower <= float(actual) + 1e-15
    return total, lower


def main():
    strata = domain_law()
    law = defaultdict(F)
    for by_domain in strata.values():
        for r, w in by_domain.items():
            law[r] += w
    g, k = moments(frozenset())
    assert sum(law.values()) == 1
    for x, y in combinations(SITES,2):
        right1 = right2 = F(0)
        def survives(c):
            return prod(1-p for v, (_, p) in MARKS.items() if v in c)
        for mask,w in full_pair((1<<x)^(1<<y)).items():
            right1 += w * survives(cluster(mask,x))
        for mask,w in full_pair(0).items():
            c = cluster(mask,x)
            if y in c:
                right2 += w * survives(c)
        assert sum(w*moments(r)[0][x][y] for r,w in law.items()) == g[x][y]*right1
        assert sum(w*moments(r)[0][x][y]**2 for r,w in law.items()) == right2
    for r in law:
        gr, kr = moments(r)
        assert kr <= k
        squared = [[z*z for z in row] for row in gr]
        assert lower_bound(t_value(gr),[denominator(gr,squared,p) for p in PAIRINGS]) <= float(kr)+1e-15
    _, coarse = conservative(law)
    stratified = sum(p*q for p,q in (conservative(v) for v in strata.values()))
    assert coarse <= stratified + 1e-15
    print(f"15 pair identities exact; 4 activation strata; coarse {coarse:.9g}, stratified {stratified:.9g}")


if __name__ == "__main__":
    main()
