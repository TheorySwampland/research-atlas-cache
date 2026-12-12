"""Integer certificate for the missing-edge inverse inequality in six spins.

Run with uv run --no-project python -B certificate.py.
No third-party package is needed.
"""

from itertools import combinations, permutations, product
from math import comb, prod


def determinant(rows):
    """Leibniz formula in Python integers."""
    size = len(rows)
    answer = 0
    for p in permutations(range(size)):
        inversions = sum(p[i] > p[j] for i, j in combinations(range(size), 2))
        answer += (-1) ** inversions * prod(row[k] for row, k in zip(rows, p))
    return answer


def coefficient_row(exponents):
    """Coefficients of the tensor product of (1+v)^((e+3)/2)."""
    result = [1]
    for e in exponents:
        assert e in (-3, -1, 1, 3)
        result = [x * comb((e + 3) // 2, d) for x in result for d in range(4)]
    return result


def vectors():
    signs = (-1, 1)
    orientation = [(1, *tail) for tail in product(signs, repeat=3)]
    endpoints, interior = [], []
    for subset in combinations(orientation, 5):
        cofactors = [
            (-1) ** i * determinant(subset[:i] + subset[i + 1 :])
            for i in range(5)
        ]
        if not any(cofactors):
            continue
        edge_exponents = [
            sum(s[i] * s[j] for s in subset) for i, j in combinations(range(4), 2)
        ]
        interior.append(coefficient_row(edge_exponents))
        row = [0] * 4**4
        for eps in product(signs, repeat=5):
            c = sum(x * y for x, y in zip(cofactors, eps))
            if not c:
                continue
            edge_exponents = [sum(x * y for x, y in zip(col, eps)) for col in zip(*subset)]
            for i, value in enumerate(coefficient_row(edge_exponents)):
                row[i] += c * value
        endpoints.append(row)
    return sorted(set(zip(*endpoints))), sorted(set(zip(*interior)))


def bounds(rows):
    return max(abs(x) for row in rows for x in row)


def main():
    endpoints, interior = vectors()
    size = len(endpoints[0])
    assert (size, len(endpoints), len(interior)) == (56, 158, 1137)
    # One radix digit per distinct interior column. The offset is half
    # a digit. The absolute bound guarantees zero carries or borrows.
    bound = size * bounds(endpoints)**2 * bounds(interior)
    width = bound.bit_length() + 1
    guard = sum(1 << (width * i + width - 1) for i in range(len(interior)))
    packed = [sum(x << (width * i) for i, x in enumerate(r)) for r in zip(*interior)]
    count = 0
    for i, x in enumerate(endpoints):
        for y in endpoints[:i + 1]:
            value = guard + sum(a * b * t for a, b, t in zip(x, y, packed))
            if value & guard != guard:
                raise ArithmeticError((x, y))
            count += len(interior)
    print("Subsets, endpoint columns, interior columns:", size, len(endpoints), len(interior))
    print("Absolute bound, digit width:", bound, width)
    print("Nonnegative coefficients after grouping and symmetry:", count)


if __name__ == "__main__":
    main()
