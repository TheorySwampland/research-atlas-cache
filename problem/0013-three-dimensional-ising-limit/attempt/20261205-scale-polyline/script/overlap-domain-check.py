"""Exact duplicated-Ising and overlap-FK enumeration on two small graphs."""

from fractions import Fraction
from itertools import product
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent
PAIRS = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
SCALE = 3
COUPLING = "beta = log(3/2)/2"


def root(parent, x):
    while x != parent[x]:
        x = parent[x]
    return x


def support_moment(parent, overlap, windows, index, domain):
    left, right = PAIRS[index]
    return sum(
        a * b
        for x, a in windows[left]
        for y, b in windows[right]
        if overlap[x] == domain and root(parent, x) == root(parent, y)
    )


def native(edges, windows, states):
    partition = 0
    pair_sum = [0] * 6
    four_sum = 0
    weighted = []
    for state in states:
        weight = 1
        for a, b in edges:
            weight *= 3 if state[a] == state[b] else 2
        magnetic = [sum(w * state[x] for x, w in window) for window in windows]
        for i, (a, b) in enumerate(PAIRS):
            pair_sum[i] += magnetic[a] * magnetic[b] * weight
        four_sum += magnetic[0] * magnetic[1] * magnetic[2] * magnetic[3] * weight
        partition += weight
        weighted.append((state, weight))
    pair = [Fraction(value, partition * SCALE**2) for value in pair_sum]
    four = Fraction(four_sum, partition * SCALE**4)
    k = sum(pair[i] * pair[5 - i] for i in range(3)) - four
    return partition, weighted, pair, k


def exact_distribution(edges, windows, states):
    partition, weighted, pair, k = native(edges, windows, states)
    edge_count = len(edges)
    total = partition**2 * 9**edge_count
    count = [{}, {}, {}]
    for (sigma, a_weight), (tau, b_weight) in product(weighted, repeat=2):
        overlap = tuple(a == b for a, b in zip(sigma, tau))
        eligible = [(a, b) for a, b in edges if overlap[a] == overlap[b] and sigma[a] == sigma[b]]
        scale = a_weight * b_weight * 9**(edge_count - len(eligible))
        for mask in range(1 << len(eligible)):
            parent = list(range(len(sigma)))
            for edge, (a, b) in enumerate(eligible):
                if mask >> edge & 1:
                    parent[root(parent, a)] = root(parent, b)
            opened = mask.bit_count()
            weight = scale * 5**opened * 4**(len(eligible) - opened)
            for i in range(3):
                u = support_moment(parent, overlap, windows, i, False)
                w = support_moment(parent, overlap, windows, 5 - i, True)
                count[i][u, w] = count[i].get((u, w), 0) + weight

    report = []
    for i, distribution in enumerate(count):
        if sum(distribution.values()) != total:
            raise ArithmeticError("overlap FK probabilities do not sum to one")
        def covariance_lower(c, d):
            u = Fraction(sum(min(x, c) * w for (x, _), w in distribution.items()), total * SCALE**2)
            v = Fraction(sum(min(y, d) * w for (_, y), w in distribution.items()), total * SCALE**2)
            joint = Fraction(sum(min(x, c) * min(y, d) * w for (x, y), w in distribution.items()),
                             total * SCALE**4)
            return u, v, 8 * (u * v - joint)

        u, w, full = covariance_lower(SCALE**2, SCALE**2)
        if 2 * u != pair[i] or 2 * w != pair[5 - i] or full != k:
            raise ArithmeticError("incorrect half-pair identity or factor eight")
        caps = (0, 1, 3, 6, SCALE**2)
        grid = {(c, d): covariance_lower(c, d)[2] for c, d in product(caps, repeat=2)}
        for c, c_next in zip(caps, caps[1:]):
            for d, d_next in zip(caps, caps[1:]):
                shell = grid[c_next, d_next] - grid[c, d_next] - grid[c_next, d] + grid[c, d]
                if shell < 0:
                    raise ArithmeticError("negative clipped shell in exact small-graph fixture")
        report.append({
            "pairing": i, "mean_U": str(u), "mean_W": str(w),
            "full_K": str(full), "clipped_at_one_third": str(grid[3, 3]),
        })
    return report


def main():
    fixtures = (
        ("cycle-4", [(0, 1), (1, 2), (2, 3), (3, 0)], [[(i, 3)] for i in range(4)], 4),
        ("mixed-window-5", [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4), (1, 4)],
         [[(0, 1), (1, 2)], [(2, 3)], [(3, 3)], [(4, 3)]], 5),
    )
    result = {}
    for name, edges, windows, volume in fixtures:
        states = list(product((-1, 1), repeat=volume))
        result[name] = {"coupling": COUPLING, "exact": exact_distribution(edges, windows, states)}
    out = HERE.parent / "output" / "raw" / "overlap-domain" / "exact-small-graph.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print("Exact normalization, half pairs, factor eight, and nonnegative clipped shells all verified.")


if __name__ == "__main__":
    main()
