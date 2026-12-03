"""Exact finite Fock fixture for the product-block and two-cut escape bounds.

Run with: uv run --no-project python script/verify_crossing_deformation.py
Only standard Python and SymPy are used. All assertions are exact.
"""

from itertools import product, combinations
from math import comb
import json

import sympy as sp


WEIGHT = (1, 3, 3, 3)
H = E = 4


def energy(v):
    return sum(w * n for w, n in zip(WEIGHT, v))


def occupation(cutoff, exact=False):
    result = []
    for v in product(*(range(cutoff // w + 1) for w in WEIGHT)):
        if energy(v) == cutoff if exact else energy(v) <= cutoff:
            result.append(v)
    return result


external = occupation(H, exact=True)
physical = occupation(E)
domain = [(a, u) for a in external for u in physical]
index = {v: i for i, v in enumerate(domain)}
n_external, n_physical = len(external), len(physical)
d = len(domain)


def partial_transpose(matrix):
    return sp.Matrix(d, d, lambda i, j: matrix[
        (j // n_physical) * n_physical + i % n_physical,
        (i // n_physical) * n_physical + j % n_physical,
    ])


def row_matrix(columns):
    rows = sorted({key for col in columns for key in col})
    row_index = {key: j for j, key in enumerate(rows)}
    out = sp.zeros(len(rows), d)
    for i, col in enumerate(columns):
        for key, coefficient in col.items():
            out[row_index[key], i] = coefficient
    return out


c_columns, r_columns = [], []
q_columns, higher_columns, ground_columns = [], [], []
for a, u in domain:
    gamma = tuple(x + y for x, y in zip(a, u))
    c_columns.append({gamma: sp.sqrt(sp.prod(comb(x, y) for x, y in zip(gamma, a)))})
    r_col, q_col, higher_col, ground_col = {}, {}, {}, {}
    for removed in product(*(range(min(x, y) + 1) for x, y in zip(a, u))):
        q = sum(removed)
        if q == 0:
            continue
        nu = tuple(x - z for x, z in zip(a, removed))
        v = tuple(y - z for y, z in zip(u, removed))
        key = (nu, v)
        coefficient = sp.sqrt(sp.prod(
            comb(x, z) * comb(y, z) for x, y, z in zip(a, u, removed)
        ))
        r_col[key] = coefficient
        if q == 1:
            q_col[key] = coefficient
            if removed[0] == 1:
                ground_col[key] = coefficient
        else:
            higher_col[key] = coefficient
    r_columns.append(r_col)
    q_columns.append(q_col)
    higher_columns.append(higher_col)
    ground_columns.append(ground_col)

C = row_matrix(c_columns)
R = row_matrix(r_columns)
Q = row_matrix(q_columns)
R_higher = row_matrix(higher_columns)
Q_ground = row_matrix(ground_columns)
A = C.T * C
G = R.T * R
assert A - partial_transpose(G) == sp.eye(d)

p_index = [i for i, (a, u) in enumerate(domain)
           if sum(a) == 2 and a[0] >= 1 and u[0] >= 1]
M = len(p_index)
P = sp.diag(*(int(i in p_index) for i in range(d)))
assert M == 21
assert partial_transpose(P * G * P) == P * partial_transpose(G) * P
GP = G.extract(p_index, p_index)
QP = Q[:, p_index]
HP = R_higher[:, p_index]
BP = Q_ground[:, p_index]
assert GP == QP.T * QP + HP.T * HP
ground_diagonal = sp.diag(*(domain[i][0][0] * domain[i][1][0] for i in p_index))
assert BP.T * BP == ground_diagonal
assert min(ground_diagonal.diagonal()) == 1
assert (QP.T * QP - BP.T * BP) == (Q.T * Q - Q_ground.T * Q_ground).extract(p_index, p_index)


def connected_block(matrix):
    remaining = set(range(matrix.rows))
    result = []
    while remaining:
        seed = min(remaining)
        reached, frontier = {seed}, [seed]
        remaining.remove(seed)
        while frontier:
            i = frontier.pop()
            neighbors = [j for j in sorted(remaining) if matrix[i, j] != 0]
            for j in neighbors:
                remaining.remove(j)
                reached.add(j)
                frontier.append(j)
        ix = sorted(reached)
        result.append(matrix.extract(ix, ix))
    return result


checked_minor = 0


def exact_psd_rank(matrix):
    global checked_minor
    assert matrix == matrix.T
    rank = 0
    for block in connected_block(matrix):
        assert block.rows <= 4, "Fixture unexpectedly needs a large exact PSD test"
        for k in range(1, block.rows + 1):
            for ix in combinations(range(block.rows), k):
                determinant = sp.simplify(block.extract(ix, ix).det())
                assert determinant.is_nonnegative is True, determinant
                checked_minor += 1
        rank += block.rank()
    return rank


assert exact_psd_rank(GP - sp.eye(M)) >= 0
rank_A = exact_psd_rank(A)
rank_G = exact_psd_rank(G)

# Modify both cuts while keeping the tensor identity exact.
# On the high/high 3x3 sector, change creation 2(I+F) to I+F.
# On physical ground occupation k=1,2, change creation (k+1)I to I.
delta_A = sp.zeros(d)
high = [(1, *(int(j == k) for j in range(3))) for k in range(3)]
for a in high:
    for u in high:
        i = index[(a, u)]
        delta_A[i, i] -= 1
        delta_A[i, index[(u, a)]] -= 1
    for k in (1, 2):
        i = index[(a, (k, 0, 0, 0))]
        delta_A[i, i] -= k

A_prime = A + delta_A
Z = G + partial_transpose(delta_A)
assert A_prime - partial_transpose(Z) == sp.eye(d)
rank_A_prime = exact_psd_rank(A_prime)
rank_Z = exact_psd_rank(Z)
assert (rank_A, rank_G, rank_A_prime, rank_Z) == (32, 29, 32, 15)
assert exact_psd_rank(A - A_prime) >= 0
assert exact_psd_rank(G - Z) >= 0

# The modification has a concrete homogeneous energy-preserving factorization.
# It rescales physical output occupation rows of C, so no larger output shell
# is needed, and the creation rank in each physical energy block is unchanged.
c_target = sorted({key for col in c_columns for key in col})
row_weight = []
for gamma in c_target:
    high_number = sum(gamma[1:])
    if gamma[0] == 2 and high_number in (1, 2):
        row_weight.append(sp.Rational(1, 2))
    elif gamma[0] == 3 and high_number == 1:
        row_weight.append(sp.Rational(1, 3))
    else:
        row_weight.append(sp.Integer(1))
assert C.T * sp.diag(*row_weight) * C == A_prime
energy_block = []
full_shell_dimension = [1] + [0] * (H + E)
for level in range((H + E + 1) // 2):
    weight = 2 * level + 1
    for _ in range(weight):
        for total in range(weight, H + E + 1):
            full_shell_dimension[total] += full_shell_dimension[total - weight]
for e in range(E + 1):
    ix = [i for i, (_, u) in enumerate(domain) if energy(u) == e]
    original_rank = A.extract(ix, ix).rank()
    modified_rank = A_prime.extract(ix, ix).rank()
    assert original_rank == modified_rank <= full_shell_dimension[H + e]
    energy_block.append({"physical_input_energy": e,
                         "creation_rank": original_rank,
                         "modified_creation_rank": modified_rank,
                         "full_output_shell_dimension": full_shell_dimension[H + e],
                         "modified_native_rank": Z.extract(ix, ix).rank()})
for i, (_, u) in enumerate(domain):
    for j, (_, v) in enumerate(domain):
        if energy(u) != energy(v):
            assert A_prime[i, j] == Z[i, j] == 0
assert P * delta_A * P == delta_A
rank_delta = delta_A.rank()
assert rank_delta == 12
assert delta_A * (delta_A + sp.eye(d)) * (delta_A + 2 * sp.eye(d)) == sp.zeros(d)
assert (delta_A + 2 * sp.eye(d)).det() == 0
assert exact_psd_rank(-delta_A) == rank_delta
delta_norm = sp.Integer(2)
delta_frob_squared = sp.trace(delta_A.T * delta_A)
assert delta_frob_squared == 39

# The local theorem, at eta=0 and g=1, is active because rank Z < M.
assert M - rank_Z <= delta_frob_squared
assert M - rank_Z <= rank_delta * delta_norm ** 2
rank_ZP = Z.extract(p_index, p_index).rank()
assert rank_ZP == 7
assert M - rank_ZP <= delta_frob_squared

# Exact preservation of every native direction cannot follow from PT error <1.
# This two-qubit fixture loses one rank with PT error 1/2.
omega = sp.Matrix([1, 0, 0, 1]) / sp.sqrt(2)
entangled_projection = omega * omega.T


def pt_2(matrix):
    return sp.Matrix(4, 4, lambda i, j: matrix[(j // 2) * 2 + i % 2,
                                               (i // 2) * 2 + j % 2])


assert (sp.eye(4) - entangled_projection).rank() == 3
assert pt_2(entangled_projection) ** 2 == sp.eye(4) / 4

# Three exact orthogonal-pair fixtures for homogeneous subtraction rigidity.
# m=2 and p=k=1: A=I+F, G=|Omega><Omega|.
Omega = sp.Matrix([1, 0, 0, 1])
swap = pt_2(Omega * Omega.T)
A_homogeneous = sp.eye(4) + swap
G_homogeneous = pt_2(A_homogeneous) - sp.eye(4)
assert G_homogeneous == Omega * Omega.T
orthogonal_pairs = [
    (sp.Matrix([1, 0]), sp.Matrix([0, 1])),
    (sp.Matrix([1, 1]) / sp.sqrt(2), sp.Matrix([1, -1]) / sp.sqrt(2)),
    (sp.Matrix([1, sp.I]) / sp.sqrt(2), sp.Matrix([1, -sp.I]) / sp.sqrt(2)),
]
symmetrized_products = []
for x, y in orthogonal_pairs:
    assert (x.conjugate().T * y)[0] == 0
    assert (x.conjugate().T * x)[0] == (y.conjugate().T * y)[0] == 1
    v = sp.kronecker_product(x.conjugate(), y)
    w = sp.kronecker_product(x, y)
    assert G_homogeneous * v == sp.zeros(4, 1)
    assert pt_2(v * v.conjugate().T) == w * w.conjugate().T
    symmetric = A_homogeneous * w / 2
    assert symmetric != sp.zeros(4, 1)
    symmetrized_products.append(symmetric)
assert sp.Matrix.hstack(*symmetrized_products).rank() == 3

result = {
    "status": "pass",
    "integer_mode_energy": WEIGHT,
    "external_energy": H,
    "physical_energy_cutoff": E,
    "external_dimension": n_external,
    "physical_dimension": n_physical,
    "central_dimension": d,
    "product_witness_dimension": M,
    "creation_rank": rank_A,
    "native_gram_rank": rank_G,
    "modified_creation_rank": rank_A_prime,
    "modified_native_rank": rank_Z,
    "modified_compressed_native_rank": rank_ZP,
    "deformation_rank": rank_delta,
    "deformation_operator_norm": int(delta_norm),
    "deformation_frobenius_norm_squared": int(delta_frob_squared),
    "physical_energy_block": energy_block,
    "both_grams_positive_and_dominated": True,
    "creation_has_diagonal_output_filter": True,
    "exact_principal_minor_checks": checked_minor,
    "homogeneous_subtraction_rigidity": {
        "mode_count": 2,
        "external_degree": 1,
        "physical_degree": 1,
        "exact_orthogonal_pair_fixtures": len(orthogonal_pairs),
        "symmetrized_orbit_span_rank": 3,
    },
    "exact_rank_counterexample": {"dimension": 4, "approximation_rank": 3,
                                    "partial_transpose_error": "1/2"},
}
print(json.dumps(result, indent=2))
