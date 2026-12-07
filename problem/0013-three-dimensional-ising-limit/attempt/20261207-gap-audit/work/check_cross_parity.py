"""Check crossed parity records against labelled-unit assignments on a finite graph."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import exp, log, tanh

edges = [(0, 4), (1, 4), (2, 4), (3, 4), (0, 2), (1, 3)]
nv = 5
inc = [(1 << u) ^ (1 << v) for u, v in edges]
red = [2, 1, 1, 2, 1, 0]    # odd-degree vertices 0,1
blue = [2, 1, 1, 2, 0, 1]   # odd-degree vertices 2,3


def assignments(multiplicity):
    units = [j for j, n in enumerate(multiplicity) for _ in range(n)]
    record = defaultdict(Counter)
    for colors in product((0, 1), repeat=len(units)):
        mask = boundary = 0
        for edge, flip in zip(units, colors):
            if flip:
                mask ^= 1 << edge
                boundary ^= inc[edge]
        record[boundary][mask] += 1
    return record


def sectors():
    r, b = assignments(red), assignments(blue)
    data = {}
    for x in [*range(nv), None]:
        rd = 1 ^ (1 << (x if x is not None else 1))
        bd = 4 ^ (1 << (x if x is not None else 3))
        record = Counter()
        for rm, nr in r[rd].items():
            for bm, nb in b[bd].items():
                record[rm ^ bm] += nr * nb
        data[x] = record
    return data


def span(queried):
    space = {0}
    for i, edge in enumerate(inc):
        if queried & (1 << i):
            cols = [edge ^ (edge << nv)] if red[i] and blue[i] else []
        else:
            cols = ([edge] if red[i] else []) + ([edge << nv] if blue[i] else [])
        for col in cols:
            space |= {old ^ col for old in space}
    return space


def check(counts, queried):
    space = span(queried)
    fibers = defaultdict(Counter)
    for x, sector in counts.items():
        for record, weight in sector.items():
            fibers[record & queried][x] += weight
    roots = [x for x in range(nv) if counts[x]]
    returnable = [x for x in roots if ((1 << x) ^ 2 ^ (((1 << x) ^ 8) << nv)) in space]
    paid = Fraction()
    for weights in fibers.values():
        assert len(set(weights.values())) == 1
        for x in weights.keys() - {None}:
            for y in roots:
                change = (1 << x) ^ (1 << y)
                assert (y in weights) == ((change ^ (change << nv)) in space)
            assert (None in weights) == (x in returnable)
            if None in weights:
                paid += Fraction(weights[x], len(weights) - 1)
    total = sum(sum(counts[x].values()) for x in roots)
    assert paid / total == Fraction(bool(returnable), len(roots))
    return len(fibers)


def check_occupancy():
    for t in (Fraction(1, 8), Fraction(9, 40), Fraction(23, 100)):
        for n, c in [(2, t/(1+t*t)), (4, t/(1+3*t*t))]:
            for k in range(n+1):
                h = t**k if k else 1-(1-t*t)**(n//2)
                rhs = c*((k*t**(k-1) if k else 0)+(n-k)*t**(k+1))
                assert h <= rhs
    mu = 4.73196
    t = tanh(.2293910295)
    s = 2*t/(1+t*t)
    p = .02
    bounds = (mu*exp(-p*log(p)-(1-p)*log(1-p))*s**(2-p),
              mu*(.89*s*s+.11*s), mu*.27*(4*t/(1+3*t*t)))
    assert all(q < 1 for q in bounds)
    return bounds


if __name__ == '__main__':
    def boundary(m):
        b = 0
        for v, n in zip(inc, m):
            if n % 2:
                b ^= v
        return b
    assert boundary(red) == 3 and boundary(blue) == 12
    values = sectors()
    print(sum(check(values, queried) for queried in range(1 << len(edges))),
          'fibers verified, including all 64 query sets')
    print('exponential bases:', *check_occupancy())
