"""Exact graph predicates and rational monotone bridge scores on all subgraphs of K4."""

from itertools import combinations, product
from fractions import Fraction

edges = list(combinations(range(4), 2))
m = len(edges)
weights = (1, 2, 3, 5)
coeff = (1, -2, 3, 2, -1, 4)


def roots(mask, start):
    reached = {start}
    for _ in range(4):
        for e, (u, v) in enumerate(edges):
            if mask & (1 << e) and (u in reached or v in reached):
                reached.update((u, v))
    return reached


connected = {(mask, x, y): y in roots(mask, x)
             for mask in range(1 << m) for x, y in product(range(4), repeat=2)}


def bridges(mask, x, y):
    return {e for e in range(m) if mask & (1 << e)
            and not connected[mask ^ (1 << e), x, y]}


def score(mask, x, y):
    if not connected[mask, x, y]:
        return 0
    # An integer affine decreasing potential suffices to test the sign,
    # the newly created pivots and the random-root martingale exactly.
    return 2 * (m + 1) - len(bridges(mask, x, y))


def check():
    u = {}
    total_new = 0
    for mask in range(1 << m):
        u[mask] = sum(weights[x] * weights[y] * score(mask, x, y)
                      for x, y in product(range(4), repeat=2))
        for x, y in product(range(4), repeat=2):
            if not connected[mask, x, y]:
                continue
            old = bridges(mask, x, y)
            for e in range(m):
                removed = mask & ~(1 << e)
                assert score(removed, x, y) <= score(mask, x, y)
                if not mask & (1 << e) or e in old:
                    continue
                alternatives = {f for f in range(m) if f != e and mask & (1 << f)
                                and connected[mask & ~(1 << f), x, y]
                                and not connected[removed & ~(1 << f), x, y]}
                assert bridges(removed, x, y) == old | alternatives
                assert score(mask, x, y) - score(removed, x, y) == len(alternatives)
                total_new += len(alternatives)
    # The native FK ratio is v=1/2, corresponding to p=1/3.
    v = Fraction(1, 2)
    lhs, rhs = [Fraction(0)] * m, [Fraction(0)] * m
    for mask in range(1 << m):
        count = len({frozenset(roots(mask, x)) for x in range(4)})
        weight = 2**count * v**mask.bit_count()
        for x, y in product(range(4), repeat=2):
            if not connected[mask, x, y]:
                continue
            mag = weight * weights[x] * weights[y]
            for e in range(m):
                if not mask & (1 << e):
                    continue
                after = mask ^ (1 << e)
                if not connected[after, x, y]:
                    left, right = roots(after, x), roots(after, y)
                    j = sum((a in left and b in right) or (a in right and b in left)
                            for a, b in edges)
                    if j >= 2:
                        rhs[e] += mag * v
                    continue
                for f in range(m):
                    if e == f or not mask & (1 << f) or not connected[mask ^ (1 << f), x, y]:
                        continue
                    split = after ^ (1 << f)
                    if connected[split, x, y]:
                        continue
                    left, right = roots(split, x), roots(split, y)
                    j = sum((a in left and b in right) or (a in right and b in left)
                            for a, b in edges)
                    lhs[e] += mag / (j - 1)
    assert lhs == rhs and all(lhs)
    full = stopped = stopped_sq = revealed_var = 0
    for spin, coins in product(range(16), range(1 << m)):
        eligible = sum(1 << e for e, (a, b) in enumerate(edges)
                       if ((spin >> a) & 1) == ((spin >> b) & 1))
        mask = coins & eligible
        prob = 3**eligible.bit_count() * 2**(m - eligible.bit_count() + m - coins.bit_count())
        # Scores for Ber(1/3) have integer normalization 3I-1.
        xi = [3*((coins >> e) & 1) - 1 for e in range(m)]
        y_full = sum(c*v for c, v in zip(coeff, xi))
        full += prob * u[mask] * y_full
        for x, fx in enumerate(weights):
            visited = roots(mask, x)
            read = [e for e, (a, b) in enumerate(edges)
                    if eligible & (1 << e) and (a in visited or b in visited)]
            y_read = sum(coeff[e] * xi[e] for e in read)
            tx = sum(weights[y] * score(mask, x, y) for y in visited)
            stopped += prob * fx * tx * y_read
            stopped_sq += prob * fx * y_read**2
            revealed_var += prob * fx * 2 * sum(coeff[e]**2 for e in read)
    assert full == stopped and stopped_sq == revealed_var
    print("K4: all 64 open configurations, 16 endpoint pairs, 6 deletions;")
    print("ordered alternate-edge incidences =", total_new)
    print("Signed-score unbiasedness, stopped martingale variance and contact coarea exact.")


if __name__ == '__main__':
    check()
