"""Exact rational two-current test with every magnetic endpoint multiplicity."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, factorial, prod

# (endpoints, numerator and denominator of tanh J)
EDGES = [(0, 1, 1, 3), (1, 2, 2, 5), (2, 3, 1, 2), (3, 0, 1, 4)]
F = (1, 2, 1, 3)


def positive_reports():
    out = defaultdict(Counter)
    for states in product(range(5), repeat=len(EDGES)):
        graph = list(range(len(F)))
        red = blue = 0
        weight = 1
        for state, (u, v, a, h) in zip(states, EDGES):
            # combined closed; occupied even/even; odd/even; even/odd; odd/odd
            weight *= (h*h-a*a, a*a, a*h, a*h, a*a)[state]
            switch = (1 << u) | (1 << v)
            if state in (2, 4):
                red ^= switch
            if state in (3, 4):
                blue ^= switch
            if state:
                old, new = graph[v], graph[u]
                graph = [new if t == old else t for t in graph]
        out[red, blue][tuple(graph)] += weight
    return out


@cache
def marks(n):
    out = []
    for i in range(n+1):
        for j in range(n-i+1):
            for k in range(n-i-j+1):
                ns = (i, j, k, n-i-j-k)
                source = sum((v % 2) << t for t, v in enumerate(ns))
                mass = factorial(n) // prod(factorial(v) for v in ns)
                out.append((ns, source, mass * prod(f**v for f, v in zip(F, ns))))
    return out


def occupancy(graph, counts):
    bins = Counter()
    for block, n in zip(graph, counts):
        if n:
            bins[block] += n
    return bins


def direct_separated(p, q, reports):
    total = sep = 0
    for ns, red, redmass in marks(2*p):
        for ms, blue, bluemass in marks(2*q):
            for graph, flowmass in reports[red, blue].items():
                weight = redmass * bluemass * flowmass
                total += weight
                if occupancy(graph, ns).keys().isdisjoint(occupancy(graph, ms)):
                    sep += weight
    return Fraction(sep, total)


def monochromatic_slots(p, q, reports):
    k = p+q
    total = count = 0
    for ns, source, markmass in marks(2*k):
        for graph, flowmass in reports[source, 0].items():
            blocks = occupancy(graph, ns)
            ways = [1] + [0]*k
            for n in blocks.values():
                assert n % 2 == 0
                j = n//2
                for i in range(k, j-1, -1):
                    ways[i] += ways[i-j]
            total += flowmass * markmass
            count += flowmass * markmass * ways[p]
    return Fraction(count, total * comb(k, p))


def spin_moment(order):
    total = moment = 0
    for s in product((-1, 1), repeat=len(F)):
        weight = prod(h+a*s[u]*s[v] for u, v, a, h in EDGES)
        total += weight
        moment += weight * sum(f*t for f, t in zip(F, s))**order
    return Fraction(moment, total)


def no_repeat(k):
    return spin_moment(2*k)/(prod(range(1, 2*k, 2))*spin_moment(2)**k)


def main():
    reports = positive_reports()
    b = 1-no_repeat(2)
    print('p\tq\tP(mixed)\tzero-set lower bound\tsqrt(b) lower bound')
    for p, q in ((1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 3)):
        no_mixed = direct_separated(p, q, reports)
        zero_sep = no_repeat(p+q)/(no_repeat(p)*no_repeat(q))
        h = monochromatic_slots(p, q, reports)
        assert no_mixed == zero_sep * h
        k = p+q
        unique = Fraction(p*q, k-1)*(no_repeat(k-1)-no_repeat(k))/(no_repeat(p)*no_repeat(q))
        assert 1-zero_sep <= 1-no_mixed <= 1-zero_sep + unique/2
        if p == q == 1:
            assert 1-no_mixed == 3*b/2
        lower = p*q*float(b)/((1+p*float(b)**0.5)*(1+q*float(b)**0.5))
        assert lower <= float(1-zero_sep)+1e-14
        print(p, q, 1-no_mixed, 1-zero_sep, f'{lower:.9f}', sep='\t')


if __name__ == '__main__':
    main()
