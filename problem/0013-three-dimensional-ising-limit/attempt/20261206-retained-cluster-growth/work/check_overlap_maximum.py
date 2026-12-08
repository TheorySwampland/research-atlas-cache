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
    return len(law), deficit, bound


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
