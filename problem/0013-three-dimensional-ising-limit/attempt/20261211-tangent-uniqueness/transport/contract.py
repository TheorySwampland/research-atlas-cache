"""Exact finite check of conditional contraction and two transport bounds.

Run with uv run --with networkx python -B transport/contract.py.
Weights are arbitrary precision rational numbers.  A cost is a number of
flipped slots, with one slot per matched pair.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from math import prod, lcm

import networkx as nx


def normalize(mu):
    size = sum(mu.values())
    return {s: w / size for s, w in mu.items() if w}


def layer(coupling, fields, sign):
    """A chain with e^(2J) and e^(2h) as positive rational inputs."""
    rows = {}
    for s in product((0, 1), repeat=len(fields)):
        edges = prod(x for x, i, j in zip(coupling, s, s[1:]) if i == j)
        tilt = prod(x for x, i in zip(fields, s) if 2 * i - 1 == sign)
        rows[s] = Q(edges * tilt)
    return normalize(rows)


def prior(x, y, sign):
    a, b = layer(*x, sign), layer(*y, sign)
    return {tuple(zip(i, j)): r * s for i, r in a.items() for j, s in b.items()}


def push(mu, key):
    out = defaultdict(Q)
    for s, w in mu.items():
        out[key(s)] += w
    return dict(out)


def optimal(lo, hi, diff=False):
    """Ordered maximum, or the W1 lower bound on unmatched slots."""
    g = nx.DiGraph()
    unit = lcm(*(w.denominator for mu in (lo, hi) for w in mu.values()))
    for i, s in enumerate((lo, hi)):
        for a, w in s.items():
            g.add_node((i, a), demand=int((2 * i - 1) * unit * w))
    for a in lo:
        for b in hi:
            if diff:
                cost = sum(abs(i - j) for i, j in zip(a, b))
            elif all(i <= k and j <= l for (i, j), (k, l) in zip(a, b)):
                cost = -sum((k - i) * (l - j) for (i, j), (k, l) in zip(a, b))
            else:
                continue
            g.add_edge((0, a), (1, b), weight=cost, capacity=unit)
    return Q(nx.min_cost_flow_cost(g), unit) * (1 if diff else -1)


def reports(lo, hi, i):
    p, q = (push(mu, lambda t: t[i]) for mu in (lo, hi))
    assert p.keys() == q.keys()
    d = {s: q[s] - p[s] for s in p}
    bottom, top = (0, 0), (1, 1)
    flow = {}
    for u in ((0, 1), (1, 0)):
        if d.get(u, 0) > 0:
            flow[bottom, u] = d[u]
        if d.get(u, 0) < 0:
            flow[u, top] = -d[u]
    mass = -d.get(bottom, Q()) - sum(w for (s, t), w in flow.items() if s == bottom)
    assert mass >= 0
    a, b = (sum(s[j] * w for s, w in d.items()) for j in (0, 1))
    assert mass == min(a, b, d.get(top, 0), -d.get(bottom, 0))
    if mass:
        flow[bottom, top] = mass
    channels = [{s: w / -d[s], t: w / d[t]} for (s, t), w in flow.items()]
    channels += [{s: Q(1)} for s in p if d[s] == 0]
    assert all(sum(c.get(s, 0) for c in channels) == 1 for s in p)
    return channels, mass


def contract(lo, hi, order):
    if not order:
        return optimal(lo, hi)
    i = order[0]
    channels, mass = reports(lo, hi, i)
    total, single = Q(), Q()
    for channel in channels:
        sub = [{x: v * channel[x[i]] for x, v in mu.items() if x[i] in channel}
               for mu in (lo, hi)]
        prob, check = map(lambda x: sum(x.values()), sub)
        assert prob == check > 0
        if (0, 0) in channel and (1, 1) in channel:
            single += sum(w for x, w in sub[1].items() if x[i] == (1, 1))
            single -= sum(w for x, w in sub[0].items() if x[i] == (1, 1))
        total += prob * contract(*map(normalize, sub), order[1:])
    assert mass == single
    return total


def run(x, y):
    lo, hi = (prior(x, y, sign) for sign in (-1, 1))
    contrast = lambda s: tuple(a - b for a, b in s)
    w1 = optimal(push(lo, contrast), push(hi, contrast), True)
    changes = sum((hi[s] - lo[s]) * sum(a + b for a, b in s) for s in lo)
    bound = (changes - w1) / 2
    best = optimal(lo, hi)
    costs = [contract(lo, hi, order) for order in permutations(range(len(x[1])))]
    assert min(costs) >= 0 and max(costs) <= best == bound
    if x == y:
        assert min(costs) == best == bound
    print('contract min, max, ordered optimum, difference bound')
    print(min(costs), max(costs), best, bound)
    return min(costs), max(costs), best, bound


if __name__ == '__main__':
    run(((3, 2), (1, 2, 3)), ((3, 2), (1, 2, 3)))
    _, fixed, best, _ = run(((2, 3), (1, 2, 3)), ((3, 2), (1, 2, 3)))
    assert fixed < best
    run(((2, 3), (1, 2, 3)), ((5, 4), (3, 2, 1)))
