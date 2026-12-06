"""Exact checks on a 2 x 3 ladder. Input edge odds exp(2 beta)-1 are one."""

from collections import Counter
from fractions import Fraction
from itertools import product


VERTICES = range(6)
INTERNAL = [(0, 1), (1, 2), (3, 4), (4, 5)]
SEAM = [(2, 5), (1, 4), (0, 3)]
EDGES = INTERNAL + SEAM
T = Fraction(1, 3)


def partition(edges):
    labels = list(VERTICES)
    for x, y in edges:
        a, b = labels[x], labels[y]
        labels = [a if label == b else label for label in labels]
    return tuple(labels)


def weights(mask):
    occupied = [edge for i, edge in enumerate(EDGES) if mask & (1 << i)]
    inside = [e for e in INTERNAL if e in occupied]
    seam = [e for e in SEAM if e in occupied]
    before = partition(inside)
    after = partition(occupied)
    rank = len(set(before)) - len(set(after))
    loops = len(seam) - rank

    previous = inside.copy()
    redundant = near = 0
    for x, y in seam:
        labels = partition(previous)
        redundant += int(labels[x] == labels[y])
        row = x % 3
        nearby = [e for e in previous if all(abs(z % 3 - row) <= 1 for z in e)]
        labels = partition(nearby)
        near += int(labels[x] == labels[y])
        previous.append((x, y))
    assert redundant == loops

    bundle_sizes = Counter((before[x], before[y]) for x, y in SEAM)
    bundle_open = Counter((before[x], before[y]) for x, y in seam)
    parallel = sum(a - 1 for a in bundle_open.values())
    norm = Fraction(1)
    for size in bundle_sizes.values():
        norm *= ((1 + T) ** size + (1 - T) ** size) / 2
    base = Fraction(2 ** len(set(before)), 2 ** len(seam))
    native = 2 ** len(set(after))
    bundled = base * 2**parallel / norm
    retained = min(1, loops - near)
    filtered = base * 2**retained
    assert native == base * 2**loops == bundled * norm * 2 ** (loops - parallel)
    assert loops - retained == max(near, loops - 1)
    return after, base, bundled, filtered, native, retained


def overlap(a, b):
    return sum(n * n for n in Counter(zip(a, b)).values())


def exact_overlap(rows, column):
    weighted = [(row[0], row[column]) for row in rows]
    total = sum(w for _, w in weighted)
    first = sum(
        (sum(w for a, w in weighted if a[x] == a[y]) / Fraction(total)) ** 2
        for x in VERTICES for y in VERTICES
    )
    second = sum(w * u * overlap(a, b) for a, w in weighted for b, u in weighted)
    assert first == second / Fraction(total**2)
    return first


def main():
    rows = [weights(mask) for mask in range(1 << len(EDGES))]
    nonmonotone = False
    for mask, row in enumerate(rows):
        for i in range(len(EDGES)):
            larger = rows[mask | (1 << i)]
            assert larger[3] / larger[4] <= row[3] / row[4]
            nonmonotone |= larger[5] < row[5]
    assert nonmonotone  # The retained long-loop score itself can decrease.
    totals = [exact_overlap(rows, i) for i in range(1, 5)]
    assert all(value <= totals[3] for value in totals)
    # The K=1 correction for this parent uses one-copy marked site pairs.
    base_z = sum(row[1] for row in rows)
    prob_event = sum(row[1] * row[5] for row in rows) / base_z
    marked_sum = Fraction(0)
    for x in VERTICES:
        for y in VERTICES:
            linked = [row for row in rows if row[0][x] == row[0][y]]
            mass = sum(row[1] for row in linked)
            cond_event = sum(row[1] * row[5] for row in linked) / mass
            marked_sum += (mass / base_z * (1 + cond_event) / (1 + prob_event)) ** 2
    assert marked_sum == totals[2]

    spins = [(s, 2 ** sum(s[x] == s[y] for x, y in EDGES))
             for s in product((-1, 1), repeat=len(VERTICES))]
    z = sum(w for _, w in spins)
    spin_sum = sum(
        Fraction(sum(w * s[x] * s[y] for s, w in spins), z) ** 2
        for x in VERTICES for y in VERTICES
    )
    assert totals[3] == spin_sum
    for label, value in zip(("independent seam", "bundled", "long-loop cap", "native"), totals):
        print(f"{label}: E T = {value}")


if __name__ == "__main__":
    main()
