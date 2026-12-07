"""Finite checks of the projected encounter proof. Run with Python 3, no packages."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random


def emit(suite, parameter, metric, value):
    print(suite, parameter, metric, value, sep="\t")


def walk(rng):
    point = [0, 0, 0]
    result = [tuple(point)]
    for _ in range(rng.randint(6, 29)):
        point[rng.randrange(3)] += rng.choice((-1, 1))
        result.append(tuple(point))
    return result


def check_projection():
    rng = Random(20261207)
    nondegenerate, cosets_seen = 0, 0
    for _ in range(256):
        first, second = walk(rng), walk(rng)
        (a, b, _), (c, d, _) = first[-1], second[-1]
        det = abs(a * d - b * c)
        if det == 0:
            continue
        cosets = set()
        translations = set()
        for (x, y, z), (u, v, w) in product(first, second):
            h, k = x - u, y - v
            cosets.add(((d * h - c * k) % det, (-b * h + a * k) % det))
            for j in range(-2, 3):
                translations.add((h, k, z - w + j))
        assert len(cosets) == det
        assert len(translations) >= 5 * det
        nondegenerate += 1
        cosets_seen += det
    emit("projection", "seed=20261207,n=256,r=2", "nonzero_determinants", nondegenerate)
    emit("projection", "seed=20261207,n=256,r=2", "all_distinct_cosets_verified", cosets_seen)


def ladder():
    points = list(product(range(3), range(2)))
    return [(u, v) for u in points for v in points if u < v
            and abs(u[0] - v[0]) + abs(u[1] - v[1]) == 1]


def tables(edges):
    states = []
    for bits in product((False, True), repeat=len(edges)):
        subset = [edge for edge, active in zip(edges, bits) if active]
        sources = set()
        for edge in subset:
            sources.symmetric_difference_update(edge)
        states.append((frozenset(sources), bits, len(subset)))
    return states


def reaches_face(edges, fold):
    def vertex(point):
        x, y = point
        return (min(x, 2 - x), y) if fold else point
    touched = {(0, 0)}
    while True:
        original_size = len(touched)
        for u, v in edges:
            u, v = vertex(u), vertex(v)
            if u in touched or v in touched:
                touched.update((u, v))
        if len(touched) == original_size:
            return any(x == 1 for x, _ in touched)


def check_reflection():
    edges = ladder()
    states = tables(edges)
    t, rho = Fraction(5, 13), Fraction(1, 13)  # exp(J)=3/2
    magnet = frozenset(((0, 0), (0, 1)))
    reflected = frozenset(((2, 0), (0, 1)))
    vacuum = sum(t ** n for src, _, n in states if not src)
    reference = sum(t ** n for src, _, n in states if src == reflected) / vacuum
    native_mass, fold_mass = Fraction(), Fraction()
    for src, bits, n in states:
        if src != magnet:
            continue
        even = [i for i, bit in enumerate(bits) if not bit]
        for added in product((False, True), repeat=len(even)):
            support = [e for e, bit in zip(edges, bits) if bit]
            support.extend(edges[i] for i, bit in zip(even, added) if bit)
            extra = sum(added)
            wt = t ** n * rho ** extra * (1 - rho) ** (len(even) - extra) / vacuum
            if reaches_face(support, False):
                native_mass += wt
            if reaches_face(support, True):
                fold_mass += wt
    assert native_mass <= fold_mass == reference
    for metric, value in (("native_root_mass", native_mass), ("fold_mass", fold_mass),
                          ("reflected_pair_mass", reference)):
        emit("reflection", "3x2,exp(J)=3/2", metric, value)

    masks = range(1 << len(edges))
    vac = {}
    for mask in masks:
        total = Fraction()
        for src, bits, n in states:
            active = sum(1 << i for i, bit in enumerate(bits) if bit)
            if not src and not active & ~mask:
                total += t ** n
        vac[mask] = total
    checks = 0
    for mask in masks:
        for examined in masks:
            if examined & ~mask:
                continue
            for i in range(len(edges)):
                if mask & (1 << i):
                    continue
                larger = mask | (1 << i)
                assert vac[mask & ~examined] * vac[larger] >= vac[larger & ~examined] * vac[mask]
                checks += 1
    emit("backbone", "3x2,exp(J)=3/2", "nested_partition_ratio_tests", checks)


def tree_distance(a, b, m):
    def data(point):
        x, y, z = point
        axis, transverse = (x, y) if z % 2 == 0 else (y, x)
        return axis, transverse, z
    u, v, z = data(a)
    x, y, w = data(b)
    if z == w and v == y:
        return abs(u - x)
    offset = 10 * m + 1
    to_faces = u + offset + x + offset
    along_faces = abs(v - y) if z == w else v + offset + abs(w - z) + y + offset
    return to_faces + along_faces


def native_port(m):
    t, rho = Fraction(5, 13), Fraction(1, 13)
    k = m // 4
    def port(center):
        return list(product(range(center-k, center+k+1), range(-k,k+1), range(-m,m+1)))
    first, last = port(-2*m), port(2*m)
    counts, wrong = Counter(), Counter()
    for a in first:
        for b in last:
            d = tree_distance(a, b, m)
            counts[d] += 1
            if a[2] == b[2] and a[2] % 2 == 0 and a[1] == b[1]:
                assert d <= 5 * m
            else:
                assert d >= 15 * m
                wrong[d] += 1
    # The blue port swaps horizontal axes and exchanges the two layer parities.
    # The interval has m+1 even layers and m odd layers. Treat both colors exactly.
    blue, wrong_blue = Counter(), Counter()
    for a in first:
        for b in last:
            a1, b1 = (a[1], a[0], a[2]), (b[1], b[0], b[2])
            d = tree_distance(a1, b1, m)
            blue[d] += 1
            if a1[2] == b1[2] and a1[2] % 2 == 1 and a1[0] == b1[0]:
                assert d <= 5 * m
            else:
                assert d >= 15 * m
                wrong_blue[d] += 1
    def weight(hist):
        return sum(num * t ** length for length, num in hist.items())
    p1, p2 = weight(wrong) / weight(counts), weight(wrong_blue) / weight(blue)
    correction = p1 + p2 - p1 * p2 + 2 * rho ** (7*m)
    label = f"m={m},exp(J)=3/2"
    emit("tree", label, "red_off_rod_probability", f"{float(p1):.10g}")
    emit("tree", label, "blue_off_rod_probability", f"{float(p2):.10g}")
    emit("tree", label, "absolute_error_upper_bound", f"{float(correction):.10g}")
    even = list(range(-m, m+1, 2))
    odd = list(range(-m+1, m, 2))
    for r in (0, 1, 2, 3):
        p = Fraction(sum(abs(i-j) <= r for i in even for j in odd), len(even)*len(odd))
        emit("tree", label, f"layer_probability_r={r}", p)


if __name__ == "__main__":
    print("suite\tparameter\tmetric\tvalue")
    check_projection()
    check_reflection()
    for size in (4, 8):
        native_port(size)
