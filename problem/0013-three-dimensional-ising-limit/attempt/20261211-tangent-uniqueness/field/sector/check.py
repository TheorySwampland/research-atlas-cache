"""Numerical checks of the two-block identity and the collision coefficient.

This tests fixed finite-dimensional models only. No numerical tolerance enters
the continuum proofs in scatter.md and profile.md.
"""

import numpy as np


def unitary_block_error():
    rng = np.random.default_rng(20261212)
    error = 0.0
    for n, m in ((1, 2), (2, 2), (4, 3), (8, 11)):
        for _ in range(20):
            z = rng.normal(size=(n + m,) * 2) + 1j * rng.normal(size=(n + m,) * 2)
            a = (z + z.conj().T) / np.sqrt(n + m)
            eye = np.eye(n + m)
            u = 2 * np.linalg.inv(eye + 1j * a) - eye
            cross = u[n:, :n]
            lhs = np.linalg.det(np.eye(n) - cross.conj().T @ cross).real
            sign = np.diag([-1] * n + [1] * m)
            rhs = abs(np.linalg.det(eye + 1j * sign @ a) / np.linalg.det(eye + 1j * a)) ** 2
            error = max(error, abs(lhs - rhs))
    return error


def collision_error(lam, delta, count=128):
    # Two spins of correlation delta**2, marked by their sum divided by
    # 1+delta**2. The normalized remote charges on each axis are tanh.
    nodes, weights = np.polynomial.legendre.leggauss(180)
    roots = np.pi * (np.arange(count) + 0.5)
    k = delta**2
    z = (1 + (lam * roots) ** -2) ** -0.5
    target = (2 * np.pi * (1 - z) / roots**2).sum()
    width = delta * np.hypot(1, lam * roots)
    half = np.arctan(np.pi / (2 * width))
    u = nodes[:, None] * half
    s = roots + width * np.tan(u)
    jac = half * width / np.cos(u) ** 2
    v = np.tanh(s * np.exp(1j * (np.pi / 2 - lam * delta)))
    integrand = 2 * v.real * (k * abs(v) ** 2) / (1 + k * abs(v) ** 2) / s**2
    return abs((weights[:, None] * integrand * jac).sum() - target)


if __name__ == "__main__":
    err = unitary_block_error()
    print("unitary block, 80 matrices", err)
    assert err < 1e-12
    for lam in (0.4, 1.0, 1.8):
        errors = [collision_error(lam, d) for d in (0.01, 0.001, 0.0001)]
        print("two-spin peak, lambda =", lam, errors)
        assert errors[-1] < 1e-6 and errors[-1] < errors[0] / 100
