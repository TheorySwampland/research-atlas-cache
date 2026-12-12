"""Linear algebra for the third layer in the pulled-back hexagon letters."""

from itertools import permutations
import sympy as s


def check():
    u, v = s.symbols("u v")
    lines = (u, v, 1 - u - v, 1 - u, 1 - v, u + v)
    eye = s.eye(6)
    kron = s.kronecker_product
    # Columns are x,y,z,1-x,1-y,1-z. Rows are the six lines above.
    p = s.Matrix(
        [
            [0, 1, 1, 1, 0, 0],
            [1, 0, 1, 0, 1, 0],
            [1, 1, 0, 0, 0, 1],
            [0, -1, -1, 0, -1, -1],
            [-1, 0, -1, -1, 0, -1],
            [-1, -1, 0, -1, -1, 0],
        ]
    )
    assert p.det() != 0
    kernel = eye[:, [1, 3, 5]]
    last = eye[:, :3]
    wedge = s.zeros(15, 36)
    for i, j in permutations(range(6), 2):
        jac = lines[i].diff(u) * lines[j].diff(v) - lines[j].diff(u) * lines[i].diff(v)
        poly = jac * s.prod(lines[m] for m in range(6) if m not in (i, j))
        for (a, b), c in s.Poly(poly, u, v).terms():
            wedge[a * (11 - a) // 2 + b, 6 * i + j] = c
    wedge = wedge * kron(p, p)
    # First two and last two adjacent integrability conditions on the suffix.
    integrable = s.Matrix.vstack(
        kron(wedge * kron(kernel, eye), s.eye(3)),
        kron(s.eye(3), wedge * kron(eye, last)),
    )
    eta = p[1, :]
    contraction = kron(s.eye(3), eta, eta * last)
    mixed = s.Matrix.vstack(
        *(
            kron(s.eye(3), p[i + 3, :], p[j + 3, :] * last)
            for i, j in permutations(range(3), 2)
        )
    )
    separate = s.Matrix.vstack(
        *(
            kron(s.eye(3), eye[i + 3, :], eye[j, :] * last)
            for i, j in permutations(range(3), 2)
        )
    )
    constraints = s.Matrix.vstack(integrable, mixed, separate)
    assert (integrable.rank(), constraints.rank()) == (40, 50)
    full = constraints.col_join(contraction)
    assert full.rank() == 53
    candidate = kron(s.eye(3)[:, 0], eye[:, 1] - eye[:, 4], s.eye(3)[:, 1])
    assert (full * candidate).is_zero_matrix

    # A second, smaller certificate after solving for the last two letters.
    e = [eye[:, i] for i in range(6)]
    d = [2 * e[i] - sum(e[:3], s.zeros(6, 1)) for i in range(3)]
    pairs = s.Matrix.hstack(
        *(kron(e[i + 3] - e[i], e[i]) for i in range(3)), *(kron(b, b) for b in d)
    )
    test = kron(wedge, eye) * kron(kernel, pairs)
    rows = [6, 7, 8, 12, 13, 14, 36, 37, 42, 43, 44, 48, 49, 60]
    cols = [i for i in range(18) if i not in (1, 6, 14, 16)]
    assert test[rows, cols].det() == -(2**21)
    null = [s.eye(18)[:, j] for j in [1, 6, 14]]
    null.append(
        sum(
            (w * s.eye(18)[:, j] for w, j in [(-1, 4), (1, 10), (1, 16)]),
            s.zeros(18, 1),
        )
    )
    tiny = s.Matrix.hstack(*null)
    assert (test * tiny).is_zero_matrix
    reduced = kron(s.eye(3), kron(eta, eta) * pairs) * tiny
    assert reduced[:, 0].is_zero_matrix and reduced.rank() == 3
    print("54 -> 14 -> 4 -> 1, reduced minor = -2^21, remaining y(y-Y)y")
    return wedge, pairs


if __name__ == "__main__":
    check()
