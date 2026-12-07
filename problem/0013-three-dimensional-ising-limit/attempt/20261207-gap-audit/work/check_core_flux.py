"""Exact support and spin checks of mixed-domain first-entry probabilities."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import prod

EDGES = ((0, 1), (1, 2), (0, 2), (1, 3), (2, 3), (2, 4), (3, 4))
EXP_J = tuple(Q(a, b) for a, b in ((3, 2), (7, 5), (6, 5), (4, 3),
                                      (5, 4), (8, 7), (9, 7)))
ALL = (1 << len(EDGES)) - 1
SITES = range(5)


@lru_cache(None)
def partition(allowed, boundary=0):
    total = Q()
    for spin in product((-1, 1), repeat=5):
        sources = prod(spin[x] for x in SITES if boundary & (1 << x))
        edge_weight = prod(EXP_J[i] ** (spin[a] * spin[b])
                           for i, (a, b) in enumerate(EDGES) if allowed & (1 << i))
        total += sources * edge_weight
    return total / 32


def corr(allowed, y, z):
    return partition(allowed, (1 << y) ^ (1 << z)) / partition(allowed)


@lru_cache(None)
def law(allowed):
    # Inclusion-exclusion gives exact probabilities of all occupied-edge sets.
    mass = [partition(mask) if mask & ~allowed == 0 else Q() for mask in range(ALL + 1)]
    for i in range(len(EDGES)):
        for mask in range(ALL + 1):
            if mask & (1 << i):
                mass[mask] -= mass[mask ^ (1 << i)]
    return [(mask, m / partition(allowed)) for mask, m in enumerate(mass)
            if mask & ~allowed == 0 and m]


@lru_cache(None)
def component(mask, seed):
    reached = {seed}
    while True:
        old_size = len(reached)
        for i, (a, b) in enumerate(EDGES):
            if mask & (1 << i) and (a in reached or b in reached):
                reached.update((a, b))
        if len(reached) == old_size:
            return frozenset(reached)


def check(interior):
    inside = set(interior)
    exterior = set(SITES) - inside
    remaining = sum(1 << i for i, (a, b) in enumerate(EDGES)
                    if a in exterior and b in exterior)
    queries = 0
    for y in sorted(exterior):
        total_flux = Q()
        hit = sum(p * q for n, p in law(ALL) for m, q in law(remaining)
                  if component(n | m, y) & inside)
        for z in exterior:
            ports = sum(1 << i for i, (a, b) in enumerate(EDGES)
                        if (a == z and b in inside) or (b == z and a in inside))
            subset = ports
            while subset:
                actual = sum(p * q for n, p in law(ALL) for m, q in law(remaining)
                             if n & subset and z in component((m | n) & remaining, y))
                remaining_full = ALL ^ subset
                flux = corr(remaining, y, z) * (
                    corr(ALL, y, z) - partition(remaining_full) / partition(ALL)
                    * corr(remaining_full, y, z))
                assert flux == actual
                if subset == ports:
                    total_flux += flux
                if subset.bit_count() == 1:
                    i = subset.bit_length() - 1
                    a, b = EDGES[i]
                    w = b if a == z else a
                    t = EXP_J[i]
                    sinh, cosh = (t - 1 / t) / 2, (t + 1 / t) / 2
                    assert flux == corr(remaining, y, z) * (
                        sinh * corr(ALL, y, w) - (cosh - 1) * corr(ALL, y, z))
                queries += 1
                subset = (subset - 1) & ports
        assert 0 < hit <= min(1, total_flux)
    return queries


if __name__ == "__main__":
    regions = ((3, 4), (0, 1), (0, 1, 3), (2,), (1, 2, 3, 4))
    count = sum(check(region) for region in regions)
    print(f"{len(regions)} regions, {count} exact grouped or single-edge flux comparisons")
