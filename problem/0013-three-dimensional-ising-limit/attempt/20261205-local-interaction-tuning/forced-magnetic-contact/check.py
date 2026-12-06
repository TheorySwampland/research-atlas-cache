# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Finite spin sums, exact parity and sprinkling checks, and a planar two-source identity."""

from fractions import Fraction as F
from itertools import product
from cmath import phase, exp
from math import prod
import numpy as np


def spin_measure(n, edges):
    states = list(product((-1, 1), repeat=n))
    weights = [prod(1 + x * spins[u] * spins[v] for u, v, x in edges) for spins in states]
    normalizer = sum(weights)

    def moment(*vertices):
        return sum(w * prod(s[j] for j in vertices) for s, w in zip(states, weights)) / normalizer

    return moment


def parity_law(edges, sources):
    wanted = sum(1 << u for u in sources)
    weights = []
    for mask in range(1 << len(edges)):
        boundary, weight = 0, F(1)
        for j, (u, v, x) in enumerate(edges):
            if mask & (1 << j):
                boundary ^= (1 << u) | (1 << v)
                weight *= x
        if boundary == wanted:
            weights.append((mask, weight))
    total = sum(w for _, w in weights)
    return [(m, w / total) for m, w in weights]


def component(n, edges, mask, start):
    adjacent = [[] for _ in range(n)]
    for j, (u, v, _) in enumerate(edges):
        if mask & (1 << j):
            adjacent[u].append(v)
            adjacent[v].append(u)
    seen = {start}
    todo = [start]
    while todo:
        for v in adjacent[todo.pop()]:
            if v not in seen:
                seen.add(v)
                todo.append(v)
    return seen


def three_probabilities(n, edges, mask):
    a = component(n, edges, mask, 0)
    if 1 in a:
        return F(1), F(1), F(1)
    b = component(n, edges, mask, 1)
    bridges = [x for u, v, x in edges if (u in a and v in b) or (u in b and v in a)]
    one = 1 - prod(1 - x * x for x in bridges)
    absent = [j for j in range(len(edges)) if not (mask & (1 << j))]
    full = F(0)
    for opened in product((False, True), repeat=len(absent)):
        augmented, weight = mask, F(1)
        for j, add in zip(absent, opened):
            p = edges[j][2] ** 2
            if add:
                augmented |= 1 << j
            weight *= p if add else 1 - p
        if 1 in component(n, edges, augmented, 0):
            full += weight
    return F(0), one, full


def check_currents(name, n, edges, expected=None):
    moment = spin_measure(n, edges)
    c13, c24 = moment(0, 2), moment(1, 3)
    deficit = c13 * c24 + moment(0, 1) * moment(2, 3) + moment(0, 3) * moment(1, 2) - moment(0, 1, 2, 3)
    law_a, law_b = parity_law(edges, (0, 2)), parity_law(edges, (1, 3))
    totals = [F(0)] * 3
    cache = {}
    for a, wa in law_a:
        for b, wb in law_b:
            both = a | b
            if both not in cache:
                cache[both] = three_probabilities(n, edges, both)
            for j, p in enumerate(cache[both]):
                totals[j] += wa * wb * p
    assert 0 <= totals[0] <= totals[1] <= totals[2] <= 1
    assert 2 * c13 * c24 * totals[2] == deficit
    if expected is not None:
        assert tuple(totals) == expected
    # Check the disjoint-component load bound for every ordered pair of sites.
    loads = [[F(0) for _ in range(n)] for _ in range(n)]
    for a, wa in law_a:
        for b, wb in law_b:
            ca = component(n, edges, a | b, 0)
            if 1 in ca:
                continue
            cb = component(n, edges, a | b, 1)
            for u in ca:
                for v in cb:
                    loads[u][v] += wa * wb
    for u in range(n):
        for v in range(n):
            assert c13 * c24 * loads[u][v] <= moment(0, u) * moment(2, u) * moment(1, v) * moment(3, v)
    print(f"{name}: parity, one edge, full = {', '.join(map(str, totals))}")


