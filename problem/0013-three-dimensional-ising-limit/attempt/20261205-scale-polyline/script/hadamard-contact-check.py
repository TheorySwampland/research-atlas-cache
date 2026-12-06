"""Exact finite checks of the Hadamard moment, conditional code and axial bound."""

from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import math


HERE = Path(__file__).resolve().parent
H = (
    (1, 1, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1), (-1, 1, 1, -1),
)
SPINS = tuple(product((-1, 1), repeat=4))
MIXED = {signs: tuple(sum(x * w for x, w in zip(signs, row)) // 2 for row in H)
         for signs in SPINS}
PAIRS = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))


def prior(edges, state):
    return math.prod(3 if state[i] == state[j] else 2 for i, j in edges)


def exact_moment():
    edges = ((0, 1), (0, 2), (0, 3), (1, 2), (2, 3))
    table = {state: prior(edges, state) for state in SPINS}
    z = sum(table.values())
    pair = [Fraction(sum(state[i] * state[j] * w for state, w in table.items()), z)
            for i, j in PAIRS]
    f = Fraction(sum(math.prod(state) * w for state, w in table.items()), z)
    k = sum(pair[i] * pair[5 - i] for i in range(3)) - f
    mixed_total = 0
    for replicas in product(table, repeat=4):
        monomial = 1
        for vertex in range(4):
            x = tuple(replica[vertex] for replica in replicas)
            monomial *= MIXED[x][vertex]
        mixed_total += monomial * math.prod(table[replica] for replica in replicas)
    transformed = Fraction(4 * mixed_total, z**4)
    if k != transformed:
        raise ArithmeticError("independent four-copy Hadamard identity failed")
    return {"native_K": str(k), "four_times_Hadamard": str(transformed)}


def conditional_code(ax, ay, open_mask):
    columns = [[None] * 4 for _ in range(2)]
    size = 0
    for s in range(4):
        if ax[s]:
            columns[0][s] = size
            size += 1
        if ay[s]:
            if open_mask >> s & 1:
                columns[1][s] = columns[0][s]
            else:
                columns[1][s] = size
                size += 1
    rows = []
    for amplitude, site_columns in zip((ax, ay), columns):
        if amplitude == (1, 1, 1, 1):
            rows.append(sum(1 << index for index in site_columns))
    return size, columns, rows


def exact_overlap():
    groups = {}
    contact = Fraction(0)
    numerator = Fraction(0)
    probability = Fraction(0)
    for first, second in product(SPINS, repeat=2):
        # Each of four independent Ising replicas contributes its two-vertex weight.
        spin_weight = Fraction(math.prod(3 if x == y else 2 for x, y in zip(first, second)), 10**4)
        x, y = MIXED[first], MIXED[second]
        ax, ay = tuple(map(abs, x)), tuple(map(abs, y))
        eligible = sum(1 << c for c in range(4) if x[c] * y[c] > 0)
        for open_mask in range(16):
            if open_mask & ~eligible:
                continue
            weight = spin_weight
            for c in range(4):
                if eligible >> c & 1:
                    closed = Fraction(2, 3)**(ax[c] * ay[c])
                    weight *= 1 - closed if open_mask >> c & 1 else closed
            key = (ax, ay, open_mask)
            groups.setdefault(key, []).append((x, y, weight))
            probability += weight
            numerator += x[0] * x[1] * y[0] * y[1] * weight
            if open_mask == 15:
                contact += weight
    if probability != 1 or numerator != Fraction(1, 50) or contact > numerator:
        raise ArithmeticError("two-site contact and axial upper check failed")

    for (ax, ay, open_mask), samples in groups.items():
        size, columns, rows = conditional_code(ax, ay, open_mask)
        mask_weights = {}
        for x, y, weight in samples:
            code = 0
            for values, indices in zip((x, y), columns):
                for val, index in zip(values, indices):
                    if val < 0:
                        code |= 1 << index
            mask_weights[code] = mask_weights.get(code, 0) + weight
        valid = {
            mask for mask in range(1 << size)
            if all((mask & row).bit_count() % 2 == 0 for row in rows)
        }
        if mask_weights.keys() != valid or len(set(mask_weights.values())) != 1:
            raise ArithmeticError("conditional Hadamard cluster sign code is not uniform")
    return {
        "conditional_groups": len(groups), "exact_same_four_clusters": str(contact),
        "native_G_squared_over_two": str(numerator),
    }


def main():
    value = {"exact_four_point": exact_moment(), "exact_two_point_code": exact_overlap()}
    raw = HERE.parent / "output" / "raw" / "hadamard-contact"
    raw.mkdir(parents=True, exist_ok=True)
    (raw / "exact-small-graph.json").write_text(json.dumps(value, indent=2) + "\n")
    print(json.dumps(value, indent=2))


if __name__ == "__main__":
    main()
