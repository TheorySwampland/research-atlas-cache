"""Report magnetic Palm ratios and delete-one-independent-chain standard errors."""
import argparse
from pathlib import Path
import numpy as np


COLUMNS = {
    18: (
        'native', 'trace', 'slab-blind', 'slab-degree', 'large-cube-blind',
        'large-cube-degree', 'base-cube-blind', 'base-cube-degree',
        'uniform-two-degree', 'path-blind', 'path-degree', 'path-fine-only',
        'path-coarse-only', 'whole-K-blind', 'whole-K-degree',
        'whole-K-fine-only', 'whole-K-coarse-only', 'path-hard',
    ),
    8: (
        'native', 'trace', 'path-blind', 'path-sharp', 'path-fine-only',
        'path-coarse-only', 'uniform-two-sharp', 'whole-K-sharp',
    ),
    6: ('native', 'trace', 'path-blind', 'path-sharp', 'path-fine-only', 'path-coarse-only'),
}


def summarize(rows):
    chains = len(rows)
    magnetic_means = rows[:, 4] / rows[:, 3]
    independent_square = ((magnetic_means.sum() ** 2 - magnetic_means @ magnetic_means)
                          / (chains * (chains - 1)))
    score_means = rows[:, 5:] / rows[:, 3, None]
    return score_means.mean(axis=0) / independent_square


def estimates(rows):
    deleted = [summarize(np.delete(rows, j, axis=0)) for j in range(len(rows))]
    return summarize(rows), np.sqrt(len(rows) - 1) * np.std(deleted, axis=0)


def report(data, labels=None):
    if labels is None:
        labels = COLUMNS[data.shape[1] - 5]
    print('W chains', *labels)
    for width in np.unique(data[:, 0]):
        rows = data[data[:, 0] == width]
        if len(rows) < 3:
            raise ValueError('Three independent chain rows per width are required for jackknife errors.')
        if len(np.unique(rows[:, 1])) != len(rows):
            raise ValueError('A chain id is repeated at this width.')
        value, error = estimates(rows)
        print(int(width), len(rows), *(f'{v:.4f}({e:.4f})' for v, e in zip(value, error)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path)
    file = parser.parse_args().file
    with file.open() as stream:
        header = stream.readline()
    labels = [name.removeprefix('sum_') for name in header[1:].split()[5:]] if header.startswith('#') else None
    report(np.loadtxt(file, ndmin=2), labels)
