"""Exact counts for one marked thermal bridge and ordered strings of bridges on a cube."""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product
from math import prod


EDGES = tuple((v, v ^ bit) for v in range(8) for bit in (1, 2, 4) if v < v ^ bit)
SIZE = 1 << len(EDGES)
FULL = SIZE - 1
# tanh J = n/d. Using the same d per edge is unnecessary.
RATIOS = tuple((1 + i % 3, 5 + i % 2) for i in range(len(EDGES)))
HEAT = tuple(Q(n*d, d*d - n*n) for n, d in RATIOS)


def source(sites):
    value = 0
    for v in sites:
        value ^= 1 << v
    return value


def transform(values, factors):
    for i, factor in enumerate(factors):
        bit = 1 << i
        for start in range(0, SIZE, 2*bit):
            for low in range(start, start + bit):
                values[low + bit] += factor * values[low]


@cache
def graph(mask):
    ids = list(range(8))
    for i, (u, v) in enumerate(EDGES):
        if mask & (1 << i) and ids[u] != ids[v]:
            root, other = ids[u], ids[v]
            ids = [root if old == other else old for old in ids]
    return tuple(ids)


@cache
def sector(src):
    # Integer-scaled high-temperature partition of every allowed edge set.
    values = [0]*SIZE
    boundaries = [0]*SIZE
    weights = [1]*SIZE
    for mask in range(SIZE):
        if mask:
            bit = mask & -mask
            edge = bit.bit_length() - 1
            boundaries[mask] = boundaries[mask ^ bit] ^ source(EDGES[edge])
            weights[mask] = weights[mask ^ bit] * RATIOS[edge][0]
        if boundaries[mask] == src:
            values[mask] = weights[mask]
    transform(values, [d for n, d in RATIOS])
    return values


@cache
def outside_factor():
    outside = [1]*SIZE
    for missing in range(1, SIZE):
        bit = missing & -missing
        n, d = RATIOS[bit.bit_length() - 1]
        outside[FULL ^ missing] = outside[FULL ^ (missing ^ bit)] * (d*d - n*n)
    return outside


@cache
def support(first, second):
    # The mass with support inside A is proportional to Z_first(A) Z_second(A).
    # The common scaling contains all squared cosh factors and is source-independent.
    masses = [x*y*c for x, y, c in zip(sector(first), sector(second), outside_factor())]
    total = masses[-1]
    transform(masses, [-1]*len(EDGES))
    assert min(masses) >= 0 and sum(masses) == total
    return tuple((s, w) for s, w in enumerate(masses) if w)


def bridges(opened, a, b, bank):
    return sum(1 for e in bank if opened & (1 << e)
               and graph(opened ^ (1 << e))[a] != graph(opened ^ (1 << e))[b])


def split_weight(pairs):
    red = source(v for u in pairs[::2] for v in u)
    blue = source(v for u in pairs[1::2] for v in u)
    for opened, mass in support(red, blue):
        ids = graph(opened)
        if all(ids[u] == ids[v] for u, v in pairs) and len({ids[u] for u, v in pairs}) == len(pairs):
            yield opened, mass


def orders(a, b, edges):
    for order in permutations(edges):
        for reversals in product((False, True), repeat=len(order)):
            oriented = [EDGES[e][::-1] if reverse else EDGES[e] for e, reverse in zip(order, reversals)]
            left = [a] + [v for _, v in oriented]
            right = [u for u, _ in oriented] + [b]
            yield tuple(zip(left, right))


def check(a, b, bank):
    original = support(source((a, b)), 0)
    union = sum(w for s, w in original if bridges(s, a, b, bank))
    charged = Q(0)
    for e in bank:
        for pairs in orders(a, b, (e,)):
            (p, u), (v, q) = pairs
            for opened, mass in split_weight(pairs):
                count = 1 + bridges(opened, p, u, bank) + bridges(opened, v, q, bank)
                charged += HEAT[e] * mass / count
    assert charged == union
    for k in range(1, len(bank) + 1):
        for chosen in combinations(bank, k):
            actual = sum(w for s, w in original if bridges(s, a, b, chosen) == k)
            separated = sum(m for pairs in orders(a, b, chosen) for s, m in split_weight(pairs))
            assert actual == prod(HEAT[e] for e in chosen) * separated
    return bool(union)



def old_gate_weights(a, b, gates):
    weights = [0]*(1 << len(gates))
    preferred = [old for old, new, transverse in gates]
    order = preferred + [e for e in range(len(EDGES)) if e not in preferred]
    for mask in range(SIZE):
        if source(v for i, edge in enumerate(EDGES) if mask & (1 << i) for v in edge) != source((a, b)):
            continue
        tip = a
        retired = walked = 0
        while True:
            chosen = next((e for e in order if tip in EDGES[e] and not retired & (1 << e)), None)
            if chosen is None:
                break
            bit = 1 << chosen
            retired |= bit
            if mask & bit:
                walked |= bit
                u, v = EDGES[chosen]
                tip = u ^ v ^ tip
        assert tip == b
        good = sum(1 << i for i, (old, new, transverse) in enumerate(gates)
                   if walked & (1 << old) and not retired & (1 << new))
        weights[good] += prod(n if mask & (1 << i) else d for i, (n, d) in enumerate(RATIOS))
    return weights


def check_four_point(along, across, vertical):
    index = {e: i for i, e in enumerate(EDGES)}
    gates = []
    for height in (0, vertical):
        old = index[(height, height + along)]
        new = index[(height + across, height + across + along)]
        transverse = (index[(height, height + across)],
                      index[(height + along, height + along + across)])
        gates.append((old, new, transverse))
    a, b, c, d = 0, vertical, across, across + vertical
    old = old_gate_weights(a, b, gates)
    new = [0]*4
    for opened, mass in support(source((c, d)), 0):
        piv = sum(1 << i for i, (_, e, _) in enumerate(gates) if bridges(opened, c, d, (e,)))
        new[piv] += mass
    assert old[-1] and new[-1]
    fail = [prod(1 - Q(*RATIOS[e])**2 for e in across_edges) for _, _, across_edges in gates]
    price = sum(Q(ow*nw, sum(old)*sum(new)) *
                (1 - prod(f for i, f in enumerate(fail) if good & piv & (1 << i)))
                for good, ow in enumerate(old) for piv, nw in enumerate(new))
    pairs = support(source((a, b)), source((c, d)))
    physical = Q(sum(w for s, w in pairs if graph(s)[a] == graph(s)[c]), sum(w for s, w in pairs))
    ev = sector(0)[FULL]
    def moment(*labels):
        return Q(sector(source(labels))[FULL], ev)
    wick = moment(a, b)*moment(c, d) + moment(a, c)*moment(b, d) + moment(a, d)*moment(b, c)
    assert physical == (wick - moment(a, b, c, d))/(2*moment(a, b)*moment(c, d))
    assert 0 < price <= physical


if __name__ == "__main__":
    cases = 0
    for a, b in ((0, 7), (1, 6), (2, 5), (3, 4)):
        candidates = [e for e, edge in enumerate(EDGES) if a not in edge and b not in edge]
        for bank in combinations(candidates, 3):
            if len({v for e in bank for v in EDGES[e]}) == 6:
                assert check(a, b, bank)
                cases += 1
    for orientation in permutations((1, 2, 4)):
        check_four_point(*orientation)
    print(f"Verified {cases} three-gate banks on an inhomogeneous cube, "
          f"{7*cases} exact simultaneous-bridge masses, {cases} reciprocal charges, "
          "and six two-plaquette prices against the original spin cumulant.")
