"""Estimate magnetic ratios using different-chain denominator products and a chain jackknife."""
import sys
from pathlib import Path

import numpy as np


def ratios(rows):
    count = rows[:, 3]
    source = rows[:, 4] / count
    n = len(rows)
    denominator = (source.sum() ** 2 - source @ source) / (n * (n - 1))
    means = (rows[:, 5:] / count[:, None]).mean(axis=0) / denominator
    if rows.shape[1] == 18:
        r, p0, c0, a1, uniform, pilot, s25, s50, s75, finite, b, raw, active = means
        return np.array([c0, a1, uniform, pilot, finite, s25, s50, s75, p0, 2*r-b, raw])
    r, p0, b, c0, *more = means
    levels, residual = more[:-1], more[-1]
    gain = sum(levels)
    return np.array([c0, 2*levels[0], gain, residual, 2*r-b-gain, p0, *levels])


def estimates(rows):
    assert len(set(rows[:, 1])) == len(rows) >= 3
    full = ratios(rows)
    leave_one = np.array([ratios(np.delete(rows, j, axis=0)) for j in range(len(rows))])
    return full, np.sqrt(len(rows)-1) * leave_one.std(axis=0)


if __name__ == "__main__":
    for file in sys.argv[1:]:
        data = np.loadtxt(file, ndmin=2)
        assert data.shape[1] in (17, 18), f"unexpected columns in {file}"
        print(Path(file).name)
        if data.shape[1] == 18:
            print("W c0 a1 uniform pilot_tangent pilot_finite stability25 stability50 stability75 direct pure_cap unsigned_c0")
        else:
            print("W c0 a1 seven residual cap direct batch1 batch2 batch3 batch4 batch5 batch6 batch7")
        for width in sorted(set(data[:, 0])):
            means, errors = estimates(data[data[:, 0] == width])
            print(int(width), *(f"{x:.6f}({err:.6f})" for x, err in zip(means, errors)))
