"""Exact enumeration of paired source parities and exterior spin ports."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod

# Two terminal dimers, coupled to a square with a diagonal.
EDGES = [(0, 1), (2, 3), (0, 4), (1, 5), (2, 6), (3, 7),
         (4, 5), (5, 6), (6, 7), (7, 4), (4, 6)]
MARKS = (0, 1, 2, 3)
N = 8


def components(mask):
    label = list(range(N))
    for i, (u, v) in enumerate(EDGES):
        if mask & (1 << i):
            old, new = label[v], label[u]
            label = [new if x == old else x for x in label]
    return [tuple(i for i in range(N) if label[i] == j) for j in set(label)]


def report(mask):
    return tuple(sorted(c for c in components(mask) if set(c).intersection(MARKS)))


def port_ratio(parts, weights, factor=F(1)):
    a, b = parts
    outside = sorted(set(range(N)).difference(a, b))
    exterior_spins = list(product((-1, 1), repeat=len(outside)))
    partition = mixed = F(0)
    for s, t in product((-1, 1), repeat=2):
        for red in exterior_spins:
            for blue in exterior_spins:
                r, u = dict(zip(outside, red)), dict(zip(outside, blue))
                overlap = {x: r[x]*u[x] for x in outside}
                overlap.update({x: s for x in a})
                overlap.update({x: t for x in b})
                mass = F(1)
                for (x, y), edge in zip(EDGES, weights):
                    if x in r and y in r:
                        mass *= (1+edge*r[x]*r[y]) * (1+edge*u[x]*u[y])
                    elif not ((x in a and y in a) or (x in b and y in b)):
                        mass *= 1+factor*edge**2*overlap[x]*overlap[y]
                partition += mass
                mixed += s*t*mass
    return mixed / partition


def check(weights):
    by_boundary = defaultdict(list)
    for mask in range(1 << len(EDGES)):
        boundary = 0
        weight = F(1)
        for i, (x, y) in enumerate(EDGES):
            if mask & (1 << i):
                boundary ^= (1 << x) ^ (1 << y)
                weight *= weights[i]
        by_boundary[boundary].append((mask, weight))
    sectors = defaultdict(lambda: [F(0), F(0)])
    for partner in MARKS[1:]:
        source = 1 | (1 << partner)
        for red, wr in by_boundary[source]:
            for blue, wb in by_boundary[15 ^ source]:
                parts = report(red ^ blue)
                if len(parts) == 2:
                    across = int(not any(0 in c and partner in c for c in parts))
                    sectors[parts][across] += wr*wb
    for parts, (within, across) in sectors.items():
        assert across == 2*within*port_ratio(parts, weights)
    within, across = sectors[((0, 1), (2, 3))]
    return len(sectors), across/(2*within)


def linear_response(parts, weights):
    a, b = map(set, parts)
    outside = sorted(set(range(N)).difference(a, b))
    charges_a = defaultdict(F)
    charges_b = defaultdict(F)
    interior = []
    for (x, y), edge in zip(EDGES, weights):
        if x in outside and y in outside:
            interior.append((x, y, edge))
        elif x in outside or y in outside:
            end, port = (x, y) if x in outside else (y, x)
            charges = charges_a if port in a else charges_b
            charges[end] += edge**2
    sums = defaultdict(F)
    total = F(0)
    for signs in product((-1, 1), repeat=len(outside)):
        spin = dict(zip(outside, signs))
        mass = prod(1+u*spin[x]*spin[y] for x, y, u in interior)
        total += mass
        for x in charges_a:
            for y in charges_b:
                sums[x, y] += mass*spin[x]*spin[y]
    return sum(ax*by*(sums[x, y]/total)**2 for x, ax in charges_a.items()
               for y, by in charges_b.items())


if __name__ == '__main__':
    print('case\tsplit component reports\tdimer port two-point')
    cases = {'uniform': [F(1, 3)]*len(EDGES),
             'nonuniform': [F(1+(i % 2), 4+(i % 3)) for i in range(len(EDGES))]}
    for name, weights in cases.items():
        count, result = check(weights)
        print(name, count, result, sep='\t')
    # Scale each boundary tanh(j) by eps. For two bonds at each port the
    # odd/odd numerator is exactly quadratic; the denominator has degrees 0,2,4.
    parts = ((0, 1), (2, 3))
    print('case\tboundary tanh scale\tquadratic coefficient\trelative error / scale^2')
    for name, weights in cases.items():
        coefficient = linear_response(parts, weights)
        def relative(scale):
            response = port_ratio(parts, weights, scale)
            return (1-response/(scale**2*coefficient))/scale**2
        first, second = relative(F(1, 4)), relative(F(1, 16))
        assert 0 < first < 1 and 0 < second < 1 and abs(first-second) < F(1, 100)
        for scale, error in ((F(1, 4), first), (F(1, 16), second)):
            print(name, scale, coefficient, f'{float(error):.9f}', sep='\t')
