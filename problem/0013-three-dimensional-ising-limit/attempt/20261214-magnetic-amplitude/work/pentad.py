"""Check the five-copy polynomial in pentad.md with signed 64-bit integers."""

from itertools import product
from math import comb

import numpy as np


def setup():
    # Coordinates correspond to q^0, q^2, q^3, q^1, q^1.
    spins = np.array(list(product([-1, 1], repeat=5)), dtype=np.int64)
    terminal = np.array(
        [
            [1, -1, -1, 1, 1],
            [1, 1, -1, -1, -1],
            [1, -1, 1, -1, -1],
            [1, -1, -1, -1, -1],
        ],
        dtype=np.int64,
    )
    binomial = np.array([[comb(i, d) for i in range(6)] for d in range(6)])
    agreement = (5 + spins @ spins.T) // 2
    edge = binomial[:, agreement]
    xy = (5 + spins @ terminal.T) // 2
    exponent = np.array(list(product(range(6), repeat=4)))
    fields = np.ones((len(exponent), len(spins)), dtype=np.int64)
    for j in range(4):
        fields *= binomial[exponent[:, j, None], xy[:, j]]
    pinned = np.flatnonzero((spins[:, 3] == 1) & (spins[:, 4] == -1))
    first = spins[:, :3].sum(axis=1)
    average = (spins[:, 3] + spins[:, 4]) // 2
    difference = (spins[:, 3] - spins[:, 4]) // 2
    test = -(first + average)[:, None] + difference[:, None] * first[pinned]
    assert test.shape == (32, 8)
    return edge, test, pinned, np.unique(fields, axis=0), np.unique(fields[:, pinned], axis=0)


def check():
    edge, test, pinned, linear, fixed = setup()
    # A pointwise product contributing to the final contraction has at most
    # three edge factors, one test factor, and three field factors.
    bound = (
        int(edge.max()) ** 3
        * int(abs(test).max())
        * int(linear.sum(axis=1).max()) ** 2
        * int(fixed.sum(axis=1).max())
    )
    assert bound < 2**63
    print("states", len(linear), len(fixed), "bound", bound, flush=True)
    peak = count = zeros = 0
    for i, j in product(range(6), repeat=2):
        # Conditional on the third spin vector, the x and y contractions
        # factor along the two edges to the third vertex.
        raw = (edge[i] * linear[:, None, :]) @ edge[j, :, pinned].T
        for l in range(6):
            block = raw * (test * edge[l, :, pinned].T)
            for b in range(0, len(linear), 16):
                slab = (linear @ block[b : b + 16]) @ fixed.T
                assert slab.dtype == np.int64 and slab.min() >= 0, (i, j, l, b)
                count += slab.size
                zeros += slab.size - int(np.count_nonzero(slab))
                peak = max(peak, int(slab.max()))
    assert count == len(linear) ** 2 * len(fixed) * 6**3
    print("checked", count, "zero", zeros, "max", peak)


if __name__ == "__main__":
    check()
