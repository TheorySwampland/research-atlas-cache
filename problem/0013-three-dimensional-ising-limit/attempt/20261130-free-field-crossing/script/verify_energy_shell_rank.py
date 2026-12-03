"""Small exact fixtures for the energy-shell product spectral gap.

Run: uv run --no-project python script/verify_energy_shell_rank.py
No approximate diagonalization or large energy enumeration is used.
"""
from itertools import product
from math import factorial
import json

import sympy as s


CHECK = []


def check(name, statement):
    assert bool(statement), name
    CHECK.append(name)


def weight(occupation):
    return s.Integer(s.prod(factorial(n) for n in occupation))


def metric(basis):
    return s.diag(*[weight(a) * weight(b) for a, b in basis])


def energy_basis(energy, cutoff, exact=False):
    return [
        a for a in product(*[range(cutoff // w + 1) for w in energy])
        if (sum(w * n for w, n in zip(energy, a)) == cutoff if exact
            else sum(w * n for w, n in zip(energy, a)) <= cutoff)
    ]


def contraction(source, order=None, ground_only=False):
    """Matrix of e^Q-I, or Q^q/q!, in factorial-metric coordinates."""
    rows = {}
    for column, (a, b) in enumerate(source):
        for tau in product(*[range(min(x, y) + 1) for x, y in zip(a, b)]):
            q = sum(tau)
            if not q or (order is not None and q != order):
                continue
            if ground_only and tau != (1,) + (0,) * (len(tau) - 1):
                continue
            aa = tuple(x - z for x, z in zip(a, tau))
            bb = tuple(y - z for y, z in zip(b, tau))
            coefficient = weight(a) * weight(b) / (
                weight(aa) * weight(bb) * weight(tau)
            )
            rows.setdefault((aa, bb), {})[column] = coefficient
    target = list(rows)
    matrix = s.zeros(len(target), len(source))
    for row, key in enumerate(target):
        for column, value in rows[key].items():
            matrix[row, column] = value
    return matrix, target


def gram(source, order=None, ground_only=False):
    matrix, target = contraction(source, order, ground_only)
    return metric(source).inv() * matrix.T * metric(target) * matrix


def orthonormal_gram(source, operator):
    root = s.diag(*[s.sqrt(weight(a) * weight(b)) for a, b in source])
    return s.simplify(root * operator * root.inv())


def product_fixture():
    energy = [1, 3, 3, 3]
    external = [a for a in energy_basis(energy, 6, True)
                if sum(a) == 4 and a[0] >= 3]
    internal = [b for b in energy_basis(energy, 4) if b[0] >= 1]
    source = list(product(external, internal))
    native = gram(source)
    first = gram(source, order=1)
    ground = gram(source, ground_only=True)
    check("product dimensions are 3 times 7", len(external) == 3 and len(internal) == 7)
    check("shifted count agrees with dimension",
          len(source) == len([a for a in energy_basis(energy, 3, True) if sum(a) == 1])
          * len(energy_basis(energy, 3)))
    order_sum = s.zeros(len(source))
    for q in range(1, 5):
        order_sum += gram(source, order=q)
    check("fixed external particle number separates every contraction order",
          native == order_sum)
    check("ground first-contraction Gram is occupancy product",
          ground == s.diag(*[a[0] * b[0] for a, b in source]))
    check("ground occupancy product is at least three",
          min(ground.diagonal()) == 3)
    check("first contraction dominates isolated ground contraction",
          all(value >= 0 for value in (first - ground).eigenvals()))
    check("full Gram dominates first contraction",
          all(value >= 0 for value in (native - first).eigenvals()))
    expected = {s.Integer(3): 11, s.Integer(9): 3, s.Integer(15): 1,
                s.Integer(19): 3, s.Integer(34): 3}
    check("exact 21-dimensional product-block spectrum", native.eigenvals() == expected)
    normalized = orthonormal_gram(source, native)
    check("factorial-metric and normalized Gram agree spectrally",
          normalized == normalized.T and normalized.eigenvals() == expected)
    check("central error one forces rank at least nineteen",
          s.ceiling(s.Rational(8, 9) * len(source)) == 19)
    return {
        "integer_external_energy": 6, "external_particle_number": 4,
        "integer_physical_cutoff": 4, "ground_threshold": [3, 1],
        "dimension": len(source), "spectrum": {str(k): v for k, v in expected.items()},
        "gap": 3, "rank_lower_bound_at_central_operator_error_one": 19,
    }



def nonlinear_gap_fixture():
    energy = [1, 3, 3, 3]
    external = [a for a in energy_basis(energy, 5, True)
                if sum(a) == 3 and a[0] >= 2]
    internal = [b for b in energy_basis(energy, 2) if b[0] >= 2]
    source = list(product(external, internal))
    native = gram(source)
    first = gram(source, order=1)
    check("all-ground contraction sum attains the binomial gap",
          len(source) == 3 and native == (s.binomial(4, 2) - 1) * s.eye(3))
    check("first-contraction gap is strictly weaker",
          first == 4 * s.eye(3) and native - first == s.eye(3))
    return {"ground_threshold": [2, 2], "dimension": 3,
            "first_contraction_gap": 4, "full_binomial_gap": 5}


def small_eigenvalue_fixture():
    n, g = 19, 3
    external = []
    internal = []
    for i in range(1, 4):
        a = [0] * 4
        a[i] = 1
        b = a.copy()
        b[0] = n
        external.append(tuple(a))
        internal.append(tuple(b))
    external.append((3, 0, 0, 0))
    internal.append((n + 3, 0, 0, 0))
    source = list(zip(external, internal))
    native = gram(source)
    normalized = orthonormal_gram(source, native)
    b2 = s.binomial(n + 3, 3)
    c = s.Rational(3, 2) * (n + 3) * (n + 4)
    expected = s.ones(4)
    for i in range(g):
        expected[i, g] = expected[g, i] = s.sqrt(b2)
    expected[g, g] = b2 + c
    check("charge difference is fixed for all four columns",
          all(tuple(y - x for x, y in zip(a, b)) == (n, 0, 0, 0)
              for a, b in source))
    check("four columns exhaust external energy-three shell",
          set(external) == set(energy_basis([1, 3, 3, 3], 3, True)))
    check("complete invariant charge-block Gram", normalized == expected)
    z = s.symbols("z")
    trace, determinant = g + b2 + c, g * c
    polynomial = z ** 2 - trace * z + determinant
    check("charge-block characteristic polynomial has two null directions",
          s.expand(native.charpoly(z).as_expr() - z ** (g - 1) * polynomial) == 0)
    check("nonzero block trace and determinant", trace == 2302 and determinant == 2277)
    check("both nonzero eigenvalues are positive",
          trace > 0 and determinant > 0 and trace ** 2 > 4 * determinant)
    check("identity-shifted determinant is negative", polynomial.subs(z, 1) == -24)
    check("nonzero global eigenvalue lies strictly between zero and one",
          polynomial.subs(z, 0) > 0 and polynomial.subs(z, 1) < 0)
    check("same-energy ground-cubic product compression has minimum three",
          min(s.binomial(j + 3, 3) - 1 for j in range(1, n + 4)) == 3)
    check("ground-cubic entry agrees with product-compression formula",
          native[g, g] == s.binomial(n + 6, 3) - 1)
    return {
        "integer_external_energy": 3, "integer_physical_cutoff": n + 3,
        "charge_ground_difference": n, "invariant_block_dimension": 4,
        "nullity": 2, "nonzero_characteristic_polynomial": str(polynomial),
        "trace": int(trace), "determinant": int(determinant),
        "identity_shifted_determinant": -24,
        "positive_eigenvalue_below_one": True,
        "same_energy_product_gap": 3,
    }


def product_partial_transpose_fixture():
    # Independent finite product-coordinate check of the identity needed
    # to use a local Frobenius budget after an external partial transpose.
    na, nb = 3, 4
    matrix = s.Matrix(na * nb, na * nb,
                      lambda i, j: s.Rational((i + 2) * (j + 3) + i - j, 7))
    projection = s.kronecker_product(s.diag(1, 0, 1), s.diag(0, 1, 1, 1))

    def transpose_external(operator):
        return s.Matrix(na * nb, na * nb,
                        lambda i, j: operator[(j // nb) * nb + i % nb,
                                              (i // nb) * nb + j % nb])

    compressed = projection * matrix * projection
    moved = transpose_external(compressed)
    check("partial transpose commutes with real diagonal product compression",
          moved == projection * transpose_external(matrix) * projection)
    check("compressed partial transpose preserves Frobenius norm",
          s.trace(compressed.T * compressed) == s.trace(moved.T * moved))
    check("compressed support dimension is product rank six", projection.rank() == 6)


def main():
    result = {"product_fixture": product_fixture(),
              "nonlinear_gap_fixture": nonlinear_gap_fixture(),
              "small_eigenvalue_fixture": small_eigenvalue_fixture()}
    product_partial_transpose_fixture()
    result["checks"] = len(CHECK)
    result["check_name"] = CHECK
    result["status"] = "pass"
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
