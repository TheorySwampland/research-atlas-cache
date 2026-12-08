"""Check the finite FK identities with exact weights and independent spin sums."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import prod


def normalized(weights):
    total = sum(weights.values())
    return {state: Fraction(weight, total) for state, weight in weights.items()}


def fk_partitions(n, edges):
    weights = Counter()
    for flags in product((0, 1), repeat=len(edges)):
        labels = list(range(n))
        weight = 1
        for (x, y, fugacity), opened in zip(edges, flags):
            if opened:
                left, right = labels[x], labels[y]
                labels = [left if label == right else label for label in labels]
                weight *= fugacity
        groups = {label: labels.index(label) for label in set(labels)}
        partition = tuple(groups[label] for label in labels)
        weights[partition] += weight * 2 ** len(groups)
    return normalized(weights)


def spin_law(n, edges):
    return normalized({
        spins: prod(1 + fugacity for x, y, fugacity in edges if spins[x] == spins[y])
        for spins in product((-1, 1), repeat=n)
    })


def check(n, edges, children):
    law = fk_partitions(n, edges)
    spins = spin_law(n, edges)
    moments = defaultdict(Fraction)
    sites = range(n)
    pairs = list(product(sites, repeat=2))
    single = sum(p * max(Counter(labels).values()) for labels, p in law.items())
    selected_pairs = defaultdict(Fraction)
    max_square = Fraction()
    raw_four = Fraction()
    for labels, weight in law.items():
        masses = Counter(labels)
        leader = min(masses, key=lambda label: (-masses[label], label))
        max_square += weight * masses[leader]**2
        raw_four += weight * sum(mass**4 for mass in masses.values())
        for x, y in pairs:
            if labels[x] == labels[y] == leader:
                selected_pairs[x, y] += weight
    two = {
        (x, y): sum(p for labels, p in law.items() if labels[x] == labels[y])
        for x, y in pairs
    }
    for (x, y), prob in two.items():
        assert prob == sum(p * signs[x] * signs[y] for signs, p in spins.items())

    for left, p in law.items():
        for right, q in law.items():
            weight = p * q
            labels = list(zip(left, right))
            cells = Counter(labels)
            joint = sum(m * m for m in cells.values())
            largest = max(cells.values())
            child_cells = Counter(zip(children, labels))
            between = joint - sum(m * m for m in child_cells.values())
            assert largest**2 <= between + largest * max(child_cells.values())
            near = max(sum(labels[y] == label for y in sites if abs(y - x) <= 1)
                       for x in sites for label in cells)
            far = sum(labels[x] == labels[y] for x, y in pairs if abs(y - x) > 1)
            assert largest**2 <= far + largest * near
            rectangles = sum(cells[i, j] * cells[k, j] * cells[i, l] * cells[k, l]
                             for i, j in cells for k, l in cells if i < k and j < l)
            values = {
                "H": joint, "H2": joint**2, "K2": largest**2,
                "T3": sum(m**3 for m in cells.values()),
                "Q4": 3 * joint**2 - 2 * sum(m**4 for m in cells.values())
                      + 24 * rectangles,
            }
            for name, value in values.items():
                moments[name] += weight * value

    s = moments["H"]
    assert s == sum(prob**2 for prob in two.values())
    assert moments["T3"] == sum(
        sum(p for labels, p in law.items() if labels[x] == labels[y] == labels[z]) ** 2
        for x, y, z in product(sites, repeat=3)
    )
    assert moments["K2"] * n**2 >= single**4
    assert moments["K2"]**3 <= moments["T3"]**2 <= 9 * moments["K2"] * s**2
    q_four = sum(p * q * sum(a * b for a, b in zip(x, y)) ** 4
                 for x, p in spins.items() for y, q in spins.items())
    trace_four = sum(two[i, j] * two[j, k] * two[k, l] * two[l, i]
                     for i, j, k, l in product(sites, repeat=4))
    assert q_four == moments["Q4"] <= 3 * s**2 + 6 * trace_four
    assert moments["H2"] <= 9 * s**2

    magnetic_var = sum(p * sum(signs) ** 2 for signs, p in spins.items())
    magnetic_four = sum(p * sum(signs) ** 4 for signs, p in spins.items())
    deficit = (3 * magnetic_var**2 - magnetic_four) / magnetic_var**2
    bound = magnetic_var**2 / (9 * n**2 * s)
    assert deficit >= bound >= single**4 / (9 * n**2 * s)
    registered = sum(p**2 for p in selected_pairs.values())
    assert moments["K2"] >= registered >= max_square**2 / n**2
    assert bound >= max_square**2 / (9 * n**2 * s)
    # Clear the square root from (6-2 sqrt(3)) E a_max^2 >= d E M^2.
    remainder = 6 * max_square - deficit * magnetic_var
    assert remainder >= 0 and remainder**2 >= 12 * max_square**2
    magnetic_h2 = sum(p * sum(m**2 for m in Counter(labels).values())**2 for labels, p in law.items())
    assert deficit * magnetic_var**2 == 2 * raw_four - 3 * (magnetic_h2 - magnetic_var**2)
    return len(law), deficit, bound


def partitions(n):
    if n == 0:
        yield ()
        return
    for prefix in partitions(n - 1):
        for last in range(max(prefix, default=-1) + 2):
            yield (*prefix, last)


def check_candidate_loss():
    child = (0, 0, 1, 1, 2, 2)
    count = misses = 0
    for parent in partitions(len(child)):
        mass = Counter(parent)
        largest = max(mass.values())
        within = sum(m**2 for m in Counter(zip(child, parent)).values())
        for tags in product((0, 1), repeat=len(child)):
            sub = [Counter() for _ in range(3)]
            for i, label, tag in zip(child, parent, tags):
                sub[i][label, tag] += 1
            child_square = sum(m**2 for piece in sub for m in piece.values())
            assert largest**2 - max(max(p.values()) for p in sub)**2 <= (
                2 * (sum(m**2 for m in mass.values()) - child_square))
            for k in (1, 2):
                selected = set()
                tail = 0
                for piece in sub:
                    # The counter was filled in physical site order, so a stable
                    # mass ranking breaks ties at the first site in this child.
                    ranked = sorted(piece, key=piece.__getitem__, reverse=True)
                    selected.update(key[0] for key in ranked[:k])
                    if len(ranked) > k:
                        tail += piece[ranked[k]]**2
                completed = max(mass[label] for label in selected)
                assert (k + 1) * tail <= child_square
                assert largest**2 - completed**2 <= 3 * (2 * (within - child_square) + tail)
                misses += completed < largest
                count += 1
    assert misses > 0
    print(f"{count} candidate selections, including {misses} missed maxima")


if __name__ == "__main__":
    graphs = [
        (4, [], (0, 0, 1, 1)),
        (5, [(0, 2, 1), (2, 4, 2), (1, 3, 3)], (0, 1, 1, 2, 2)),
        (5, [(0, 1, 2), (1, 2, 1), (2, 3, 3), (3, 4, 2), (4, 0, 1),
             (0, 2, 3)], (0, 0, 1, 2, 2)),
    ]
    for args in graphs:
        count, deficit, bound = check(*args)
        print(f"{count} FK partitions, magnetic deficit {float(deficit):.6f}, "
              f"finite bound {float(bound):.6f}")
    check_candidate_loss()
