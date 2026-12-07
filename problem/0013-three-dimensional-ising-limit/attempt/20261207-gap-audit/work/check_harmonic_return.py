"""Finite-volume exact checks of the Palm count and randomized-site comparison."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import prod


def main():
    sites = range(4)
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (1, 3)]
    exp_couplings = [Q(3, 2), Q(5, 4), Q(4, 3), Q(7, 5), Q(2)]
    full = (1 << len(edges)) - 1

    def pair(a, b):
        return (1 << a) ^ (1 << b)

    @lru_cache(None)
    def partition(support, marks):
        return sum(prod(spin[i] for i in sites if marks & (1 << i))
                   * prod(exp_couplings[k] ** (spin[a]*spin[b])
                          for k, (a, b) in enumerate(edges) if support & (1 << k))
                   for spin in product((-1, 1), repeat=4)) / Q(16)

    norm = partition(full, 0)

    @lru_cache(None)
    def root(mask, u):
        reached = 1 << u
        while True:
            previous = reached
            for k, (a, b) in enumerate(edges):
                both = (1 << a) | (1 << b)
                if mask & (1 << k) and reached & both:
                    reached |= both
            if previous == reached:
                return reached

    @lru_cache(None)
    def component_weights(u, red, blue):
        mass = [partition(s, red) * partition(s, blue) / norm**2 for s in range(full+1)]
        for k in range(len(edges)):
            for s in range(full+1):
                if s & (1 << k):
                    mass[s] -= mass[s ^ (1 << k)]
        sizes = [Q(0)]*16
        for s, w in enumerate(mass):
            sizes[root(s, u)] += w
        return sizes

    def intersect(r, b):
        mass = [Q(0)]*16
        for i, p in enumerate(r):
            if p:
                for j, q in enumerate(b):
                    mass[i & j] += p*q
        return mass

    @lru_cache(None)
    def avoid_distribution(u, s1, s2, s3, s4):
        red = component_weights(u, s1, s2)
        blue = component_weights(u, s3, s4)
        mass = intersect(red, blue)
        total = sum(mass)
        avoidance = tuple(sum(w for mask, w in enumerate(mass) if not mask & test)/total
                          for test in range(16))
        reciprocal = sum(w/Q(mask.bit_count()) for mask, w in enumerate(mass) if w)
        return avoidance, reciprocal

    # All 4^4 named endpoint tuples, including repeats; all 16 site masks at every root.
    for a, b, c, d in product(sites, repeat=4):
        ab, cd = pair(a, b), pair(c, d)
        ordinary = intersect(component_weights(a, ab, 0), component_weights(c, cd, 0))
        g = lambda u, v: partition(full, pair(u, v))/norm
        deficit = (g(a,b)*g(c,d) + g(a,c)*g(b,d) + g(a,d)*g(b,c)
                   - partition(full, ab ^ cd)/norm)
        assert Q(0) <= deficit <= 2*sum(ordinary[1:])
        palm = Q(0)
        for x in sites:
            marked = tuple(pair(x, terminal) for terminal in (a, b, c, d))
            avoid, reciprocal = avoid_distribution(x, *marked)
            proxy, _ = avoid_distribution(x, marked[0], 0, marked[2], 0)
            assert all(atom <= comparison for atom, comparison in zip(avoid, proxy))
            palm += reciprocal
        assert palm == sum(ordinary[1:])

    print("256 endpoint tuples; 1,024 rooted Palm laws and 16,384 site-avoidance inequalities verified exactly.")


if __name__ == "__main__":
    main()
