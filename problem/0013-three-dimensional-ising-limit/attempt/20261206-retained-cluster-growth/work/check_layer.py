"""Exact finite-graph tests of the bundle law and the layer gain."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import prod


def partition(size, edges):
    labels = list(range(size))
    for u, v in edges:
        old, new = labels[v], labels[u]
        if old != new:
            labels = [new if label == old else label for label in labels]
    return labels


def included(edges, mask):
    return [(u, v) for i, (u, v, _) in enumerate(edges) if mask & (1 << i)]


def gain(labels, masses):
    total = sum(2 * masses[a] * masses[b]
                for a, b in combinations(range(len(masses)), 2) if labels[a] == labels[b])
    square_sum = sum(sum(w for w, label in zip(masses, labels) if label == k) ** 2
                     for k in set(labels))
    assert total == square_sum - sum(w * w for w in masses)
    return total


def pair_distances(size, edges):
    neighbors = [set() for _ in range(size)]
    for u, v in edges:
        neighbors[u].add(v)
        neighbors[v].add(u)
    return {(u, v) for u, v in combinations(range(size), 2)
            if v in neighbors[u] or neighbors[u] & neighbors[v]}


def exact_check(edges, masses, wiring):
    # q below names exp(2 beta); the FK cluster weight is 2 throughout.
    q = Fraction(3, 2)
    size = len(masses)
    odds = [q ** n - 1 for _, _, n in edges]
    lower = [v / (2 + v) for v in odds]
    upper = [v / (1 + v) for v in odds]
    order = sorted(range(len(edges)), key=lambda i: (
        masses[edges[i][0]] * masses[edges[i][1]] * lower[i], i), reverse=True)
    kept = set(order[:(3 * len(edges) + 3) // 4])
    keep_mask = sum(1 << i for i in kept)
    bare_labels = partition(size, wiring)
    states = range(1 << len(edges))
    weights = []
    for mask in states:
        wired = partition(size, wiring + included(edges, mask))
        weights.append(2 ** len(set(wired)) * prod(
            odds[i] for i in range(len(edges)) if mask & (1 << i)))

    for mask in states:
        for i, (a, b, _) in enumerate(edges):
            closed = mask & ~(1 << i)
            outside = partition(size, wiring + included(edges, closed))
            opened = closed | (1 << i)
            expected = upper[i] if outside[a] == outside[b] else lower[i]
            assert weights[opened] / (weights[opened] + weights[closed]) == expected

    # With a wiring that identifies discarded native connections, we still read
    # the retained clusters on separate labeled vertices.
    native = sum(w * gain(partition(size, included(edges, mask & keep_mask)), masses)
                 for mask, w in enumerate(weights)) / sum(weights)
    def independent_read(probabilities):
        mean = Fraction(0)
        short = Fraction(0)
        for mask in states:
            if mask & ~keep_mask:
                continue
            chance = prod(probabilities[i] if mask & (1 << i) else 1 - probabilities[i]
                          for i in kept)
            active = included(edges, mask)
            mean += chance * gain(partition(size, active), masses)
            short += chance * sum(2 * masses[u] * masses[v]
                                  for u, v in pair_distances(size, active))
        return mean, short

    total_floor, two_steps = independent_read(lower)
    enhanced = [upper[i] if bare_labels[u] == bare_labels[v] else lower[i]
                for i, (u, v, _) in enumerate(edges)]
    assert total_floor <= independent_read(enhanced)[0] <= native <= independent_read(upper)[0]
    by_pair = {tuple(sorted(edges[i][:2])): lower[i] for i in kept}
    def p(u, v):
        return by_pair.get(tuple(sorted((u, v))), Fraction(0))
    exact_short = Fraction(0)
    union_upper = Fraction(0)
    for u, v in combinations(range(size), 2):
        attempts = [p(u, h) * p(h, v) for h in range(size) if h not in (u, v)]
        chance = 1 - (1 - p(u, v)) * prod(1 - t for t in attempts)
        exact_short += 2 * masses[u] * masses[v] * chance
        union_upper += 2 * masses[u] * masses[v] * (p(u, v) + sum(attempts))
    direct = sum(2 * masses[edges[i][0]] * masses[edges[i][1]] * lower[i] for i in kept)
    assert direct <= exact_short == two_steps <= total_floor <= native
    assert union_upper >= exact_short

    # Applying the FK weights to the individual physical bonds induces
    # the same bundle weights as collapsing their parallel edges first.
    physical = [(u, v, 1) for u, v, n in edges for _ in range(n)]
    if len(physical) <= 11:
        collapsed = {mask: Fraction(0) for mask in states}
        for bm in range(1 << len(physical)):
            mask = start = 0
            for i, (_, _, n) in enumerate(edges):
                if (bm >> start) & ((1 << n) - 1):
                    mask |= 1 << i
                start += n
            roots = partition(size, wiring + included(physical, bm))
            collapsed[mask] += 2 ** len(set(roots)) * (q - 1) ** bm.bit_count()
        assert [collapsed[mask] for mask in states] == weights
    return total_floor, native


def independent_subsets(edges):
    for draws in product((False, True), repeat=len(edges)):
        opened = [(u, v) for take, (u, v, _) in zip(draws, edges) if take]
        weight = prod(p if take else 1 - p for take, (_, _, p) in zip(draws, edges))
        yield opened, weight


def check_terminal_contraction():
    terminals = (0, 1, 2)
    light = [(3, 4, Fraction(1, 3)), (4, 5, Fraction(2, 5))]
    other = [(0, 1, Fraction(1, 2)), (0, 3, Fraction(2, 3)), (0, 4, Fraction(1, 3)),
             (1, 4, Fraction(3, 4)), (1, 5, Fraction(1, 2)), (2, 3, Fraction(1, 5))]

    def terminal_partition(opened):
        labels = partition(6, opened)
        return tuple(labels[u] == labels[v] for u, v in combinations(terminals, 2))

    original = defaultdict(Fraction)
    for opened, weight in independent_subsets(light + other):
        original[terminal_partition(opened)] += weight

    contracted = defaultdict(Fraction)
    for light_open, light_weight in independent_subsets(light):
        labels = partition(6, light_open)
        all_closed = defaultdict(lambda: Fraction(1))
        for u, v, p in other:
            endpoints = tuple(sorted((labels[u], labels[v])))
            all_closed[endpoints] *= 1 - p
        grouped = [(u, v, 1 - p_closed) for (u, v), p_closed in all_closed.items()]
        for opened, weight in independent_subsets(grouped):
            contracted[terminal_partition(opened)] += light_weight * weight
    assert original == contracted and sum(original.values()) == 1


def main():
    edges = [(0, 3, 2), (0, 4, 1), (1, 3, 1), (1, 4, 2),
             (1, 5, 1), (2, 4, 1), (2, 5, 2)]
    masses = [7, 2, 5, 4, 3, 1]
    results = [exact_check(edges, masses, w) for w in ([], [(0, 1)], [(0, 1), (3, 4)])]
    assert results[0][1] < results[-1][1]

    # A light-light relay can carry the whole connection between heavy ends.
    path = [(0, 1), (1, 2), (2, 3)]
    a = [100, 2, 2, 100]
    assert gain(partition(4, path), a) - gain(partition(4, [path[0], path[2]]), a) == 2 * 102**2
    # With 7 candidate pairs, the budget used above is 6; check from all subsets.
    score = [masses[u] * masses[v] * (Fraction(3, 2)**n - 1) / (Fraction(3, 2)**n + 1)
             for u, v, n in edges]
    assert max(sum(s for s, take in zip(score, bits) if take)
               for bits in product((0, 1), repeat=7) if sum(bits) == 6) == sum(sorted(score)[1:])
    check_terminal_contraction()
    print("Verified three wirings, all 128 bundle states, and all 1024 physical-bond states per wiring.")
    print("Verified the joint partition law of three terminals before and after contracting light components.")
    print("Unwired independent floor and physical retained gain:", *map(str, results[0]))


if __name__ == "__main__":
    main()
