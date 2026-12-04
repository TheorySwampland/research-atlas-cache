"""Run with uv run --no-project python script/verify_shifted_rank.py."""

from itertools import accumulate, product
import json
from math import comb, prod

import sympy as sp


def occupations(n, exact=False):
    return [(i, j) for i, j in product(range(n + 1), repeat=2)
            if (i + j == n if exact else i + j <= n)]


def raised(state, mode):
    occupation = list(state)
    occupation[mode] += 1
    return tuple(occupation)


def raiser(source, target, mode):
    matrix = sp.zeros(len(target), len(source))
    for column, state in enumerate(source):
        matrix[target.index(raised(state, mode)), column] = sp.sqrt(state[mode] + 1)
    return matrix


def transpose_external(matrix, physical_size):
    return sp.Matrix(matrix.rows, matrix.cols, lambda i, j: matrix[
        (j // physical_size) * physical_size + i % physical_size,
        (i // physical_size) * physical_size + j % physical_size])


def frobenius_squared(matrix):
    return sp.simplify(sum(abs(x)**2 for x in matrix))


def check_fixture():
    # Two distinct modes of equal energy. The shifted shell contains occupied
    # marked modes on both legs, including off-diagonal CCR contributions.
    ext, phys = occupations(2, exact=True), occupations(2)
    small_ext, small_phys = occupations(1, exact=True), occupations(1)
    basis = list(product(ext, phys))
    target = sorted({tuple(x + y for x, y in zip(a, u)) for a, u in basis})
    C = sp.zeros(len(target), len(basis))
    for column, (a, u) in enumerate(basis):
        out = tuple(x + y for x, y in zip(a, u))
        C[target.index(out), column] = sp.sqrt(prod(comb(x, y) for x, y in zip(out, a)))
    V = {(i, j): sp.kronecker_product(raiser(small_ext, ext, i),
                                     raiser(small_phys, phys, j))
         for i, j in product(range(2), repeat=2)}
    J = (V[1, 0] - V[0, 1]) / sp.sqrt(2)
    dim = J.cols
    assert C * J == sp.zeros(C.rows, dim)
    geometric = transpose_external(J.H * J, len(small_phys))
    ext_lower = occupations(0, exact=True)
    K = (sp.kronecker_product(raiser(ext_lower, small_ext, 0).H,
                              raiser(small_phys, phys, 1))
         - sp.kronecker_product(raiser(ext_lower, small_ext, 1).H,
                                raiser(small_phys, phys, 0)))
    commutator = sp.kronecker_product(sp.eye(len(small_ext)),
                                     sp.diag(*(sum(state) + 2 for state in small_phys)))
    assert 2 * geometric == K.H * K + commutator
    assert any(geometric[i, j] != 0 for i in range(dim) for j in range(i))
    geometry_eigenvalues = geometric.eigenvals()
    assert min(geometry_eigenvalues) >= 1

    central_dim = len(basis)
    identity = sp.eye(central_dim)
    native = transpose_external(C.H * C, len(phys)) - identity
    assert all(value.is_nonnegative for value in native.eigenvals())

    # A strictly positive, complex weight that mixes total energies.
    W = 2 * sp.eye(len(target))
    out_i = target.index((2, 0))
    out_j = target.index((0, 4))
    W[out_i, out_j] = sp.I / 32
    W[out_j, out_i] = -sp.I / 32
    assert W.is_positive_definite
    A = C.H * W * C
    base = 2 * native + identity
    exact_z = transpose_external(A, len(phys)) - identity
    # base >= I, so this strict Frobenius bound proves exact_z > 0.
    assert frobenius_squared(exact_z - base) < 1
    error_vector = sp.zeros(central_dim, 1)
    visible_rows = [i for i in range(central_dim) if any(J[i, :])]
    error_vector[visible_rows[0]] = 1
    error_vector[visible_rows[-1]] = sp.I
    H = error_vector * error_vector.H / 20
    assert J.H * H * J != sp.zeros(dim)
    checked_pairs = 0
    certificates = []
    for defect in (sp.zeros(central_dim), H):
        Z = exact_z - transpose_external(defect, len(phys))
        assert frobenius_squared(Z - base) < 1
        assert A - transpose_external(Z, len(phys)) == identity + defect
        for s, t, u, v in product(range(2), repeat=4):
            left = V[s, t].H * transpose_external(Z, len(phys)) * V[u, v]
            assert transpose_external(left, len(small_phys)) == V[u, t].H * Z * V[s, v]
            checked_pairs += 1
        X = V[0, 0].H * Z * V[1, 1]
        B = (X + X.H) / 2
        base_compression = (V[1, 0].H * Z * V[1, 0] + V[0, 1].H * Z * V[0, 1]) / 2 + geometric
        assert B == base_compression + transpose_external(J.H * defect * J, len(small_phys))
        assert (B - base_compression).norm() == (J.H * defect * J).norm()
        assert X.rank() == dim <= Z.rank()
        certificates.append({"rank_Z": Z.rank(), "rank_X": X.rank(),
                             "positive_definiteness_margin_test": str(frobenius_squared(Z - base)),
                             "compressed_error_F_squared": str(frobenius_squared(J.H * defect * J))})
    return {"central_dimension": central_dim, "shifted_dimension": dim,
            "rectangular_transpose_identities": checked_pairs,
            "geometric_eigenvalues": {str(k): v for k, v in geometry_eigenvalues.items()},
            "exact_and_perturbed": certificates}


def scalar_bounds(indices):
    maximum = max(indices)
    exact = [1] + [0] * maximum
    for energy in range(1, maximum + 1, 2):
        for _ in range(energy):
            for n in range(energy, maximum + 1):
                exact[n] += exact[n - energy]
    cumulative = list(accumulate(exact))
    assert exact[:6] == [1, 1, 1, 4, 4, 9]
    result = []
    for n in indices:
        central = exact[n] * cumulative[n]
        shifted = exact[n - 3] * cumulative[n - 3]
        result.append({"twice_balanced_energy": n, "central_dimension": central,
                       "shifted_rank_bound": shifted, "rank_fraction_floor": shifted / central})
    return result


if __name__ == "__main__":
    print(json.dumps({"fixture": check_fixture(),
                      "three_dimensional_scalar": scalar_bounds([4, 16, 64, 256])},
                     indent=2))
