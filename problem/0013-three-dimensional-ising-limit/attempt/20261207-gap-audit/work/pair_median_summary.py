"""Aggregate original magnetic weights; delete one independent whole chain at a time."""
import argparse
import numpy as np

BASE = ('nmin nmed nmax score small4 small8 small16 same_sites pure_sites '
        'joint_sites joint_hit joint_size joint_radius rmed').split()
FAR = ('distinct same pure same_without_pure three_pure joint '
       'same_sites pure_sites assisted_sites joint_sites joint_fraction').split()
L = 'lmin lmed lmax inverse_lmed inverse_nmed lmed4 lmed8'.split()
LABELS = BASE + [f'{k}_{r}' for r in (16, 8) for k in FAR] + L
HEADER = 'W chain warm samples nonzero sumG H H2 ' + ' '.join(LABELS)


def estimates(d):
    each = d[:, 5:] / d[:, 3, None]
    g = each[:, 0]
    norm = (g.sum()**2 - g@g) / (len(d)*(len(d)-1))
    h = each[:, 1].mean()
    score = each[:, 3:].mean(axis=0) / h
    assert len(score) == len(LABELS)
    return np.array([h/norm, h*score[3]/norm, *score])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('chain')
    ap.add_argument('--check-mother', help='verify identical sample normalization and weights')
    opt = ap.parse_args()
    data = np.loadtxt(opt.chain)
    if opt.check_mother:
        old = np.loadtxt(opt.check_mother)
        old_index = {(row[0], row[1]): row[:8] for row in old}
        overlap = [row for row in data if (row[0], row[1]) in old_index]
        assert overlap, 'no common source chains'
        for row in overlap:
            np.testing.assert_array_equal(row[:8], old_index[row[0], row[1]])
        print(f'# Original weighting fields match bit-for-bit in {len(overlap)} shared chains.')
    print('# W  observable  value  whole-chain-jackknife_se')
    for w in np.unique(data[:, 0]):
        d = data[data[:, 0] == w]
        assert len(set(d[:, 1])) == len(d) >= 3
        ess = (d[:, 6]/d[:, 3]).sum()**2 / (d[:, 7]/d[:, 3]**2).sum()
        print(f'# W={int(w)} raw_weight_ESS={ess:.4f} chains={len(d)}')
        vals = estimates(d)
        dels = [estimates(np.delete(d, i, axis=0)) for i in range(len(d))]
        se = np.std(dels, axis=0) * np.sqrt(len(d)-1)
        for k, v, e in zip(['T_over_G2','median_return',*LABELS], vals, se):
            print(int(w), k, f'{v:.10g}', f'{e:.10g}')


if __name__ == '__main__':
    main()
