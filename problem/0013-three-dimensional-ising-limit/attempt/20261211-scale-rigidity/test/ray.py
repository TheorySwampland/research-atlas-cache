import numpy as np
import math

rng = np.random.default_rng(503757)
for n in range(3, 13):
    X = 2 * (np.arange(2 ** (n - 1))[:, None] >> np.arange(n) & 1) - 1.0
    for step in range(5000):
        J = np.triu(
            (rng.random((n, n)) < rng.uniform(0.2, 1)) * rng.exponential(0.7, (n, n)), 1
        )
        q = np.exp(((X @ J) * X).sum(1))
        q /= q.sum()
        h = rng.exponential(1, n) ** rng.uniform(0.1, 3.0)
        h /= h.sum()
        v = X @ h
        V = v[:, None] ** np.arange(11)
        V /= np.array([math.factorial(i) for i in range(11)])
        p = V.T @ q
        b = V.T @ (q[:, None] * X)
        w = (V.T * q[None, :]) @ (
            (X[:, :, None] * X[:, None, :]).reshape(len(X), n * n)
        )
        w = w.reshape(11, n, n)
        for k in range(1, 11):
            if k % 2:
                b[k] -= p[2:k:2] @ b[k - 2 : 0 : -2] if k > 1 else 0.0
            else:
                w[k] -= (p[2 : k + 1 : 2] @ w[k - 2 :: -2].reshape(k // 2, -1)).reshape(
                    n, n
                )
                if k > 2:
                    A = (-1) ** (k // 2) * (w[k] - b[1:k:2].T @ b[k - 1 : 0 : -2])
                    ev = np.linalg.eigvalsh(A)
                    if ev[0] < -1.0e-11:
                        print(n, step, k, ev, h, J)
                        quit()
    print("passed", n, flush=True)
