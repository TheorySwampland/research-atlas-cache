"""Exact checks on a 2 x 3 ladder. Input edge odds exp(2 beta)-1 are one."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod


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


def check_native_join(rows):
    # Removing the seam leaves two independent three-site paths. Within each
    # internal report, normalization of the native weights gives the seam law.
    count = 1 << len(INTERNAL)
    groups = [rows[mask::count] for mask in range(count)]
    base = [sum(row[1] for row in group) for group in groups]
    native = [sum(row[4] for row in group) for group in groups]
    report_z = [n / w for n, w in zip(native, base)]
    mean_z = sum(native) / sum(base)
    for x, y in product(VERTICES, repeat=2):
        connected = [
            sum(row[4] for row in group if row[0][x] == row[0][y])
            / Fraction(native[mask])
            for mask, group in enumerate(groups)
        ]
        for mask, group in enumerate(groups):
            for edge, (u, v) in enumerate(INTERNAL):
                if mask & (1 << edge):
                    continue
                # Every edge of a child path joins distinct old components.
                returned = joined = newly_joined = 0
                for labels, _, _, _, weight, _ in group:
                    same = labels[x] == labels[y]
                    back = labels[u] == labels[v]
                    returned += weight * back
                    joined += weight * (same and back)
                    if not same and {labels[x], labels[y]} == {labels[u], labels[v]}:
                        newly_joined += weight
                rho = Fraction(returned, native[mask])
                after = mask | (1 << edge)
                assert report_z[after] == report_z[mask] * (1 + rho)
                cov = Fraction(joined, native[mask]) - connected[mask] * rho
                gain = (cov + Fraction(newly_joined, native[mask])) / (1 + rho)
                assert cov >= 0 and connected[after] - connected[mask] == gain

        # Reveal the internal edges in a fixed order and compare both ways of
        # evaluating the change in connectivity caused by reweighting reports.
        gain_sum = Fraction(0)
        for i in range(len(INTERNAL)):
            bit = 1 << i
            for history in range(bit):
                closed = list(range(history, count, 2 * bit))
                opened = list(range(history + bit, count, 2 * bit))
                old_mass = sum(base[m] for m in closed)
                new_mass = sum(base[m] for m in opened)

                def increment(values):
                    high = sum(base[m] * values[m] for m in opened) / new_mass
                    low = sum(base[m] * values[m] for m in closed) / old_mass
                    return high - low

                dk, dz = increment(connected), increment(report_z)
                assert dk >= 0 and dz >= 0
                gain_sum += old_mass * new_mass / (old_mass + new_mass) * dk * dz
        exact = sum(w * k for w, k in zip(native, connected)) / sum(native)
        independent = sum(w * k for w, k in zip(base, connected)) / sum(base)
        assert exact - independent == gain_sum / (sum(base) * mean_z)


def check_mirror_face(spins, full_z):
    # A two-site window in each of the reflected three-site rows.
    half = [(s, 2 ** ((s[0] == s[1]) + (s[1] == s[2])))
            for s in product((-1, 1), repeat=3)]
    half_z = sum(weight for _, weight in half)
    even = {}
    odd = {}
    for mask in range(8):
        sites = [u for u in range(3) if mask & (1 << u)]
        if len(sites) % 2 == 0:
            score = sum(w * prod(s[u] for u in sites) for s, w in half)
            even[mask] = Fraction(score, half_z)
        else:
            score = sum(w * (s[0] + s[1]) * prod(s[u] for u in sites) for s, w in half)
            odd[mask] = Fraction(score, 2 * half_z)
    denominator = sum(T**m.bit_count() * h**2 for m, h in even.items())
    numerator = sum(T**m.bit_count() * j**2 for m, j in odd.items())
    direct = Fraction(sum(w * (s[0] + s[1]) * (s[3] + s[4]) for s, w in spins),
                      4 * full_z)
    assert numerator / denominator == direct
    native_v = Fraction(sum(w * (s[0] + s[1])**2 for s, w in spins), 4 * full_z)
    fourth = Fraction(sum(w * (s[0] + s[1])**2 * (s[3] + s[4])**2 for s, w in spins),
                      16 * full_z)
    first = second = Fraction(0)
    for mask, h in even.items():
        sites = [u for u in range(3) if mask & (1 << u)]
        x = Fraction(sum(w * (s[0] + s[1])**2 * prod(s[u] for u in sites)
                         for s, w in half), 4 * half_z) / h
        probability = T**mask.bit_count() * h**2 / denominator
        first += probability * x
        second += probability * x**2
    assert first == native_v and second == fourth
    assert 0 <= second - first**2 <= 2 * direct**2
    for u in range(3):
        value = Fraction(0)
        for mask, h in even.items():
            changed = mask ^ (1 << u)
            probability = T**mask.bit_count() * h**2 / denominator
            value += probability * T**(changed.bit_count() - mask.bit_count()) * (odd[changed] / h)**2
        assert value == direct

    # The hidden face site is uniform. Even-set cardinalities make all
    # square-root likelihood amplitudes rational on this ladder.
    amplitudes = {}
    for mask in odd:
        sources = [mask ^ (1 << u) for u in range(3)]
        amplitudes[mask] = [T**(s.bit_count() // 2) * even[s] for s in sources]
    posterior_mean = Fraction(0)
    for values in amplitudes.values():
        total = sum(v**2 for v in values)
        probability = total / (3 * denominator)
        posterior_mean += probability * sum(values)**2 / total
    affinities = []
    for u, v in product(range(3), repeat=2):
        affinity = sum(a[u] * a[v] for a in amplitudes.values()) / denominator
        native_corr = Fraction(sum(w * s[u] * s[v + 3] for s, w in spins), full_z)
        assert T * native_corr <= affinity <= native_corr / T
        if u != v:
            same_face = Fraction(sum(w * s[u] * s[v] for s, w in spins), full_z)
            assert affinity == 2 * T / (1 + T)**2 * (same_face + native_corr)
        else:
            assert affinity == 1
        affinities.append(affinity)
    assert posterior_mean == sum(affinities) / 3

    # Reveal the FK graph as well as the face source. The remaining candidate
    # sites are exactly the open seams joining the same pair of child clusters.
    weighted_counts = full_weight = 0
    projected = Counter()
    for mask in range(1 << len(EDGES)):
        inside = [e for i, e in enumerate(INTERNAL) if mask & (1 << i)]
        occupied = [e for i, e in enumerate(EDGES) if mask & (1 << i)]
        labels = partition(inside)
        submask = mask
        projected_counts = Counter()
        while True:
            degrees = Counter(vertex for i, edge in enumerate(EDGES)
                              if submask & (1 << i) for vertex in edge)
            if all(d % 2 == 0 for d in degrees.values()):
                face_mask = sum(1 << u for i, (u, _) in enumerate(SEAM, len(INTERNAL))
                                if submask & (1 << i))
                projected_counts[face_mask] += 1
            if submask == 0:
                break
            submask = (submask - 1) & mask
        assert len(set(projected_counts.values())) == 1
        count = sum(1 for u, v in product(range(3), repeat=2)
                    if ((1 << u) ^ (1 << v)) in projected_counts)
        bundles = Counter((labels[u], labels[v]) for u, v in SEAM if (u, v) in occupied)
        assert count == 3 + sum(n * (n - 1) for n in bundles.values())
        weight = 2**len(set(partition(occupied)))
        for face_mask in projected_counts:
            projected[face_mask] += Fraction(weight, len(projected_counts))
        weighted_counts += count * weight
        full_weight += weight
    for mask, h in even.items():
        assert projected[mask] / full_weight == T**mask.bit_count() * h**2 / denominator
    assert Fraction(weighted_counts, 3 * full_weight) <= posterior_mean


def main():
    rows = [weights(mask) for mask in range(1 << len(EDGES))]
    check_native_join(rows)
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
    check_mirror_face(spins, z)
    spin_sum = sum(
        Fraction(sum(w * s[x] * s[y] for s, w in spins), z) ** 2
        for x in VERTICES for y in VERTICES
    )
    assert totals[3] == spin_sum
    for label, value in zip(("independent seam", "bundled", "long-loop cap", "native"), totals):
        print(f"{label}: E T = {value}")


if __name__ == "__main__":
    main()
