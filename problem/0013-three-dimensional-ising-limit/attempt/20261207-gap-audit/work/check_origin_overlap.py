"""Exact checks of two-mark deletion, grouping with integer reports, and ranking."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import comb, prod


def main():
    n = 4
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (1, 3)]
    coupling = [Fraction(3, 2), Fraction(5, 4), Fraction(4, 3), Fraction(7, 5), Fraction(2)]
    full = (1 << len(edges)) - 1

    @lru_cache(None)
    def partition(edge_mask, marks):
        total = Fraction(0)
        for spin in product((-1, 1), repeat=n):
            marked_spin = prod(spin[i] for i in range(n) if marks & (1 << i))
            weight = prod(coupling[i] ** (spin[a] * spin[b])
                          for i, (a, b) in enumerate(edges) if edge_mask & (1 << i))
            total += marked_spin * weight
        return total / 2**n

    def pair(a, b):
        return (1 << a) ^ (1 << b)

    norm = partition(full, 0)

    def g(a, b):
        return partition(full, pair(a, b)) / norm

    @lru_cache(None)
    def support_weights(sectors):
        # The total weight supported inside S, then the weight supported exactly on S.
        weights = [prod(partition(s, marks) / norm for marks in sectors) for s in range(full + 1)]
        for e in range(len(edges)):
            for s in range(full + 1):
                if s & (1 << e):
                    weights[s] -= weights[s ^ (1 << e)]
        assert min(weights) >= 0
        return weights

    @lru_cache(None)
    def cluster(s, u):
        reached = 1 << u
        while True:
            previous = reached
            for i, (a, b) in enumerate(edges):
                endpoints = (1 << a) | (1 << b)
                if s & (1 << i) and reached & endpoints:
                    reached |= endpoints
            if reached == previous:
                return reached

    @lru_cache(None)
    def encounter(a, b, x, y):
        weights = support_weights((pair(a, b), 0))
        return sum(w for s, w in enumerate(weights)
                   if cluster(s, a) & (1 << x) and cluster(s, a) & (1 << y))

    for a, b, x, y in product(range(n), repeat=4):
        value = encounter(a, b, x, y)
        sectors = (pair(a, x), pair(b, x))
        assert value == sum(w for s, w in enumerate(support_weights(sectors))
                            if cluster(s, x) & (1 << y))
        deleted_pair = deleted_single = Fraction(0)
        for s, w in enumerate(support_weights((0, 0))):
            removed = cluster(s, y)
            remaining = sum(1 << i for i, (u, v) in enumerate(edges)
                            if not (removed & ((1 << u) | (1 << v))))

            def depleted(i):
                if removed & ((1 << i) | (1 << x)):
                    return Fraction(0)
                return partition(remaining, pair(i, x)) / partition(remaining, 0)

            deleted_pair += w * depleted(a) * depleted(b)
            deleted_single += w * depleted(a)
        assert value == g(a, x) * g(b, x) - deleted_pair
        assert g(a, x) - deleted_single == g(a, y) * g(y, x)
        u, v = g(a, y)*g(b, x), g(a, x)*g(b, y)
        assert g(x, y) * max(u, v) <= value <= g(x, y) * (u + v)

    # Exact sums over all integer currents for the observation of occupied support.
    terminals = (0, 1, 2, 3)
    probabilities = [support_weights(tuple(pair(a, x) for a in terminals)) for x in range(n)]
    rank_sum = pair_sum = Fraction(0)
    total = sum(sum(row) for row in probabilities)
    for s in range(full + 1):
        order = sorted(range(n), key=lambda u: -probabilities[u][s])
        rank_sum += sum((i+1)*probabilities[u][s] for i, u in enumerate(order))
    for x, y in combinations(range(n), 2):
        overlap = sum(map(min, probabilities[x], probabilities[y]))
        pair_sum += overlap
        for i, j, k, l in [(0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)]:
            assert overlap >= encounter(i, j, x, y) * encounter(k, l, x, y)
        assert overlap**2 >= sum(probabilities[x]) * sum(probabilities[y]) * g(x, y)**4
    assert rank_sum == total + pair_sum

    # Pointwise check with full integers and four colors. A unit on each edge
    # has an individual label. Keep three parity colors; M determines the fourth.
    @lru_cache(None)
    def unit_counts(report, colors):
        if not any(report):
            return {(0,) * (colors-1): 1}
        edge = next(i for i, count in enumerate(report) if count)
        previous = list(report)
        previous[edge] -= 1
        counts = {}
        edge_parity = pair(*edges[edge])
        for signature, count in unit_counts(tuple(previous), colors).items():
            for color in range(colors):
                updated = list(signature)
                if color < colors - 1:
                    updated[color] ^= edge_parity
                updated = tuple(updated)
                counts[updated] = counts.get(updated, 0) + count
        return counts

    populated = 0
    for report in product(range(3), repeat=len(edges)):
        parity = 0
        for count, edge in zip(report, edges):
            if count % 2:
                parity ^= pair(*edge)
        if parity != (1 << n) - 1:
            continue
        counts = unit_counts(report, 4)
        direct = [counts.get(tuple(pair(a, x) for a in terminals[:3]), 0) for x in range(n)]
        reconstructed = [0]*n
        grouped_overlap = {pair_: 0 for pair_ in combinations(range(n), 2)}
        for side in product(*(range(m+1) for m in report)):
            rest = tuple(m-v for m, v in zip(report, side))
            side_parity = 0
            for count, edge in zip(side, edges):
                if count % 2:
                    side_parity ^= pair(*edge)
            if side_parity != pair(0, 1):
                continue
            labels = prod(comb(m, v) for m, v in zip(report, side))
            ways = [unit_counts(side, 2).get((pair(0, x),), 0)
                    * unit_counts(rest, 2).get((pair(2, x),), 0) for x in range(n)]
            support_side = sum(1 << i for i, v in enumerate(side) if v)
            support_rest = sum(1 << i for i, v in enumerate(rest) if v)
            for x in range(n):
                reconstructed[x] += labels * ways[x]
            for x, y in grouped_overlap:
                connected = (cluster(support_side, x) & cluster(support_rest, x) & (1 << y)) != 0
                assert min(ways[x], ways[y]) == ways[x] * connected == ways[y] * connected
                grouped_overlap[x, y] += labels * min(ways[x], ways[y])
        assert reconstructed == direct
        for (x, y), value in grouped_overlap.items():
            assert min(direct[x], direct[y]) >= value
        populated += 1
    print(f"256 two-mark identities, six four-arm pairs, the optimal rank identity, "
          f"and {populated} full integer reports verified exactly.")


if __name__ == "__main__":
    main()
