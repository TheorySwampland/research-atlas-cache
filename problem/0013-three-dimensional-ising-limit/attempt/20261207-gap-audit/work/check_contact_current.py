"""Reconstruct table estimates and jackknife standard errors from batch sufficient statistics."""
import csv
from collections import defaultdict
from pathlib import Path
import sys

import numpy as np


def load(path):
    result = defaultdict(list)
    with path.open() as stream:
        for r in csv.DictReader(stream, delimiter='\t'):
            cols = [np.fromstring(r[key], sep=',') for key in
                    ('accepted', 'mass', 'one', 'two', 'split', 'zero') if r[key] != '-']
            sweeps = np.full_like(cols[0], int(r['sweeps']))
            chain = np.column_stack([sweeps, *cols])
            result[r['mode'], int(r['W']), int(r['k']), int(r['wing'])].append(chain)
    return result


def summary(chains, multiplier=1):
    """Two blocking levels; four chains, equal lengths within a group."""
    batches = np.concatenate(chains, axis=0)
    total = batches.sum(axis=0)

    def observable(a):
        mass = multiplier * a[2] / a[0]
        if len(a) == 3:
            return np.array([mass])
        # Accepted free-law mass prices all conditional means.
        return np.r_[mass, a[3:] / a[2], multiplier * a[4] / a[0]]

    def jackknife(blocks):
        estimates = np.array([observable(total-block) for block in blocks])
        return estimates.std(axis=0) * np.sqrt(len(blocks)-1)

    chainsums = [q.sum(axis=0) for q in chains]
    se = np.maximum(jackknife(chainsums), jackknife(batches))
    return int(total[1]), observable(total), se


def main(data):
    print('mode W (padding, if applicable) accepted estimate+/-estimated_SE')
    native = {}
    for w in sorted({g[1] for g in data}):
        values = []
        for (mode, width, k, wing), v in sorted(data.items()):
            if mode == 'native' and width == w:
                mult = 1 if w == 2 else min(k-2*w-3, 4*w+3-k)
                values.append(summary(v, mult))
        if not values:
            continue
        hits = sum(t[0] for t in values)
        val = sum(t[1][0] for t in values)
        err = np.linalg.norm([t[2][0] for t in values])
        native[w] = val, err
        print(f'native {w} {hits} {val:.7f}+/-{err:.7f}')
    for (mode, w, k, wing), chains in sorted(data.items()):
        if mode == 'native':
            continue
        mult = w*w if wing == -1 else 1
        hits, val, se = summary(chains, mult)
        estimates = ' '.join(f'{v:.7f}+/-{e:.7f}' for v, e in zip(val, se))
        print(f'{mode} {w} {wing} {hits} {estimates}')
        if mode == 'released':
            denominator, ed = native[w]
            ratio = val[0] / denominator
            er = ratio * np.hypot(se[0]/val[0], ed/denominator)
            print(f'released/native {w} {ratio:.5f}+/-{er:.5f}')


if __name__ == '__main__':
    default = Path(__file__).resolve().parents[1]/'output'/'contact-current-batch.tsv'
    main(load(Path(sys.argv[1]) if len(sys.argv)>1 else default))
