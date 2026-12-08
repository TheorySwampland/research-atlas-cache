"""Exact certificates for the Ising plaquette with exterior wiring."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, prod


CORNERS = ((0, 0), (1, 0), (0, 1), (1, 1))
BONDS = ((0, 1), (2, 3), (0, 2), (1, 3))
DIAGONALS = ((0, 3), (1, 2))
# Corner rows, character columns (0, q, n, d), in the paper's convention.
CHARACTERS = ((1, -1, -1, 1), (1, 1, -1, -1), (1, -1, 1, -1), (1, 1, 1, 1))
CHARACTER_PAIRS = ((0, 3), (1, 2))
MATRIX_ENTRIES = tuple(product(range(2), repeat=2))
DEGREE = 12


def partition_orbit(partition):
    """Keep all eight images, including multiplicities of symmetric partitions."""
    for swap_axes, flip_x, flip_y in product(range(2), repeat=3):
        image = []
        for x, y in CORNERS:
            if swap_axes:
                x, y = y, x
            point = (1 - x if flip_x else x, 1 - y if flip_y else y)
            image.append(partition[CORNERS.index(point)])
        yield image


def connected(partition, open_bonds, first, second):
    components = list(partition)
    for edge, (left, right) in enumerate(BONDS):
        if open_bonds & (1 << edge):
            old, new = components[right], components[left]
            components = [new if label == old else label for label in components]
    return components[first] == components[second]


def magnetic_leg(root, odd_bonds):
    """Return the singleton (or missing singleton) corner and its M sign."""
    sources = 1 << root
    for edge, (left, right) in enumerate(BONDS):
        if odd_bonds & (1 << edge):
            sources ^= (1 << left) | (1 << right)
    if sources.bit_count() == 1:
        return sources.bit_length() - 1, 1
    return (15 ^ sources).bit_length() - 1, -1


@lru_cache(None)
def monomial(power, minus_power, plus_power):
    """Coefficients of t^power (1-t)^minus_power (1+t)^plus_power."""
    coefficients = [0] * (DEGREE + 1)
    for i in range(minus_power + 1):
        for j in range(plus_power + 1):
            coefficients[power + i + j] += (
                (-1) ** i * comb(minus_power, i) * comb(plus_power, j)
            )
    return coefficients


def character_blocks(partition):
    """Polynomial numerators indexed by character pair and the V,M matrix entry."""
    orbit = tuple(partition_orbit(partition))
    terms = {
        (block, row, col): Counter()
        for block in range(len(CHARACTER_PAIRS))
        for row, col in MATRIX_ENTRIES
    }
    for diagonal, (first, second) in enumerate(DIAGONALS):
        for support in range(16):
            if connected(range(4), support, first, second):
                continue
            orbit_weight = (-1) ** diagonal * sum(
                connected(image, support, first, second) for image in orbit
            )
            if orbit_weight == 0:
                continue
            size = support.bit_count()
            submasks = [mask for mask in range(16) if mask & ~support == 0]
            for red, blue in product(submasks, repeat=2):
                left, left_sign = magnetic_leg(first, red)
                right, right_sign = magnetic_leg(second, blue)
                power = 2 * size - (red ^ blue).bit_count()
                for block, (u, v) in enumerate(CHARACTER_PAIRS):
                    for row, col in MATRIX_ENTRIES:
                        # The two summands give the two placements of the far ends.
                        forward = CHARACTERS[left][u] * CHARACTERS[right][v]
                        forward *= left_sign ** row * right_sign ** col
                        reverse = CHARACTERS[right][u] * CHARACTERS[left][v]
                        reverse *= right_sign ** row * left_sign ** col
                        shift = 2 * (col - row) if block == 0 else 0
                        powers = (power, 6 - size + shift, 6 - size - shift)
                        terms[block, row, col][powers] += orbit_weight * (forward + reverse)

    return {
        entry: [
            sum(weight * monomial(*powers)[k] for powers, weight in counts.items())
            for k in range(DEGREE + 1)
        ]
        for entry, counts in terms.items()
    }


def interval_matrix():
    """Clear the denominator in t=(200+253x)/(1000+1000x) for x >= 0."""
    matrix = []
    for n in range(DEGREE + 1):
        row = []
        for k in range(DEGREE + 1):
            # Coefficient of x^n in (200+253x)^k (1000+1000x)^(12-k).
            weight = sum(
                comb(k, j) * 200 ** (k - j) * 253 ** j * comb(DEGREE - k, n - j)
                for j in range(max(0, n - DEGREE + k), min(k, n) + 1)
            )
            row.append(weight * 1000 ** (DEGREE - k))
        matrix.append(row)
    return matrix


def verify_partition(partition, bound, matrix):
    blocks = character_blocks(partition)
    denominator = [64 * coefficient for coefficient in monomial(0, 6, 6)]
    for a, h in product((Fraction(0), Fraction(1, 2)), (0, 1)):
        weights_a, weights_h = (1 - a, a), (1 - h, h)
        block_0d = [
            sum(
                weights_a[row] * weights_h[col] * blocks[0, row, col][k]
                for row, col in MATRIX_ENTRIES
            )
            for k in range(DEGREE + 1)
        ]
        for index in range(3):
            # A quadratic in b is bounded by its three Bernstein coefficients.
            entries = [(row, col) for row, col in MATRIX_ENTRIES if row + col == index]
            difference = []
            for k in range(DEGREE + 1):
                total = sum(blocks[1, row, col][k] for row, col in entries)
                bernstein = Fraction(total, len(entries))
                difference.append(bernstein - block_0d[k] - bound * denominator[k])
            for transform in matrix:
                assert sum(x * y for x, y in zip(transform, difference)) < 0


def exterior_walk_count(length):
    face = {(x, y, 0) for x, y in CORNERS}
    start, end = (0, 0, 0), (1, 0, 0)
    steps = [
        step for step in product(range(-1, 2), repeat=3) if sum(map(abs, step)) == 1
    ]

    def visit(site, remaining, seen):
        if site == end:
            return int(remaining == 0)
        if sum(abs(x - y) for x, y in zip(site, end)) > remaining:
            return 0
        count = 0
        for step in steps:
            neighbor = tuple(x + dx for x, dx in zip(site, step))
            if neighbor in seen or (site in face and neighbor in face):
                continue
            count += visit(neighbor, remaining - 1, seen | {neighbor})
        return count

    return visit(start, length, {start})


LAYER_BONDS = [(3 * y + x, 3 * y + x + 1) for y in range(3) for x in range(2)]
LAYER_BONDS.extend((site, site + 3) for site in range(6))
STATES = [tuple(1 - 2 * ((mask >> i) & 1) for i in range(9)) for mask in range(512)]


def cube_partition_ratio(numerator):
    """Transfer over the three layers of the free cube at t=numerator/1000."""
    def layer_weight(spins, flipped):
        return prod(
            1000 + numerator * spins[i] * spins[j] * (-1 if (i, j) in flipped else 1)
            for i, j in LAYER_BONDS
        )

    transfer = [layer_weight(spins, ()) for spins in STATES]
    for bit in range(9):
        for first in range(512):
            if first & (1 << bit):
                continue
            second = first ^ (1 << bit)
            left, right = transfer[first], transfer[second]
            transfer[first] = (1000 + numerator) * left + (1000 - numerator) * right
            transfer[second] = (1000 - numerator) * left + (1000 + numerator) * right

    def partition(flipped):
        return sum(
            weight ** 2 * layer_weight(spins, flipped)
            for weight, spins in zip(transfer, STATES)
        )

    single = partition({(3, 4)})
    triple = partition({(3, 4), (4, 5), (1, 4)})
    return Fraction(single * triple, partition(()) ** 2)


def verify_gap_interval(index):
    cap = cube_partition_ratio(index)
    t = Fraction(index + 1, 1000)
    p0 = t ** 2
    even_weight = p0 / (1 - p0)
    odd_mark = p0 ** 2 / (1 + p0 ** 2)
    p = 1 - (1 - p0) * (1 - odd_mark) ** 2
    tail = 6 * 5 ** 8 * p ** 9 / (1 - 25 * p ** 2)
    cost = Fraction(4, 3) * (3 * p ** 3 + 27 * p ** 5 + 340 * p ** 7 + tail)
    gap = 1 - cap * (1 / (1 - even_weight) + cost)
    assert gap > max(Fraction(1, 100), (1 - cap) / 5)


if __name__ == "__main__":
    transform = interval_matrix()
    for partition in ((0, 0, 1, 2), (0, 0, 1, 1)):
        verify_partition(partition, Fraction(1, 3), transform)
    for partition in ((0, 1, 2, 0), (0, 1, 1, 0), (0, 0, 0, 1), (0, 0, 0, 0)):
        verify_partition(partition, Fraction(-1, 5), transform)
    assert [exterior_walk_count(k) for k in (3, 5, 7)] == [3, 27, 340]
    for index in range(200, 253):
        verify_gap_interval(index)
    print("Verified six partition bounds, three path counts and 53 coupling intervals.")
