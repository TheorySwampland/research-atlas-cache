"""Recompute identity.md (5) and (6) by Gaussian quadrature, on two tilted spin pairs."""
import numpy as np
from numpy.polynomial.hermite import hermgauss
from numpy.polynomial.legendre import leggauss

T = 0.63
SPIN = np.array([[-1.0, -1.0], [-1.0, 1.0], [1.0, -1.0], [1.0, 1.0]])


def make_prior(coupling, projection):
    weight = np.exp(coupling * np.prod(SPIN, axis=1))
    return SPIN @ np.array(projection), np.log(weight / weight.sum())


P = make_prior(0.32, [[0.8, 0.18], [0, 0.9]])
Q = make_prior(0.54, [[0.7, -0.1], [0.25, 0.82]])


def evaluate(prior, z, precision):
    signal, logw = prior
    scores = z @ signal.T + logw - np.sum((signal @ precision) * signal, axis=1) / 2
    peak = scores.max(axis=1)
    weight = np.exp(scores - peak[:, None])
    norm = weight.sum(axis=1)
    weight /= norm[:, None]
    m = weight @ signal
    C = np.einsum("ak,ki,kj->aij", weight, signal, signal) - m[:, :, None] * m[:, None, :]
    return peak + np.log(norm), m, C


def pure_noise(order):
    x, w = hermgauss(order)
    z = np.array(np.meshgrid(x, x)).reshape(2, -1).T * np.sqrt(2)
    return z, np.outer(w, w).ravel() / np.pi


def cost(normal, quadrature, K, J):
    val, rot = np.linalg.eigh(K)
    z = (normal * np.sqrt(np.maximum(val, 0))) @ rot.T
    L, m, C = evaluate(P, z, K)
    R = T * np.eye(2) - K
    h = np.zeros_like(z)
    for _ in range(15):
        _, n, B = evaluate(Q, z + h, K)
        inverse = np.linalg.inv(np.eye(2) + R @ B)
        error = h + (n - m) @ R
        if np.max(np.abs(error)) < 5e-14:
            break
        h -= (inverse @ error[..., None])[..., 0]
    else:
        raise RuntimeError("mean calibration did not converge")
    H = inverse @ R
    diff = C - B
    trace = np.trace(H @ diff @ J @ diff, axis1=1, axis2=2)
    assert np.min(trace) > -1e-12
    return 0.5 * np.sum(np.exp(L) * quadrature * trace)


def main(order):
    z, w = pure_noise(order)
    end = T * np.eye(2)
    L = evaluate(P, z * np.sqrt(T), end)[0]
    M = evaluate(Q, z * np.sqrt(T), end)[0]
    direct = np.sum(w * np.exp(L) * (L - M))
    a = np.array([0.6, 0.8])
    cut = T * np.outer(a, a)
    result = [direct]
    for path in ([end], [cut, end - cut], [end - cut, cut]):
        K = np.zeros((2, 2))
        integral = 0.0
        x, y = leggauss(order // 2)
        for J in path:
            for v, q in zip((1 + x) / 2, y / 2):
                integral += q * cost(z, w, K + v * J, J)
            K += J
        result.append(integral)
    print(order, *(f"{x:.12f}" for x in result), "max error", np.max(np.abs(result - direct)))
    return result


if __name__ == "__main__":
    main(24)
    out = np.array(main(48))
    assert np.max(np.abs(out[1:] - out[0])) < 2e-8
