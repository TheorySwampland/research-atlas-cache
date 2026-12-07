"""Exact support sums for the two bare source components, at rational exp(J)."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import prod


def parity_weights(edges, ratio):
    u, v = ratio
    states = (2*u*v, (u-v)**2, u*u-v*v)
    weights = defaultdict(lambda: defaultdict(int))
    for labels in product(range(3), repeat=len(edges)):
        boundary = support = 0
        for i, ((a, b), state) in enumerate(zip(edges, labels)):
            if state:
                support |= 1 << i
            if state == 2:
                boundary ^= (1 << a) | (1 << b)
        weights[boundary][support] += prod(states[s] for s in labels)
    return weights


def root(edges, start, support):
    reached = 1 << start
    while True:
        earlier = reached
        for i, (a, b) in enumerate(edges):
            vertices = (1 << a) | (1 << b)
            if support & (1 << i) and reached & vertices:
                reached |= vertices
        if reached == earlier:
            return reached


def corridor_probability(edges, a_set, b_set, rho):
    if a_set & b_set:
        return Fraction(1)
    start = (a_set & -a_set).bit_length() - 1
    sure = 0
    rates = {}
    for i, (v, w) in enumerate(edges):
        e = (1 << v) | (1 << w)
        if e & a_set == e or e & b_set == e:
            sure |= 1 << i
        elif e & a_set and e & b_set:
            continue
        elif e & (a_set | b_set):
            rates[i] = rho
        else:
            rates[i] = 2*rho-rho*rho
    result = Fraction()
    for bits in product((0, 1), repeat=len(rates)):
        support = sure
        prob = Fraction(1)
        for (i, rate), active in zip(rates.items(), bits):
            if active:
                support |= 1 << i
            prob *= rate if active else 1-rate
        if root(edges, start, support) & b_set:
            result += prob
    return result


def check(edges, marks, ratio, tree=False):
    weights = parity_weights(edges, ratio)
    vacuum = weights[0]
    z0 = sum(vacuum.values())
    points = range(1 + max(max(e) for e in edges))
    rho = Fraction((ratio[0]-ratio[1])**2, sum(x*x for x in ratio))

    def source(a, b):
        return weights[(1 << a) ^ (1 << b)]

    def group(a, b):
        reports = defaultdict(lambda: [0, [0]*len(points)])
        for S, w in source(a, b).items():
            A = root(edges, a, S)
            reports[A][0] += w
            for vac, w0 in vacuum.items():
                aug = root(edges, a, S | vac)
                for y in points:
                    if aug >> y & 1:
                        reports[A][1][y] += w*w0
        for y in points:
            total = sum(v[1][y] for v in reports.values())
            assert total == sum(source(a, y).values())*sum(source(b, y).values())
        return reports

    a, b, c, d = marks
    red = group(a, b)
    blue = group(c, d)
    connected = defaultdict(int)
    for s, ws in source(a, b).items():
        A = root(edges, a, s)
        for t, wt in source(c, d).items():
            if root(edges, a, s | t) & (1 << c):
                connected[A,root(edges,c,t)] += ws*wt
    returned = Fraction()
    indirect = 0
    strict = 0
    candidates = list(points)[-2:]
    for A, (wa, hA) in red.items():
        for B, (wb, hB) in blue.items():
            c_ab = Fraction(connected[A,B], wa*wb)
            bern = corridor_probability(edges, A, B, rho)
            assert bern <= c_ab
            if tree:
                assert bern == c_ab
            strict += bern < c_ab
            if c_ab and not (A & B):
                indirect += 1
            palm = sum(hA[y]*hB[y] for y in candidates)
            mean = Fraction(palm, wa*wb*z0*z0)
            assert mean > 0
            returned += Fraction(palm, z0**4)*c_ab/mean
    # Spin-moment expression for -U4, normalized by the vacuum partition sum.
    pair = lambda x, y: Fraction(sum(source(x, y).values()), z0)
    moment4 = Fraction(sum(weights[sum(1 << x for x in marks)].values()), z0)
    deficit = pair(a,b)*pair(c,d) + pair(a,c)*pair(b,d) + pair(a,d)*pair(b,c) - moment4
    assert 2*returned == deficit
    assert indirect > 0
    print(f'{len(edges)} edges, {len(red)*len(blue)} reports, {indirect} indirect, '
          f'{strict} strict Bernoulli bounds, exact -U4 = {deficit}')


if __name__ == '__main__':
    base = [(0,1),(1,4),(4,5),(5,2),(2,3)]
    check(base, (0,1,2,3), (3,2), tree=True)
    check(base + [(4,6),(5,6)], (0,1,2,3), (3,2))
