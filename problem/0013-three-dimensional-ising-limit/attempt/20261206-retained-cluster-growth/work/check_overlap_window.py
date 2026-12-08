"""Exact finite tests for the mixed FK moment and separated-window estimates."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import runpy


BASE = runpy.run_path(str(Path(__file__).with_name("check_overlap_maximum.py")))


def check_windows(n, edges, left, right):
    partitions = BASE["fk_partitions"](n, edges)
    spins = BASE["spin_law"](n, edges)
    sites = tuple(range(n))
    pairs = tuple(product(sites, repeat=2))
    g = {(x, y): sum(p * s[x] * s[y] for s, p in spins.items()) for x, y in pairs}
    selected = Counter()
    moments = Counter()
    for labels, prob in partitions.items():
        a, b = Counter(), Counter()
        for i, label in enumerate(labels):
            a[label] += left[i]
            b[label] += right[i]
        scores = {label: a[label] * b[label] for label in set(labels)}
        ranked = sorted(scores, key=lambda label: (-scores[label], labels.index(label)))
        response = sum(scores.values())
        hl = sum(x**2 for x in a.values())
        hr = sum(x**2 for x in b.values())
        for name, value in {"R": response, "R2": response**2, "HU": hl, "HV": hr,
                            "HUHV": hl*hr, "T": sum(x*x for x in scores.values()),
                            "X": scores[ranked[0]], "none": int(response == 0)}.items():
            moments[name] += prob * value
        for k in range(1, n+1):
            leaders = set(ranked[:k])
            for x, y in pairs:
                if labels[x] == labels[y] and labels[x] in leaders:
                    selected[k, x, y] += prob

    magnetic_22 = Fraction()
    for signs, prob in spins.items():
        u = sum(t * s for t, s in zip(left, signs))
        v = sum(t * s for t, s in zip(right, signs))
        magnetic_22 += prob * u*u * v*v
    R = moments["R"]
    deficit = moments["HU"] * moments["HV"] + 2*R**2 - magnetic_22
    covariance = moments["HUHV"] - moments["HU"] * moments["HV"]
    assert covariance >= 0
    assert deficit == 2*moments["T"] - 2*(moments["R2"] - R**2) - covariance
    assert 0 <= deficit <= 4 * moments["X"] * R

    marked = [(x, y) for x, y in pairs if left[x] and right[y]]
    weights = {(x, y): left[x] * right[y] for x, y in marked}
    assert R == sum(weights[pair] * g[pair] for pair in marked)
    assert moments["X"] == sum(weights[x, y] * selected[1, x, y] for x, y in marked)
    total = sum(weights[key] * g[key]**2 for key in marked)
    normalizer = sum(weights.values())
    assert deficit / (4 * normalizer) <= moments["X"] * R / normalizer <= total
    for k in range(1, n+1):
        c = 1 - (1-moments["none"])**k
        assert all(selected[k, x, y] >= c * g[x, y] for x, y in marked)
        single = sum(weights[x, y] * selected[k, x, y] * g[x, y] for x, y in marked)
        double = sum(weights[x, y] * selected[k, x, y]**2 for x, y in marked)
        assert c*total <= single <= total
        assert c**2*total <= double <= single
        if k == 1:
            assert double * sum(weights.values()) >= moments["X"]**2

    # Test the two current estimates used to pass through the interior of a box.
    for x, y in pairs:
        for size in range(1, n+1):
            for chosen in combinations(sites, size):
                numerator = sum(g[x, z]*g[z, y] for z in chosen)**2
                denominator = 2*sum(g[x, z]*g[z, t]*g[t, y] for z, t in product(chosen, repeat=2))
                assert numerator <= g[x, y] * denominator

    probe = [1 + (i % 2) for i in sites]
    for a, b, c, e in ((0, 0, n-1, n-1), (0, 1, n-2, n-1), (1, 0, 1, n-1)):
        end = (a, b, c, e)
        m4 = sum(prob * signs[a]*signs[b]*signs[c]*signs[e] for signs, prob in spins.items())
        loss = g[a, b]*g[c, e] + g[a, c]*g[b, e] + g[a, e]*g[b, c] - m4
        T = sum(probe[z] * g[a, z]*g[b, z]*g[c, z]*g[e, z] for z in sites)

        def visit_sum(i, j, k, l):
            return sum(probe[z]*probe[t]*g[z, t]**2
                       * (g[i, z]*g[j, t]+g[i, t]*g[j, z])
                       * (g[k, z]*g[l, t]+g[k, t]*g[l, z]) for z, t in pairs)

        assert T**2 <= 2*loss*(visit_sum(*end) + visit_sum(a, c, b, e))
    return len(partitions), moments["none"], deficit


if __name__ == "__main__":
    examples = [
        (4, [], (1, 1, 0, 0), (0, 0, 1, 1)),
        (5, [(0, 1, 2), (1, 4, 3), (0, 3, 1), (2, 3, 3), (4, 2, 2)],
         (2, 1, 0, 0, 0), (0, 0, 1, 2, 0)),
        (5, [(0, 1, 1), (1, 3, 2), (2, 4, 1), (1, 2, 3), (0, 4, 1), (3, 4, 2)],
         (0, 1, 2, 0, 2), (1, 1, 0, 2, 0)),
    ]
    for case in examples:
        count, no_bridge, mixed = check_windows(*case)
        print(f"{count} FK partitions, no crossing {float(no_bridge):.5f}, mixed deficit {float(mixed):.5f}")
