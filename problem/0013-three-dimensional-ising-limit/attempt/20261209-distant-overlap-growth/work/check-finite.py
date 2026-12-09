"""Enumerate the two-replica last-bundle bound on a free nearest-neighbour graph."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product


# Columns have sites (0,1), (2,3), (4,5). Sites (6,7) sit above (3,5).
LEFT = ((0, 1), (2, 3), (0, 2), (1, 3))
CUT = ((2, 4), (3, 5))
PARENT = LEFT + CUT + ((4, 5),)
EXTERIOR = ((3, 6), (6, 7), (7, 5))
SOURCE = (0, 1, 3)
TARGET = (4, 5)


def components(size, edges):
    adjacent = [[] for _ in range(size)]
    for u, v in edges:
        adjacent[u].append(v)
        adjacent[v].append(u)
    label = [-1] * size
    for root in range(size):
        if label[root] != -1:
            continue
        label[root] = root
        stack = [root]
        while stack:
            for v in adjacent[stack.pop()]:
                if label[v] == -1:
                    label[v] = root
                    stack.append(v)
    return label


def totals(exterior):
    host = PARENT + exterior
    size = 8 if exterior else 6
    sums = defaultdict(lambda: [Fraction(), Fraction(), Fraction()])
    conditional_totals = defaultdict(lambda: [0, 0])
    prediction = {}
    partition_function = 0
    for mask in range(1 << len(host)):
        opened = {edge for i, edge in enumerate(host) if mask & (1 << i)}
        # At p=1/2 the common bond factor cancels. q=2 per component.
        weight = 2 ** len(set(components(size, opened)))
        partition_function += weight
        left = tuple(components(6, opened.intersection(LEFT)))
        parent = opened.intersection(PARENT)
        final = components(6, parent)
        for root in SOURCE:
            cut = {edge for edge in CUT if left[edge[0]] == left[root]}
            passive = components(6, parent - cut)
            multiplicity = Counter(passive[v] for _, v in cut)
            exposed = frozenset(opened - cut)
            ambient = components(size, exposed)
            ambient_degree = Counter(ambient[v] for _, v in cut)
            for y in TARGET:
                k = multiplicity[passive[y]]
                n = ambient_degree[ambient[y]]
                report = (exposed, root, y)
                normalizer = 1 + (ambient[root] != ambient[y]) * Fraction(1, 2**n)
                prediction[report] = Fraction(2**k - 1, 2**k) / normalizer
                conditional_totals[report][0] += weight
                conditional_totals[report][1] += weight * (final[root] == final[y])
                state = sums[left, root, y]
                state[0] += weight * Fraction(2**k - 1, 2**k + 1)
                state[1] += weight * (final[root] == final[y])
                state[2] += weight * Fraction(2**k - 1, 2**k)

    for report, (total, success) in conditional_totals.items():
        assert Fraction(success, total) == prediction[report]
    reports = {entry[0] for entry in sums}
    results = [Fraction(), Fraction(), Fraction()]
    selected = set()
    for first, second in product(reports, repeat=2):
        groups = defaultdict(list)
        for site in SOURCE:
            groups[first[site], second[site]].append(site)
        seed = min(groups.values(), key=lambda group: (-len(group), min(group)))
        root = min(seed)
        selected.add(root)
        for y in TARGET:
            for i, (one, two) in enumerate(
                zip(sums[first, root, y], sums[second, root, y])
            ):
                results[i] += len(seed) * one * two
    assert len(selected) > 1
    return tuple(score / partition_function**2 for score in results)


def verify_recross(exterior):
    """Check the three-crossing gain on a 2x2x2 free cube for every half report."""
    face = ((0, 1), (0, 2), (1, 3), (2, 3))
    halves = face + tuple((u + 4, v + 4) for u, v in face)
    seam = tuple((site, site + 4) for site in range(4))
    cube = halves + seam
    host = cube + exterior
    size = 10 if exterior else 8
    reports = defaultdict(lambda: [0, 0, Fraction()])
    nonempty_closed_direct = 0
    total = 0
    for mask in range(1 << len(host)):
        opened = {edge for i, edge in enumerate(host) if mask & (1 << i)}
        weight = 2 ** len(set(components(size, opened)))
        total += weight
        report = frozenset(opened.intersection(halves))
        labels = components(8, report)
        left, right = labels[0], labels[4]
        direct = {(u, v) for u, v in seam if labels[u] == left and labels[v] == right}
        # Work on P for the path test, on H for the FK weight.
        adjacency = defaultdict(set)
        for u, v in opened.intersection(seam):
            adjacency[labels[u]].add(labels[v])
            adjacency[labels[v]].add(labels[u])
        one = right in adjacency[left]
        bank = adjacency[left]
        for _ in range(2):
            bank = {z for site in bank for z in adjacency[site]}
        three = right in bank
        bypass = any(
            v != right and u != left and right in adjacency[u]
            for v in adjacency[left]
            for u in adjacency[v]
        )
        raw = reports[report]
        raw[0] += weight * one
        raw[1] += weight * three
        raw[2] += weight * Fraction(bypass, 2 ** len(direct))
        if direct and bypass and not one:
            nonempty_closed_direct += weight
    assert nonempty_closed_direct
    for one, three, predicted in reports.values():
        assert three - one == predicted
    return tuple(Fraction(sum(r[i] for r in reports.values()), total) for i in range(3))


if __name__ == "__main__":
    isolated = totals(())
    ambient = totals(EXTERIOR)
    assert isolated[0] == isolated[1] < isolated[2]
    assert ambient[0] < ambient[1] < ambient[2] <= 4 * ambient[0]
    print("Isolated parent (lower, true, upper):", *isolated)
    print("Larger free host (lower, true, upper):", *ambient)
    print("Cube (one, up to three, extra):", *verify_recross(()))
    # A square on the exterior face provides a path from 0 to 4 outside P.
    print(
        "Extended cube (one, up to three, extra):",
        *verify_recross(((0, 8), (8, 9), (9, 4))),
    )
