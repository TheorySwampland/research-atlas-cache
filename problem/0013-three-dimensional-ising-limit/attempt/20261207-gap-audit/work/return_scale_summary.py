"""Whole-chain jackknife for the three scale-dependent returns on the same five-box law."""
import sys
import numpy as np


def summarize(rows):
    means = rows[:, 5:] / rows[:, 3, None]
    variance = means[:, 0]
    norm = (variance.sum()**2 - variance @ variance)/(len(rows)*(len(rows)-1))
    values = means.mean(axis=0)
    return np.r_[values[3:6]/norm, (values[4]-values[3])/norm, values[6:]/values[1]]


if __name__ == '__main__':
    rows = np.loadtxt(sys.argv[1])
    if len(sys.argv) > 2:
        ref = np.loadtxt(sys.argv[2])
        table = {(int(v[0]), int(v[1])): v for v in ref}
        ref = np.array([table[int(v[0]), int(v[1])] for v in rows])
        np.testing.assert_array_equal(rows[:, :8], ref[:, :8])
        np.testing.assert_allclose(rows[:, 8], ref[:, 11], rtol=2e-14, atol=0)
    print('# W uniform tree mixed tree_minus_uniform shells external external1 external2 external3; each entry is value (one SE)')
    for width in sorted(set(rows[:, 0])):
        group = rows[rows[:, 0] == width]
        value = summarize(group)
        jack = np.array([summarize(np.delete(group, i, axis=0)) for i in range(len(group))])
        error = np.sqrt(len(group)-1)*jack.std(axis=0)
        print(int(width), ' '.join(f'{v:.7g}({s:.3g})' for v,s in zip(value,error)))
