"""Exact exchange tests. Run with uv run --no-project python on this file."""

from itertools import combinations_with_replacement, product
import json

import sympy as sp


def transpose_external(matrix, physical_size):
    return sp.Matrix(matrix.rows, matrix.cols, lambda i, j: matrix[
        (j // physical_size) * physical_size + i % physical_size,
        (i // physical_size) * physical_size + j % physical_size,
    ])


def frobenius_squared(matrix):
    return sp.expand_complex(sum(abs(v)**2 for v in matrix)).simplify()


# Each leg carries one of three first-excited marks and one of two
# passive modes of energy 5/2, an exact product subspace in the 3D model.
m, p = 3, 2
passive_dim = p**2
leg_dim = m * p
central_dim = leg_dim**2
domain = list(product(range(m), range(p), range(m), range(p)))
output = list(product(combinations_with_replacement(range(m), 2),
                      combinations_with_replacement(range(p), 2)))
C = sp.zeros(len(output), central_dim)
V = {(a, b): sp.zeros(central_dim, passive_dim)
     for a, b in product(range(m), repeat=2)}
for k, (a, x, b, y) in enumerate(domain):
    marks = tuple(sorted((a, b)))
    passive = tuple(sorted((x, y)))
    row = output.index((marks, passive))
    C[row, k] = sp.sqrt((1 + (a == b)) * (1 + (x == y)))
    V[a, b][k, p*x+y] = 1

unit = sp.eye(passive_dim)
identity = sp.eye(central_dim)
zero = sp.zeros(passive_dim)
root2 = sp.sqrt(2)
psi_m = (V[0, 1] - V[1, 0]) / root2
psi_p = (V[0, 1] + V[1, 0]) / root2
phi_p = (V[0, 0] + V[1, 1]) / root2
phi_m = (V[0, 0] - V[1, 1]) / root2
assert C * psi_m == sp.zeros(C.rows, passive_dim)

# Factor the unweighted crossed Gram into independent marker and passive
# contractions; then add a complex coherent output row whose partial
# transpose remains a positive, explicitly factored matrix.
native = transpose_external(C.H * C, leg_dim) - identity
omega_mark = sum((V[i, i] for i in range(m)), sp.zeros(central_dim, passive_dim))
passive_bell = sp.Matrix([1, 0, 0, 1])
passive_piece = passive_bell * passive_bell.H
factor_terms = [omega_mark, omega_mark * passive_bell]
factor_terms += [emb * passive_bell for emb in V.values()]
factor = sp.Matrix.hstack(*factor_terms)
assert native == factor * factor.H

mark_value = [1, sp.I, -1]
passive_value = [1, sp.I]
coherent_out = sp.Matrix([
    mark_value[a]*mark_value[b]*passive_value[x]*passive_value[y]
    / sp.sqrt((1+(a == b))*(1+(x == y)))
    for (a, b), (x, y) in output
])
v = sp.Matrix([mark_value[a]*passive_value[x]
               for a, x in product(range(m), range(p))])
assert C.H * coherent_out == sp.kronecker_product(v, v)
W = sp.eye(C.rows) + coherent_out * coherent_out.H / 7
A = C.H * W * C
z_exact = transpose_external(A, leg_dim) - identity
crossed_v = sp.kronecker_product(v.conjugate(), v)
assert z_exact == native + crossed_v * crossed_v.H / 7

# H is itself a product projector across the two legs. Its partial
# transpose is PSD; choosing a minus sign keeps Z positive.
e = sp.eye(leg_dim)[:, 0]
f = sp.eye(leg_dim)[:, 2] + sp.I * sp.eye(leg_dim)[:, 3]
q = sp.kronecker_product(e, f)
H_nonzero = -q * q.H / 6
assert (q.H*q)[0] / 6 == sp.Rational(1, 3)
assert psi_m.H * H_nonzero * psi_m != zero


def compressed(matrix, embedding):
    return embedding.H * matrix * embedding


def check_two_mark(A_prime, Z, H):
    assert A_prime - transpose_external(Z, leg_dim) == identity + H
    B = compressed(A_prime, psi_m)
    defect = transpose_external(compressed(H, psi_m) - B, p)
    other = sum((compressed(Z, u) for u in [psi_m, psi_p, phi_m]), zero)
    difference = compressed(Z, phi_p) / 2 - unit - other / 2 - defect
    assert difference.applyfunc(sp.expand) == zero


ranks = []
for H in [sp.zeros(central_dim), H_nonzero]:
    Z = z_exact - transpose_external(H, leg_dim)
    assert transpose_external(H, leg_dim) == H
    check_two_mark(A, Z, H)
    assert frobenius_squared(transpose_external(compressed(H, psi_m), p)) <= passive_dim/9
    if H.is_zero_matrix:
        assert V[0, 0].H * Z * V[1, 1] == unit + compressed(Z, V[1, 0])
        assert (compressed(Z, phi_p) - 2*unit).is_positive_semidefinite
    ranks.append(Z.rank())
    assert ranks[-1] >= passive_dim

    # Full three-marker alternating projection, incl. the perturbed case.
    alternating = [(V[a, b] - V[b, a]) / root2
                   for a in range(m) for b in range(a+1, m)]
    assert all(C*u == sp.zeros(C.rows, passive_dim) for u in alternating)
    mean_H = sum((compressed(H, u) for u in alternating), zero) / len(alternating)
    z_phi = compressed(Z, omega_mark / sp.sqrt(m))
    trace_tags = sum((compressed(Z, u) for u in V.values()), zero)
    assert z_phi / m == unit + (trace_tags - z_phi)/(m*(m-1)) + transpose_external(mean_H, p)

# A change to the alternating input can achieve exact crossing with Z=0.
# Here the leakage equals the bound in (4) at zero error and zero rank.
check_two_mark(identity, sp.zeros(central_dim), sp.zeros(central_dim))
assert compressed(identity, psi_m) == unit
assert frobenius_squared(compressed(identity, psi_m)) == passive_dim
check_two_mark(sp.zeros(central_dim), sp.zeros(central_dim), -identity)

# Complex bicharacter on five modes, tested before any partial transpose.
# The rephasing is local although the full input phase is not separable.
exponent = [[(a+1)*(b+2) % 4 for b in range(m+p)] for a in range(m+p)]
phase = lambda a, b: sp.I ** exponent[a][b]
diagonal = [phase(a, b)*phase(a, m+y)*phase(m+x, b)*phase(m+x, m+y)
            for a, x, b, y in domain]
twisted = C * sp.diag(*diagonal)
i, j = 0, 1
assert twisted * psi_m != sp.zeros(C.rows, passive_dim)
ext_correct = sp.diag(*(1/(phase(m+x, j)/phase(m+x, i) * phase(i, j)/phase(j, i))
                        if a == i else 1 for a, x in product(range(m), range(p))))
phys_correct = sp.diag(*(phase(j, m+y)/phase(i, m+y) if b == j else 1
                         for b, y in product(range(m), range(p))))
local = sp.kronecker_product(ext_correct, phys_correct)
assert local.H * local == identity
assert twisted * local * psi_m == sp.zeros(C.rows, passive_dim)
twisted_A = twisted.H * W * twisted
twisted_Z = transpose_external(twisted_A, leg_dim) - identity
crossed_local = sp.kronecker_product(ext_correct.conjugate(), phys_correct)
check_two_mark(local.H * twisted_A * local, crossed_local.H * twisted_Z * crossed_local,
               sp.zeros(central_dim))

print(json.dumps({"status": "pass", "central_dimension": central_dim,
                  "passive_dimension": passive_dim, "marker_count": m,
                  "exact_and_perturbed_native_rank": ranks,
                  "perturbed_central_norm": "1/3",
                  "checks": ["complex positive output mixing", "two-marker identity",
                             "positive spectral floor", "three-marker averaged identity",
                             "antisymmetric leakage", "unit error endpoint",
                             "complex bicharacter local rephasing"]}, indent=2))
