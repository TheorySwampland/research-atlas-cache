"""Exact rational checks on the same six-site, nonuniform-coupling cycle fixture."""
from fractions import Fraction
from functools import cache
from itertools import combinations

from check_root_capacity import EDGES, N, X, Y, components, moment, root_laws


def verify():
    laws = root_laws()
    sites = range(N)
    gxy = sum(f * k * moment(x, y) for x, f in X.items() for y, k in Y.items())
    marked = {}
    for x, f in X.items():
        for y, k in Y.items():
            for mask, prob in laws[x, y].items():
                marked[mask] = marked.get(mask, 0) + f * k * moment(x, y) * prob / gxy

    def source(window, points):
        return sum(f * moment(x, *points) for x, f in window.items())

    @cache
    def hit(points):
        bits = sum(1 << i for i in points)
        return sum(p for mask, p in marked.items() if mask & bits == bits)

    @cache
    def lower(p):
        z, w = p
        az, bz = source(X, [z]), source(Y, [z])
        aw, bw = source(X, [w]), source(Y, [w])
        return moment(z, w) * max(az * bw, aw * bz) / gxy

    @cache
    def upper(points):
        bounds = []
        for k in range(len(points) + 1):
            for j in combinations(points, k):
                if k % 2:
                    total = source(X, j) * source(Y, j)
                else:
                    total = moment(*j) * sum(
                        f * h * moment(x, y, *j)
                        for x, f in X.items() for y, h in Y.items())
                bounds.append(total / gxy)
        for z, w in combinations(points, 2):
            a = source(X, [z]) * source(Y, [w])
            b = source(X, [w]) * source(Y, [z])
            bounds.append(moment(z, w) * (a + b) / gxy)
        assert hit(points) <= min(bounds)
        return min(bounds)

    pairs = list(combinations(sites, 2))
    for p in pairs:
        assert lower(p) <= hit(p)
        for q in pairs:
            upper(tuple(sorted(set(p) | set(q))))

    graph = (1 << len(EDGES)) - 1
    def connected(u, v, removed):
        remaining = ((1 << N) - 1) ^ sum(1 << i for i in removed)
        return any(c & (1 << u) and c & (1 << v) for c in components(graph, remaining))

    # On the fully open cycle, no single internal site cuts 1 from 3.
    u, v = 1, 3
    assert all(connected(u, v, [z]) for z in sites if z not in (u, v))
    cuts = [p for p in pairs if not {u, v}.intersection(p) and not connected(u, v, p)]
    assert cuts == [(2, 4)]
    cap = sum(lower(p) for p in cuts)**2 / sum(
        upper(tuple(sorted(set(p) | set(q)))) for p in cuts for q in cuts)
    genuine = hit(cuts[0])
    assert 0 < cap <= genuine
    # The independent-deletion comparison is combinatorial: test overlapping
    # witnesses of different sizes before imposing any geometric-cut condition.
    witnesses = [(0, 1), (1, 2, 3), (4,), (2, 3, 4), (0, 5)]
    mu = {p: 0 for p in witnesses}
    for mask, prob in marked.items():
        for p in witnesses:
            if all(mask & (1 << z) for z in p):
                mu[p] += prob
                break
    q = sum(mu.values())
    subsets = {part for p in witnesses for h in range(1, len(p)+1)
               for part in combinations(p, h)}
    for s in (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        mean = second = probability = 0
        for mask in range(1 << N):
            k = mask.bit_count()
            prob = s**k * (1-s)**(N-k)
            score = sum(w / s**len(p) for p, w in mu.items()
                        if all(mask & (1 << z) for z in p))
            mean += prob * score
            second += prob * score**2
            if score:
                probability += prob
        expansion = q**2
        for part in subsets:
            contains = sum(w for p, w in mu.items() if set(part).issubset(p))
            assert contains <= hit(part)
            expansion += (1/s - 1)**len(part) * contains**2
        assert mean == q and second == expansion
        assert probability >= q**2 / second
    print("independent damage moment expansion: four rational rates passed")
    print(f"{len(pairs)} mixed-window two-mark lower bounds and {len(pairs)**2} joint upper bounds passed")
    print(f"cycle pair {{2,4}}; exact hit {float(genuine):.10g}; lower {float(lower(cuts[0])):.10g}; capacity {float(cap):.10g}")


if __name__ == "__main__":
    verify()
