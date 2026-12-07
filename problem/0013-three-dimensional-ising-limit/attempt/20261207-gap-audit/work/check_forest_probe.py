"""Report matched forest-transfer ratios, using independent chains for the denominator."""
import argparse
from pathlib import Path
import numpy as np

ROUNDS = 6
STAGE_NAMES = ('lower', 'upper', 'rank', 'alive')
FINAL_NAMES = ('physical', 'independent', 'distance0', 'distance1')
PATHS = ('trace', 'edit')


def columns():
    labels = ['W', 'chain', 'burn', 'sweeps', 'S', 'native', 'physicalFK', 'axialSharp']
    for path in PATHS:
        for layer in range(ROUNDS):
            labels.extend(f'{path}{layer}_{name}' for name in STAGE_NAMES)
    for path in PATHS:
        labels.extend(f'{path}_{name}' for name in FINAL_NAMES)
    return labels


def summarize(rows):
    labels = columns()
    means = (rows[:, 4:] / rows[:, 3, None]).mean(axis=0)
    G = rows[:, 4] / rows[:, 3]
    n = len(G)
    square = (G.sum()**2 - G @ G) / (n * (n - 1))
    result = {}
    for label, mean in zip(labels[5:], means[1:]):
        norm = G.mean() if label.endswith(('_rank', '_alive')) else square
        result[label] = mean/norm
    result['blind_saving'] = result['edit_independent'] - result['edit_physical']
    result['edit_cost'] = result['edit_physical'] - result['trace_physical']
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path)
    parser.add_argument('--all', action='store_true')
    args = parser.parse_args()
    data = np.loadtxt(args.file, ndmin=2)
    if data.shape[1] != len(columns()):
        raise ValueError('Unexpected number of columns')
    for width in sorted(set(data[:, 0])):
        rows = data[data[:, 0] == width]
        n = len(rows)
        if n < 3 or len(set(rows[:, 1])) != n:
            raise ValueError('Expected at least three distinct chains')
        values = summarize(rows)
        deleted = [summarize(np.delete(rows, j, axis=0)) for j in range(n)]
        keys = values if args.all else ('trace_physical', 'edit_physical',
            'edit_independent', 'blind_saving', 'edit_cost', 'edit_distance0',
            'trace0_upper', 'trace3_upper', 'edit3_upper', 'edit5_upper')
        print(f'W={int(width)} chains={n}')
        for key in keys:
            se = np.sqrt(n-1)*np.std([d[key] for d in deleted])
            print(f'  {key:20} {values[key]:.5f} ({se:.5f})')


if __name__ == '__main__':
    main()
