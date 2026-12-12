"""Certificate for the two distinct integer poles of four-particle trees."""

import sys
from collections import defaultdict
from itertools import product
from fractions import Fraction as Q

sys.dont_write_bytecode = True
from check_contour import alltrees, normalize, cleared, clean


def component(root, edges):
    current = {root}
    for _ in range(len(edges)):
        for a, b in edges:
            if a in current or b in current:
                current.update((a, b))
    return tuple(sorted(current))


def occupied(m, kind):
    off = {"s": (0,), "P": (0, 1), "F": (-1, 1)}[kind]
    return sum(m + j > 0 for j in off)


def split():
    # An empty component is a single time t_0 from a cancelled fixed pole.
    for kind, e, ct, pref, v, edges, f in alltrees():
        full = tuple(range(len(e)))
        h = tuple(c - 100 * x for c, x in zip(ct, v))
        lo, hi = min(h) // 100 - 3, max(h) // 100 + 3
        base = sum(a * b for a, b in zip(v, e)) + pref

        def labels(i, m):
            return h[i] - 100 * m, occupied(v[i] + m, kind[i])

        def live(ix, m, lower):
            for i in ix:
                r, b = labels(i, m)
                if (r < 0 or b > 0) if lower else (r > 0 or b < e[i]):
                    return True
            return False

        assert not live(full, lo, True) and not live(full, hi, False)
        for m in range(lo, hi):
            for n in range(m + 1, hi + 1):
                if not (live(full, m, True) and live(full, n, False)):
                    continue
                for j, edge in enumerate(edges):
                    rest = edges[:j] + edges[j + 1 :]
                    for d in (0, 1):
                        left = component(edge[d], rest)
                        right = component(edge[1 - d], rest)
                        assert set(left).isdisjoint(right) and sorted(
                            left + right
                        ) == list(full)
                        if not live(left, m, True) or not live(right, n, False):
                            continue
                        k = (
                            base
                            + sum(e[i] * m for i in left)
                            + sum(e[i] * n for i in right)
                        )
                        data = tuple(labels(i, m if i in left else n) for i in full)
                        yield (
                            k,
                            pref,
                            e,
                            data,
                            left,
                            right,
                            rest,
                            Q((-1) ** d * f, m - n),
                        )
                count_l = sum(labels(i, m)[1] for i in full)
                count_r = sum(labels(i, n)[1] - e[i] for i in full)
                if count_l:
                    yield (
                        base + 4 * n,
                        pref,
                        e,
                        tuple(labels(i, n) for i in full),
                        (),
                        full,
                        edges,
                        Q(f * count_l, n - m),
                    )
                if count_r:
                    yield (
                        base + 4 * m,
                        pref,
                        e,
                        tuple(labels(i, m) for i in full),
                        full,
                        (),
                        edges,
                        Q(f * count_r, m - n),
                    )


def expand():
    for k, pref, e, data, left, right, edges, f in split():
        if k < 1:
            continue
        sign = (-1) ** ((k - pref) % 2)
        for plus in [False, True] if left else [False]:
            for minus in [False, True] if right else [False]:
                heights = [0] * len(e)
                b = [0] * len(e)
                for side, indices, default in [(1, left, plus), (-1, right, minus)]:
                    for rank, i in enumerate(sorted(indices, key=lambda j: data[j][0])):
                        r, cnt = data[i]
                        b[i] = (0 if side == 1 else e[i]) if default else cnt
                        # Preserve the rank inside a component. No edge links the two.
                        pos = side == 1 if default else r > 0
                        heights[i] = 10 * (1 if pos else -1) + 2 * rank + (side == 1)
                assert len(set(heights)) == len(heights)
                yield (
                    k,
                    tuple(heights),
                    tuple(b),
                    edges,
                    sign * f * (-1) ** (plus + minus),
                    int(not left or not right),
                )


def predicted():
    # -binom(4,k+2)/2 times the product of two equal pair functionals.
    for k, bino in [(1, 4), (2, 1)]:
        for a, b in product((1, -1), repeat=2):
            sig = (a, -a, b, -b)
            yield (
                k,
                tuple(10 * x + i for i, x in enumerate(sig)),
                tuple(int(x < 0) for x in sig),
                ((0, 1), (2, 3)),
                -Q(bino * a * b, 2),
                0,
            )
        for a in (1, -1):
            yield (
                k,
                (-10, 11 * a, -12 * a),
                (1, int(a < 0), int(a > 0)),
                ((1, 2),),
                bino * a,
                0,
            )
        yield k, (-10, -9), (1, 1), (), -Q(bino, 2), 0


def group_rows(raw):
    out = defaultdict(lambda: defaultdict(Q))
    for k, h, b, edges, f, time in raw:
        for sig, t, E, d in normalize(h, b, edges, f):
            sign = (-1) ** sum(i > j for i, j in E)
            key = tuple(sorted(tuple(sorted(pair)) for pair in E))
            out[(k, time, sig, t)][key] += d * sign
    return {k: clean(v) for k, v in out.items() if cleared(v, len(k[2]))}


def verify():
    inp = list(expand())
    got, want = group_rows(inp), group_rows(predicted())
    for key in set(got) | set(want):
        n = len(key[2])
        assert cleared(got.get(key, {}), n) == cleared(want.get(key, {}), n), key
    print("positive exponents before cancellation", sorted({k for k, *_ in inp}))
    print(
        "nonzero groups",
        [(k, sum(z[0] == k for z in got)) for k in sorted({z[0] for z in got})],
    )
    print("pair products and all t_0 coefficients verified")


if __name__ == "__main__":
    verify()
