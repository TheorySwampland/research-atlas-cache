"""Exact arithmetic for the Coble optimal-pencil obstruction.

Run from the attempt root:
    uv run --no-project python script/check_coble_lattice.py

The checks verify lattice identities and the displayed integer sequences.
They do not verify surface existence, the automorphism realization theorem,
the cap MMP, or any Calabi-Yau smoothing assertion.
"""
from fractions import Fraction
import json
from pathlib import Path

N = 11
basis = [tuple(int(i == j) for i in range(N)) for j in range(N)]


def add(*vectors):
    return tuple(sum(entries) for entries in zip(*vectors))


def scale(c, x):
    return tuple(c * y for y in x)


def dot(x, y):
    return x[0] * y[0] - sum(a * b for a, b in zip(x[1:], y[1:]))


def reflection(root, x):
    assert dot(root, root) == -2
    return add(x, scale(dot(x, root), root))


k = add(scale(-3, basis[0]), *basis[1:])
f = add(basis[9], scale(-1, k))
g = add(basis[10], scale(-1, k))
v = add(basis[1], scale(-1, basis[2]))
assert (dot(k, k), dot(f, f), dot(g, g), dot(f, g), dot(v, v)) == (-1, 0, 0, 1, -2)
assert all(dot(k, x) == 0 for x in (f, g, v))
assert dot(f, v) == dot(g, v) == 0


def transvection(null, x, sign=1):
    vv = scale(sign, v)
    return add(x, scale(2 * dot(x, null), vv),
               scale(-2 * dot(x, vv) + 4 * dot(x, null), null))


def tf(x):
    return transvection(f, x)


def tg(x):
    return transvection(g, x)


def w(x):
    return tf(tg(x))


def winv(x):
    return transvection(g, transvection(f, x, -1), -1)


for null, op in ((f, tf), (g, tg)):
    root = add(v, null)
    assert dot(root, root) == -2
    for x in basis:
        y = x
        for _ in range(2):
            y = reflection(root, reflection(v, y))
        assert y == op(x)
        difference = add(op(x), scale(-1, x))
        assert all(z % 2 == 0 for z in difference)
        assert dot(difference, k) == 0
    assert op(k) == k

assert all(winv(w(x)) == x and w(winv(x)) == x for x in basis)
assert all(dot(w(x), w(y)) == dot(x, y) for x in basis for y in basis)


def coordinates(x):
    a, b, c = dot(x, g), dot(x, f), Fraction(-dot(x, v), 2)
    assert x == add(scale(a, f), scale(b, g), scale(c, v))
    return a, b, c


columns = [coordinates(w(x)) for x in (f, g, v)]
matrix = [[int(columns[j][i]) for j in range(3)] for i in range(3)]
assert matrix == [[25, 4, 20], [4, 1, 4], [10, 2, 9]]


def multiply(a, b):
    return [[sum(x * y for x, y in zip(row, column))
             for column in zip(*b)] for row in a]


auxiliary = [[int(i == j) for j in range(3)] for i in range(3)]
characteristic = [1]
for degree in range(1, 4):
    auxiliary = multiply(matrix, auxiliary)
    numerator = -sum(auxiliary[i][i] for i in range(3))
    assert numerator % degree == 0
    coefficient = numerator // degree
    characteristic.append(coefficient)
    auxiliary = [[auxiliary[i][j] + (coefficient if i == j else 0)
                  for j in range(3)] for i in range(3)]
assert characteristic == [1, -35, 35, -1]

t = add(scale(-1, f), g, v)
u = add(g, scale(Fraction(-1, 4), t))
z = add(scale(Fraction(1, 2), t), scale(2, k))
assert w(t) == t
assert dot(t, t) == -4
assert dot(u, u) == Fraction(1, 4)
assert dot(u, t) == dot(u, k) == dot(u, z) == 0
assert dot(z, z) == -5
assert all(x.denominator == 1 if isinstance(x, Fraction) else True for x in scale(4, u))

rows = []
plus = minus = basis[10]
q_previous, q = 2, 2
for n in range(7):
    if n == 1:
        q = 34
    elif n > 1:
        q_previous, q = q, 34 * q - q_previous
    assert q % 4 == 2
    divisor = add(plus, minus)
    assert divisor == add(scale(q, u), z)
    assert 2 * dot(divisor, divisor) == Fraction(q * q, 2) - 10
    assert 2 * dot(plus, minus) == Fraction(q * q, 4) - 3
    rows.append({
        "n": n,
        "q_n": q,
        "K3_pair_intersection": int(2 * dot(plus, minus)),
        "K3_sum_square": int(2 * dot(divisor, divisor)),
        "derived_all_pencil_degree_lower_bound": (q - 2) // 4 if n >= 1 else None,
    })
    plus, minus = w(plus), winv(minus)

# Fixed-pencil parabolic comparison in the companion construction.
parabolic = basis[10]
for n in range(7):
    assert parabolic == add(basis[10], scale(2 * n, v), scale(4 * n * n, f))
    assert 2 * dot(g, parabolic) == 8 * n * n
    parabolic = tf(parabolic)

result = {
    "ambient_lattice": "Z^(1,10), geometric basis h,e1,...,e10",
    "matrix_basis": ["f=e9-k", "g=e10-k", "v=e1-e2"],
    "matrix": matrix,
    "characteristic_polynomial_coefficients": characteristic,
    "expanding_eigenvalue": "17+12*sqrt(2)",
    "Picard_congruence_checked_on_all_basis_vectors": True,
    "reflection_factorizations_verified": True,
    "isometry_and_inverse_verified": True,
    "q_recurrence": "q_0=2, q_1=34, q_(n+1)=34*q_n-q_(n-1)",
    "K3_A_square": 8,
    "K3_negative_remainder_square": -10,
    "fixed_pencil_parabolic_degrees_verified": "8*n^2, n=0,...,6",
    "sequence": rows,
    "scope": "Exact lattice and arithmetic identities only. Geometric existence, nefness, cap realization, and the all-pencil deduction are mathematical proofs in the accompanying manuscripts; no paired Calabi-Yau path is asserted.",
}
output = Path(__file__).resolve().parents[1] / "output" / "coble-lattice-check.json"
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))

