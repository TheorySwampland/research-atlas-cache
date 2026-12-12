"""Exact integer test of six-site triple residuals. See residual.md.

Run with uv run --no-project --with numpy python -B residual.py.
"""
from itertools import combinations, islice, permutations, product
from math import comb

import numpy as np

Z = np.int64
C = np.array([[comb(i, j) for j in range(8)] for i in range(32)], dtype=Z)
S = np.array([(1, *x) for x in product((-1, 1), repeat=5)], dtype=np.int8)
EDGES = list(combinations(range(6), 2))
A = (0, 1, 2)
OTHERS = [(3, 4, 5), (2, 3, 4), (1, 2, 3)]
SQUARE = [(0, 3), (0, 4), (1, 3), (1, 4)]


def check(condition, text):
    if not condition:
        raise ArithmeticError(text)


def pieces(length):
    iterator = combinations(range(32), length)
    while batch := list(islice(iterator, 50000)):
        yield np.asarray(batch, dtype=np.uint8)


def minors():
    """Store six-row minors divided by 32, indexed in colex order."""
    table = np.empty(comb(32, 6), dtype=np.int16)
    seen = np.zeros(len(table), dtype=bool)
    signed = []
    for p in permutations(range(5)):
        parity = sum(p[i] > p[j] for i, j in combinations(range(5), 2))
        signed.append(((-1)**parity, p))
    for labels in pieces(6):
        rank = C[labels, np.arange(1, 7)].sum(axis=1)
        matrix = S[labels]
        small = ((matrix[:, 1:, 1:] - matrix[:, :1, 1:]) // 2).transpose(1, 2, 0).copy()
        determinant = np.zeros(len(labels), dtype=np.int16)
        for sign, (i, j, k, l, m) in signed:
            determinant += (sign * small[0, i] * small[1, j] * small[2, k]
                            * small[3, l] * small[4, m])
        table[rank] = determinant
        seen[rank] = True
    check(seen.all() and np.abs(table).max() == 5, "six-row determinant table")
    return table


def compositions(count, length):
    return np.asarray([x for x in product(range(count + 1), repeat=length)
                       if sum(x) == count], dtype=Z)


COUNTS = compositions(3, 4)
CODE = 4**np.arange(4)
INDEX = np.full(256, -1, dtype=Z)
INDEX[COUNTS @ CODE] = np.arange(len(COUNTS))


def classes(triple):
    """0 means all equal. At 1, 2, 3 the indicated spin is different."""
    a, b, c = triple
    labels = np.where(S[:, b] == S[:, c], 1, np.where(S[:, a] == S[:, c], 2, 3))
    labels[(S[:, a] == S[:, b]) & (S[:, a] == S[:, c])] = 0
    return labels


def frames():
    table = minors()
    triple_sign = np.asarray([S[:, tag].prod(axis=1) for tag in (A, *OTHERS)], Z)
    class_code = np.asarray([4**classes(tag) for tag in (A, *OTHERS)], Z)
    edge = np.asarray([S[:, i] == S[:, j] for i, j in EDGES]).T
    result = [[] for _ in OTHERS]
    total = 0
    for rows in pieces(7):
        total += len(rows)
        # Move the omitted row backwards from 6 to 0.
        base = C[rows[:, :6], np.arange(1, 7)]
        rank = base.sum(axis=1)
        columns = []
        for j in range(6, -1, -1):
            columns.append(((-1)**j) * table[rank])
            if j:
                rank = rank - base[:, j-1] + C[rows[:, j], j]
        signs = np.stack(columns[::-1], axis=1)
        det = np.array([(signs * column[rows]).sum(axis=1) for column in triple_sign])
        check(not np.any(det % 2), "seven-row divisibility")
        det //= 2
        for t in range(len(OTHERS)):
            active = (det[0] != 0) & (det[t+1] != 0)
            if not active.any():
                continue
            u = rows[active]
            tags = []
            for j in (0, t+1):
                values = class_code[j, u]
                for v in CODE:
                    check(np.all((values == v).any(axis=1)), "absent triple class")
                digits = INDEX[values.sum(axis=1) - CODE.sum()]
                check(digits.min() >= 0, "triple digits")
                tags.append(digits)
            powers = edge[u].sum(axis=1) - 1
            check(0 <= powers.min() and powers.max() <= 5, "edge degree")
            coefficient = det[0, active] * det[t+1, active]
            check(np.abs(coefficient).max() <= 64, "cofactor product")
            result[t].append(np.column_stack((coefficient, *tags, powers)).astype(np.int16))
    check(total == 3365856, "seven-subset count")
    result = [np.vstack(entries) for entries in result]
    check([len(x) for x in result[:2]] == [641024, 641536], "nonzero products")
    print("Frames", total, "nonzero products", *[len(x) for x in result], flush=True)
    return result


def triangle():
    labels = list(map(tuple, compositions(3, 5)))
    expansion = np.zeros((len(labels), len(COUNTS)), dtype=Z)
    for j, (all_equal, n1, n2, n3) in enumerate(COUNTS):
        factors = ([(0, 1, 2, 3, 4)] * all_equal
                   + [(0, 1)] * n1 + [(0, 2)] * n2 + [(0, 3)] * n3)
        for choices in product(*factors):
            key = tuple(choices.count(i) for i in range(5))
            expansion[labels.index(key), j] += 1
    check(expansion.max() == 6 and expansion.shape == (35, 20), "triangle expansion")
    return labels, expansion


def representatives(t):
    """The upper left 2 x 2 cross block is acted on by the square group."""
    for a, b, c, d in product(range(6), repeat=4):
        orbit = ((a, b, c, d), (b, a, d, c), (c, d, a, b), (d, c, b, a),
                 (a, c, b, d), (c, a, d, b), (b, d, a, c), (d, b, c, a))
        if t == 2:
            if (a, b, c, d) == max(orbit[:4]):
                for last in range(6):
                    yield a, b, c, d, last
        elif (a, b, c, d) == max(orbit):
            yield a, b, c, d


def verify(t, records):
    fixed_edges = SQUARE if t != 2 else [(1, 4), (1, 5), (2, 4), (2, 5), (0, 3)]
    excluded = set(combinations(A, 2)) | set(combinations(OTHERS[t], 2)) | set(fixed_edges)
    tail = [e for e in EDGES if e not in excluded]
    check(len(tail) == 5, "tail edges")
    fixed = records[:, [3 + EDGES.index(e) for e in fixed_edges]].astype(Z)
    degree = records[:, [3 + EDGES.index(e) for e in tail]].astype(Z)
    index = degree @ (6**np.arange(5))
    factor = records[:, 0].astype(Z)
    labels, expansion = triangle()
    binomial = C[:6, :6]
    keys = list(representatives(t))
    checked = 0
    scale = binomial.max(axis=1)
    bound = int((np.abs(factor) * scale[fixed].prod(axis=1)
                 * scale[degree].prod(axis=1)).sum()) * 6**2
    check(len(records) * 64 * 10**10 < 2**63 and
          0 < bound < 2**63, "signed int64 bound")
    for key in keys:
        partial = factor.copy()
        for i, k in enumerate(key):
            partial *= binomial[fixed[:, i], k]
        live = partial != 0
        if not live.any():
            continue
        array = np.zeros((6**5, 20, 20), dtype=Z)
        positions = (index[live], records[live, 1], records[live, 2])
        np.add.at(array, positions, partial[live])
        for j in range(5):
            array = (binomial.T @ array.reshape(6**(4-j), 6, -1)).reshape(6**5, 20, 20)
        # If all entries of one slice are already nonnegative, the two
        # triangle matrices preserve this and need not be multiplied.
        need = np.flatnonzero((array < 0).any(axis=(1, 2)))
        checked += len(need)
        for start in range(0, len(need), 256):
            block = need[start:start+256]
            result = expansion @ array[block] @ expansion.T
            if result.min() < 0:
                r, i, j = np.unravel_index(result.argmin(), result.shape)
                tailword = (block[r] // 6**np.arange(5)) % 6
                raise ArithmeticError((t, key, tailword, labels[i], labels[j], result[r, i, j]))
    print("Intersection", t, "representatives", len(keys), "signed slices", checked,
          "absolute bound", bound, flush=True)


if __name__ == "__main__":
    for t, records in enumerate(frames()):
        verify(t, records)
    print("All coefficients are nonnegative.")