def check_fans():
    # A-B runs along the exterior below the two fans and the triangulated rectangle.
    points = {0: -1+1j, 1: -.75+2j, 2: .75+2j, 3: 1+1j, 4: -2+0j, 5: 2+0j}
    edges = [(0, 1, F(1, 4)), (1, 2, F(2, 9)), (2, 3, F(1, 6)),
             (3, 0, F(1, 5)), (0, 2, F(2, 7))]
    a = [F(1, 3), F(2, 5), 0, 0]
    b = [0, 0, F(3, 8), F(1, 2)]
    moment = spin_measure(4, edges)
    direct = sum(a[u] * b[v] * moment(u, v) for u in range(4) for v in range(4))

    def turn(i, j, k):
        return exp(.5j * phase((points[k] - points[j]) / (points[j] - points[i])))

    directed = [(i, j, float(x)) for u, v, x in edges for i, j in ((u, v), (v, u))]
    size = len(directed)
    transition = np.zeros((size, size), complex)
    start = np.zeros(size, complex)
    end = np.zeros(size, complex)
    for e, (u, v, x) in enumerate(directed):
        for f, (w, z, y) in enumerate(directed):
            if v == w and u != z:
                transition[e, f] = (x * y) ** .5 * turn(u, v, z)
        if b[u]:
            start[e] = float(b[u]) * x ** .5 * turn(4, 5, u) * turn(5, u, v)
        if a[v]:
            end[e] = float(a[v]) * x ** .5 * turn(u, v, 4) * turn(v, 4, 5)
    by_walks = sum(x*y for x,y in zip(a,b)) - (start @ np.linalg.solve(np.eye(size) - transition, end)).real
    assert abs(float(direct) - by_walks) < 1e-12
    print(f"planar fans: exact {direct}, resolvent {by_walks:.12g}")


def check_quadratic_readout():
    # Enumerate nondegenerate microscopic spins. Tilt their marginal and change the
    # readout conditional law independently, then compare with the original stencil.
    states = np.array(list(product((-1., 1.), repeat=4)))
    weights = np.exp(.18 * (states[:, 0] * states[:, 1] + states[:, 1] * states[:, 2]
                            + states[:, 2] * states[:, 3] + states[:, 3] * states[:, 0]))
    s, t = .8, .9
    def stencil(mixture, means, precision):
        logs = []
        for eps in states:
            offsets = t * eps - means
            powers = -.5 * np.einsum("ni,ij,nj->n", offsets, precision, offsets)
            logs.append(np.log(mixture @ np.exp(powers)) * np.prod(eps))
        return sum(logs) / 16  # All omitted density normalizers cancel.
    original = stencil(weights, states, np.eye(4) / s**2)
    for k in (.09, .20, .28):
        precision = np.eye(4) / s**2 - k * np.ones((4, 4))
        kappa = k / (1 - 4 * s**2 * k)
        spin_weights = weights * np.exp(.5 * kappa * states.sum(axis=1)**2)
        means = np.linalg.solve(precision, states.T / s**2).T
        assert abs(stencil(spin_weights, means, precision) - original) < 2e-12
    assert abs(original) > 1e-5
    print(f"quadratic readout: four-corner coefficient {original:.12g} at every checked coupling")


if __name__ == "__main__":
    leaves = [(0, 4, F(1, 4)), (2, 4, F(1, 3)), (1, 5, F(2, 9)), (3, 5, F(1, 5))]
    check_currents("one bridge", 6, leaves + [(4, 5, F(1, 4))], (0, F(1, 16), F(1, 16)))
    check_currents("two bridges in series", 7, leaves + [(4, 6, F(1, 4)), (6, 5, F(1, 3))],
                   (0, 0, F(1, 144)))
    square = [(0, 1, F(1, 5)), (1, 2, F(1, 3)), (2, 3, F(1, 4)), (3, 0, F(2, 9))]
    check_currents("alternating square", 4, square, (1, 1, 1))
    check_currents("two diagonals", 4, square + [(0, 2, F(1, 6)), (1, 3, F(1, 5))])
    check_fans()
    check_quadratic_readout()
