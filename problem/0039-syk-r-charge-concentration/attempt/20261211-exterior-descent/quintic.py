"""Exact small exterior minors over F_1009 for the nine-variable lemma.

Run with uv run quintic.py.  Vertices are 0,...,8 with their cyclic weights.
"""
from itertools import combinations

prime = 1009
n = 9


def basis(k, i):
    return [a for a in combinations(range(n), k) if sum(a) % n == i % n]


def form(k, i, seed):
    return {a: pow(j + seed, 11, prime) for j, a in enumerate(basis(k, i), 1)}


def block(left, source, target, sign=1):
    out = []
    for b in target:
        row = []
        for a in source:
            if not set(a) <= set(b):
                row.append(0)
                continue
            f = tuple(x for x in b if x not in a)
            value = sign * left.get(f, 0)
            inversions = sum(x > y for x in f for y in a)
            row.append((-1)**inversions * value % prime)
        out.append(row)
    return out


def system(sources, equations):
    matrix = []
    for target, entries in equations:
        parts = [block(entries.get(j, {}), source, target)
                 for j, source in enumerate(sources)]
        matrix += [sum(row, []) for row in zip(*parts)]
    return matrix


def minor(matrix):
    """Rank and determinant of the pivot minor in pivot order."""
    a = [row.copy() for row in matrix]
    rank, det = 0, 1
    for j in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][j] % prime), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        value = a[rank][j]
        det = det * value % prime
        inv = pow(value, -1, prime)
        for i in range(rank + 1, len(a)):
            factor = a[i][j] * inv % prime
            if factor:
                a[i] = [(u - factor*v) % prime for u, v in zip(a[i], a[rank])]
        rank += 1
    return rank, det


C = form(5, 0, 2)
L = form(2, 0, 27)
R = form(2, 1, 41)
S = form(2, -1, 73)


def matrices(i):
    x = lambda k, b=0: basis(k, i+b)
    yield "strong", block(C, x(2), x(7))
    yield "joint", system([x(4), x(1), x(1, 1)], [
        (x(9), {0:C}), (x(6), {0:L, 1:C}), (x(6, 1), {0:R, 2:C})])
    yield "quotient", system([x(3), x(3, 1), x(3, -1), x(0, 1), x(0, -1)], [
        (x(8), {0:C}), (x(8, 1), {1:C}), (x(8, -1), {2:C}),
        (x(5, 1), {0:R, 1:L, 3:C}), (x(5, -1), {0:S, 2:L, 4:C})])


def first_order():
    # The joint map at C has exactly one unpivoted column, in weight 1.
    # The coefficient C1 of weight -1 connects this block to weight 0.
    m0 = list(matrices(0))[1][1]
    m1 = list(matrices(1))[1][1]
    C1 = form(5, -1, 96)
    d = system([basis(4, 1), basis(1, 1), basis(1, 2)], [
        (basis(9, 0), {0:C1}), (basis(6, 0), {1:C1}),
        (basis(6, 1), {2:C1})])
    return ([row + v for row, v in zip(m0, d)] +
            [[0] * len(m0[0]) + row for row in m1])


def verify():
    assert all(prime % k for k in range(2, 32))
    expected = {
        "strong": [304, 463, 723, 120, 390, 619, 889, 286, 546],
        "joint": [812, 334, 998, 965, 732, 268, 359, 950, 464],
        "quotient": [78, 847, 171, 923, 884, 902, 804, 533, 2],
    }
    for i in range(9):
        for name, matrix in matrices(i):
            rank, det = minor(matrix)
            missing = int(name == "joint" and i == 1)
            assert rank == len(matrix[0]) - missing
            assert det == expected[name][i] != 0
            print(i, name, len(matrix[0]), len(matrix), rank, det)
    assert minor(first_order()) == (32, 214)
    print("first-order injection", 32, 214)


if __name__ == "__main__":
    verify()
