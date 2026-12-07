"""Test the exact pressure insertion on the four-site physical current reports."""
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement, product
from math import prod

from check_mixed_source import EDGES, F, positive_reports


@cache
def layer(keep):
    spins = list(product((-1, 1), repeat=len(F)))
    mass = [prod(q+a*s[u]*s[v] for u, v, a, q in EDGES if u in keep and v in keep)
            for s in spins]
    return spins, mass, sum(mass)


@cache
def pressure(keep, field, endpoints=None):
    spins, mass, total = layer(keep)
    out = 0
    for s, wt in zip(spins, mass):
        for t, ws in zip(spins, mass):
            sign = s[endpoints[0]]*t[endpoints[1]] if endpoints else 1
            out += sign * wt * ws * field**sum(s[i]*t[i] for i in keep)
    return out/total**2


def main():
    all_sites = tuple(range(len(F)))
    spins, mass, total = layer(all_sites)
    reports = positive_reports()
    print('exp(t)\tendpoint pairs\tC_t(0,2)/g(0,2)')
    for field in (Fraction(7, 6), Fraction(3, 2), Fraction(2, 1)):
        for a, p in combinations_with_replacement(all_sites, 2):
            g = Fraction(sum(w*s[a]*s[p] for s, w in zip(spins, mass)), total)
            source = (1 << a) ^ (1 << p)
            sums = reports[source, 0]
            raw = 0
            for graph, w in sums.items():
                keep = tuple(i for i in all_sites if graph[i] != graph[a])
                size = len(F)-len(keep)
                sinh = (field**size-field**(-size))/2
                raw += w*sinh*pressure(keep, field)
            lhs = pressure(all_sites, field, (a, p))/(g*pressure(all_sites, field))
            rhs = raw/(sum(sums.values())*pressure(all_sites, field))
            assert lhs == rhs
            if (a, p) == (0, 2):
                sample = lhs
        print(field, 10, sample, sep='\t')


if __name__ == '__main__':
    main()
