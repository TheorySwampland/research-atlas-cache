"""Seven-site missing-edge FK coefficients, as in seven.md.

Run with uv run --no-project --with numpy python -B seven.py.
Use --integer to keep even the final matrix products in signed int64.
"""
import argparse
import itertools
import math
import os
import time

for name in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np

Z = np.int64
PAIRS = tuple(itertools.combinations(range(5), 2))
BINOMIAL = np.asarray([[math.comb(i, j) for j in range(5)] for i in range(5)], Z)


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def determinant5(matrices):
    """Leibniz calculation on batches of five-by-five sign matrices."""
    result = np.zeros(len(matrices), Z)
    for p in itertools.permutations(range(5)):
        parity = sum(p[i] > p[j] for i, j in PAIRS)
        result += (-1)**parity * matrices[:, np.arange(5), p].prod(axis=1)
    check(np.all(result % 16 == 0), "cofactor divisibility")
    return result // 16


def primitive(matrix, labels=None):
    """Remove zero columns and duplicates up to a positive scale."""
    gcd = np.gcd.reduce(np.abs(matrix), axis=0)
    indices = np.flatnonzero(gcd)
    if not len(indices):
        return matrix[:, :0], indices
    reduced = np.ascontiguousarray((matrix[:, indices] // gcd[indices]).T)
    seen = {column.tobytes(): j for j, column in enumerate(reduced)}
    keep = np.fromiter(seen.values(), dtype=Z)
    if labels is not None:
        return reduced[keep].T.copy(), labels[indices[keep]]
    return reduced[keep].T.copy(), indices[keep]


def tables():
    points = [(1, *tail) for tail in itertools.product((-1, 1), repeat=4)]
    frames = np.asarray(list(itertools.combinations(points, 6)), Z)
    check(len(frames) == 8008, "frame enumeration")
    normal = np.column_stack([
        (-1)**i * determinant5(np.delete(frames, i, axis=1)) for i in range(6)
    ])
    live = np.any(normal != 0, axis=1)
    frames, normal = frames[live], normal[live]
    check(len(frames) == 7408, "rank check")
    exponent = np.column_stack([
        ((frames[:, :, i] * frames[:, :, j]).sum(axis=1) + 4) // 2
        for i, j in PAIRS
    ])
    check(exponent.min() >= 0 and exponent.max() <= 4, "inner powers")
    endpoint = np.asarray(list(itertools.product(range(5), repeat=5)), Z)
    signs = np.asarray(list(itertools.product((-1, 1), repeat=6)), Z)
    matrix = np.empty((len(frames), len(endpoint)), np.int32)
    for i, frame in enumerate(frames):
        weight = signs @ normal[i]
        active = weight != 0
        degree = (signs[active] @ frame + 4) // 2
        check(degree.min() >= 0 and degree.max() <= 4, "endpoint powers")
        factors = BINOMIAL[degree]
        tensor = factors[:, 0]
        for j in range(1, 4):
            tensor = (tensor[:, :, None] * factors[:, j, None, :]).reshape(len(tensor), -1)
        matrix[i] = (tensor.T @ (factors[:, 4] * weight[active, None])).ravel()
    check(np.abs(matrix).max() == 16956, "endpoint coefficient size")
    matrix, labels = primitive(matrix.astype(np.int16), endpoint)
    check(matrix.shape == (7408, 2764) and np.abs(matrix).max() == 5784, "primitive columns")
    return exponent, matrix, labels


def representatives():
    """Lexicographic maxima of the degree words under permutation of S."""
    edge = {tuple(sorted(e)): k for k, e in enumerate(PAIRS)}
    permutations = [
        [edge[tuple(sorted((p[i], p[j])))] for i, j in PAIRS]
        for p in itertools.permutations(range(5))
    ]
    high = 5**np.arange(9, -1, -1, dtype=Z)
    permuted = [high[np.argsort(p)] for p in permutations]
    tail = np.asarray(list(itertools.product(range(5), repeat=6)), Z)
    for first in itertools.combinations_with_replacement(range(4, -1, -1), 4):
        words = np.empty((len(tail), 10), Z)
        words[:, :4] = first
        words[:, 4:] = tail
        scores = words @ high
        for scale in permuted[1:]:
            keep = words @ scale <= scores
            words, scores = words[keep], scores[keep]
            if not len(words):
                break
        yield from words


def supported(exponent):
    """Binary masks for the lower sets of the frame powers."""
    masks = [[int.from_bytes(np.packbits(col >= k, bitorder="little").tobytes(), "little")
              for k in range(5)] for col in exponent.T]
    total = 0
    live = []
    for word in representatives():
        total += 1
        mask = masks[0][word[0]]
        for i in range(1, 10):
            mask &= masks[i][word[i]]
            if not mask:
                break
        if mask:
            live.append((mask.bit_count(), mask, word))
    check(total == 90005 and len(live) == 45083, "orbit and support counts")
    check(sum(entry[0] for entry in live) == 4863760, "support size check")
    print("Representatives and nonempty supports", total, len(live), flush=True)
    return sorted(live, key=lambda row: row[0], reverse=True)


def verify(exponent, matrix, labels, cases, integer):
    dtype = Z if integer else np.float64
    width = 384
    max_bound = 0
    checks = 0
    start = time.monotonic()
    next_report = start + 45
    for count, (size, mask, word) in enumerate(cases, 1):
        buf = np.frombuffer(mask.to_bytes((len(exponent) + 7) // 8, "little"), np.uint8)
        index = np.flatnonzero(np.unpackbits(buf, bitorder="little")[:len(exponent)])
        weights = BINOMIAL[exponent[index], word].prod(axis=1)
        check(len(index) == size and weights.min() >= 1, "frame selection")
        cols = matrix[index]
        if not np.any((cols.max(axis=1) > 0) & (cols.min(axis=1) < 0)):
            continue
        if size <= 64:
            cols, column_index = primitive(cols)
        else:
            column_index = np.arange(cols.shape[1])
        if not len(column_index):
            continue
        bound = sum(int(d) * int(c)**2
                    for d, c in zip(weights, np.abs(cols).max(axis=1)))
        max_bound = max(max_bound, bound)
        check(bound < 2**53, ("absolute sum bound", word, bound))
        # Every integer multiply-add is exact even in binary64.
        factor = cols.astype(dtype)
        left = np.ascontiguousarray(factor.T * weights)
        length = factor.shape[1]
        for i in range(0, length, width):
            end = min(i + width, length)
            product = left[i:end] @ factor[:, :end]
            if not product.min() >= 0:
                a, b = np.unravel_index(product.argmin(), product.shape)
                ia, ib = i + a, b
                actual = sum(int(d) * int(x) * int(y)
                             for d, x, y in zip(weights, cols[:, ia], cols[:, ib]))
                raise ArithmeticError((word.tolist(), labels[column_index[ia]].tolist(),
                                       labels[column_index[ib]].tolist(), actual))
        checks += length * (length + 1) // 2
        if time.monotonic() >= next_report:
            print("Cases through", count, "of", len(cases), "seconds",
                  round(time.monotonic() - start), "max bound", max_bound, flush=True)
            next_report = time.monotonic() + 45
    print("Checked unordered column pairs", checks, flush=True)
    print("Maximum absolute sum bound", max_bound, flush=True)
    print("All missing-edge coefficients are nonnegative.", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--integer", action="store_true")
    args = parser.parse_args()
    exponent, matrix, labels = tables()
    cases = supported(exponent)
    verify(exponent, matrix, labels, cases, args.integer)


if __name__ == "__main__":
    main()
