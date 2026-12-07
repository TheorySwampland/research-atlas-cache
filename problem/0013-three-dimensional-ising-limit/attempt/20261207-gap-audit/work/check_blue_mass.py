"""Report uncolored factorial-moment and clipping bounds from independent chains."""
from pathlib import Path
import sys
import numpy as np


def estimates(chains):
    n = chains[:, 3].sum()
    sums = chains.sum(axis=0) / n
    leg = sums[13]
    factorial = sums[19]
    clipped_colored = 8 * (sums[9] ** 2 - sums[10])
    clipped_uncolored = 8 * (sums[15] ** 2 - sums[16])
    return np.array([leg, factorial / leg**2, 2*leg**2 - 4*factorial,
                     clipped_uncolored, clipped_colored])


def jackknife(rows):
    total = estimates(rows)
    values = np.array([estimates(np.delete(rows, i, axis=0)) for i in range(len(rows))])
    return total, np.sqrt(len(rows)-1) * values.std(axis=0)


def main():
    default = Path(__file__).resolve().parent.parent / 'output' / 'blue-mass-chain.tsv'
    rows = np.loadtxt(sys.argv[1] if len(sys.argv)>1 else default, ndmin=2)
    assert rows.shape[1] == 22
    for width in sorted(set(rows[:, 0])):
        at_width = rows[rows[:, 0] == width]
        for window, name in enumerate(['XY', 'FF', 'XX']):
            samples = at_width[(at_width[:, 5] == window) & (at_width[:, 6] == 1)]
            assert len(samples) == len(set(samples[:, 1])) == 8
            assert np.all(samples[:, 3] > 0) and np.all(samples[:, 19] >= -1e-12)
            values, errors = jackknife(samples)
            print(f'W={int(width)} {name}', end=' ')
            for key, value, error in zip(['G/v','B2/G²','factorial','balanced','colored'],
                                         values, errors):
                print(f'{key}={value:.7f}({error:.7f})', end=' ')
            print()


if __name__ == '__main__':
    main()
