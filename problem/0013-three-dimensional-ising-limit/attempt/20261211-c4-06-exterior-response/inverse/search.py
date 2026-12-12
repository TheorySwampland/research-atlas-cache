"""Search finite ferromagnets for failures of proposed sign inequalities."""
import itertools
import sys

import numpy as np


def scan(n, trials, seed):
    rng = np.random.default_rng(seed)
    sites = 1 << np.arange(n, dtype=np.int64)
    triple = np.array(list(itertools.combinations(range(n), 3)))
    labels = np.sum(sites[triple], axis=1)
    s = 1 - 2 * ((np.arange(1 << (n - 1))[:, None] & sites) != 0)
    diag = np.eye(n, dtype=bool)
    on = (labels[:, None] & sites) != 0
    low = np.zeros(4)
    for step in range(trials):
        j = np.tril(rng.choice([0., 0., 0.125, 0.25, 0.5, 0.75], (n, n)), -1)
        j[rng.random((n, n)) < rng.random() * 0.5] = 0.
        j = np.arctanh(j)
        w = np.exp(np.sum((s @ j) * s, axis=1))
        w /= w.sum()
        m = np.concatenate((w, w))
        # Zero odd moments are not needed. Walsh transform the half cube.
        for d in sites[:-1]:
            z = m.reshape(-1, 2, d)
            z[:] = np.stack((z[:, 0] + z[:, 1], z[:, 0] - z[:, 1]), axis=1)
        g = m[sites[:, None] ^ sites]
        inv = np.linalg.inv(g)
        f = m[labels[:, None] ^ sites]
        b = f @ inv
        u = g[triple[:, 0], triple[:, 1], None] * (sites == sites[triple[:, 2], None])
        u += g[triple[:, 1], triple[:, 2], None] * (sites == sites[triple[:, 0], None])
        u += g[triple[:, 2], triple[:, 0], None] * (sites == sites[triple[:, 1], None])
        k = u - b
        cur = np.array([-inv[~diag].max(), k[~on].min(), k[on].min(), b[on].min()])
        if np.any((cur < low - 1e-8) & (low > -1e-8)):
            print('first', n, step, cur, np.tanh(j).round(4).tolist(), flush=True)
        low = np.minimum(low, cur)
    print(n, trials, low.tolist(), flush=True)


if __name__ == '__main__':
    for n in range(4, int(sys.argv[1])+1):
        scan(n, int(sys.argv[2]), int(sys.argv[3]))
