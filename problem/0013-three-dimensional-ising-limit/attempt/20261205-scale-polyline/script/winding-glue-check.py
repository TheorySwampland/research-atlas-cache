"""Exact FK-sector and signed-boundary Ising sums without cluster contraction."""

from fractions import Fraction
from itertools import product
import json
import math
from pathlib import Path


HERE = Path(__file__).resolve().parent
AMPLITUDES = [(1, 1, 1, 1)] + [tuple(2 if i == c else 0 for i in range(4)) for c in range(4)]
PAIRS = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))


def reduce(basis, value):
    for pivot, row in basis.items():
        if value >> pivot & 1:
            value ^= row
    return value


def insert(basis, value):
    rest = reduce(basis, value)
    if not rest:
        return basis
    pivot = rest.bit_length() - 1
    # Iteration order is descending, as required for bit-vector reduction.
    return dict(sorted({**basis, pivot: rest}.items(), reverse=True))


def original(vertices, edges, marks, twist):
    z = 0
    pair = [0] * 6
    f = 0
    for spin in product((-1, 1), repeat=vertices):
        w = math.prod(3 if spin[a] * spin[b] == (-1)**((phase & twist).bit_count()) else 2
                      for a, b, phase in edges)
        z += w
        for p, (a, b) in enumerate(PAIRS):
            pair[p] += w * spin[marks[a]] * spin[marks[b]]
        f += w * math.prod(spin[mark] for mark in marks)
    k = sum(Fraction(pair[i] * pair[5-i], z*z) for i in range(3)) - Fraction(f, z)
    return z, k


def clusters(vertices, edges, marks):
    variables = 4 * vertices
    partition = Fraction(0)
    sectors = [Fraction(0)] * 8
    twists = [Fraction(0)] * 8
    rank_count = [Fraction(0)] * 4
    for profile in product(AMPLITUDES, repeat=vertices):
        active = sum(v > 0 for a in profile for v in a)
        undressed, extended = {}, {}
        for site, amplitudes in enumerate(profile):
            if amplitudes != (1, 1, 1, 1):
                continue
            row = sum(1 << (color * vertices + site) for color in range(4))
            undressed = insert(undressed, row)
            extended = insert(extended, row)
        endpoints = sum(1 << (color * vertices + marks[color]) for color in range(4))
        endpoint_mass = math.prod(profile[marks[color]][color] for color in range(4))
        bond_data = []
        sum_magnitude = 0
        for a, b, phase in edges:
            for color in range(4):
                magnitude = profile[a][color] * profile[b][color]
                if magnitude:
                    row = (1 << (color * vertices + a)) ^ (1 << (color * vertices + b))
                    bond_data.append((row, row | (phase << variables), Fraction(3, 2)**magnitude - 1))
                    sum_magnitude += magnitude
        if sum_magnitude % 2:
            raise ArithmeticError("unexpected irrational prefactor")
        prefactor = Fraction(2, 3)**(sum_magnitude // 2)

        def visit(index, old, aug, weight):
            nonlocal partition
            if index != len(bond_data):
                row, row_aug, occupied = bond_data[index]
                visit(index + 1, old, aug, weight)
                visit(index + 1, insert(old, row), insert(aug, row_aug), weight * occupied)
                return
            q = weight * (1 << (active - len(old)))
            delta = len(aug) - len(old)
            kernel = [h for h in range(8) if not reduce(aug, h << variables)]
            if len(kernel) != 1 << delta:
                raise ArithmeticError("wrong cardinality of geometric winding subgroup")
            partition += q
            rank_count[delta] += q
            for t in range(8):
                if all((h & t).bit_count() % 2 == 0 for h in kernel):
                    twists[t] += q
            if endpoint_mass and not reduce(old, endpoints):
                carry = [h for h in range(8) if not reduce(aug, endpoints | (h << variables))]
                if len(carry) != len(kernel):
                    raise ArithmeticError("wrong cardinality of source affine coset")
                for h in carry:
                    sectors[h] += 4 * endpoint_mass * q / (1 << delta)

        visit(0, undressed, extended, prefactor)
    return partition, [x / partition for x in sectors], [x / partition for x in twists], rank_count


def compare(vertices, edges, marks):
    raw, spectrum, zratios, ranks = clusters(vertices, edges, marks)
    actual = [original(vertices, edges, marks, twist) for twist in range(8)]
    z0, k0 = actual[0]
    expected_z = [Fraction(z, z0)**4 for z, k in actual]
    signed = [expected_z[t] * actual[t][1] for t in range(8)]
    expected_sectors = [
        sum((-1)**((t & h).bit_count()) * signed[t] for t in range(8)) / 8
        for h in range(8)
    ]
    if raw != Fraction(z0**4, 36**len(edges)) or zratios != expected_z or spectrum != expected_sectors:
        raise ArithmeticError("charged FK quantities disagree with exact signed-boundary Ising sums")
    mean_z = sum(zratios) / 8
    if sum(spectrum) != k0 or mean_z != sum(x / 2**i for i, x in enumerate(ranks)) / raw:
        raise ArithmeticError("exact sourced or source-free sector sum is wrong")
    return {
        "native_K": str(k0),
        "sectors": list(map(str, spectrum)),
        "twisted_partition_ratios": list(map(str, zratios)),
        "average_partition_ratio": str(mean_z),
        "rank_probabilities": [str(x/raw) for x in ranks],
    }


def main():
    cases = (
        ("three-edge-cycle", 3, [(0, 1, 1), (1, 2, 2), (2, 0, 4)], (0, 1, 2, 0)),
        ("four-parallel-bonds", 2, [(0, 1, 0), (0, 1, 1), (0, 1, 2), (0, 1, 4)], (0, 1, 0, 1)),
    )
    result = {label: compare(n, edges, marks) for label, n, edges, marks in cases}
    out = HERE.parent / "output" / "raw" / "winding-glue" / "small-graph.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print("All eight source sectors and twisted partition ratios agree exactly on both rational-coupling fixtures.")


if __name__ == "__main__":
    main()
