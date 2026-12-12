"""Sample the tangential Hessian of the first positive Lee–Yang surface."""

import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(174993)
minimum = 10.0
for n in range(3, 11):
    configs = 2 * (np.arange(2 ** (n - 1))[:, None] >> np.arange(n) & 1) - 1.0
    for step in range(2000):
        edges = rng.exponential(0.6, (n, n)) * (
            rng.random((n, n)) < rng.uniform(0.2, 1.0)
        )
        edges[np.arange(n - 1), np.arange(1, n)] += 0.01
        J = np.triu(edges, 1)
        beta = ((configs @ J) * configs).sum(1)
        p = np.exp(beta - beta.max())
        p /= p.sum()
        h = rng.exponential(size=n) ** rng.uniform(0.2, 3.0)
        h /= h.sum()
        z = configs @ h
        r = np.pi * 0.5
        fn = lambda s: p @ np.cos(s * z)
        while fn(r) > 0:
            r += 0.05
        root = brentq(fn, 0, r)
        a = (p * np.sin(root * z)) @ configs
        a /= np.linalg.norm(a)
        P = np.eye(n) - np.outer(a, a)
        W = configs.T @ ((p * np.cos(root * z))[:, None] * configs)
        ev = np.linalg.eigvalsh(P @ W @ P + np.outer(a, a))
        if ev[0] < minimum:
            minimum = ev[0]
        if minimum < -1.0e-8:
            print("failure", n, step, ev, J, h, root, a, W)
            quit()
    print(n, minimum, flush=True)
