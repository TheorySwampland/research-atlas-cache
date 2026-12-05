# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "sympy"]
# ///
"""Exact checks for the marked isogeny trace and the virtual character seeds."""

from itertools import product
from math import comb, gcd

import numpy as np
import sympy as sp


def check_level(ell, equation, shift, fricke_constant, fricke_inverse, j, t):
    polynomial = sp.Poly(equation, t)
    degree = ell + 1
    assert polynomial.degree() == degree and polynomial.LC() == 1
    marked = sp.zeros(degree)
    for col in range(degree - 1):
        marked[col + 1, col] = 1
    for row in range(degree):
        marked[row, -1] = -polynomial.nth(row)
    identity = sp.eye(degree)
    lift = marked + shift * identity
    assert sp.expand(lift.trace() - j) == 0
    for k in range(degree):
        at_zero = (marked.subs(j, 0) ** k).trace()
        expected = 3 * (-256) ** k if ell == 2 else (-27) ** k + 3 * (-243) ** k
        assert at_zero == expected and at_zero % degree == 0

    j_at_level = (equation + j * t**ell) / t**ell
    fricke_j = j_at_level.subs(t, fricke_inverse / t)
    cm_points = [-256] * 3 if ell == 2 else [-27] + [-243] * 3
    cm_quotients = [fricke_j.subs(t, point) for point in cm_points]
    assert cm_quotients == ([54000] * 3 if ell == 2 else [0] + [-12288000] * 3)

    monster = marked + fricke_constant * identity + fricke_inverse * marked.inv()
    assert sp.expand(monster.trace() - j + 744) == 0
    lattice = j**2 - 958 * j
    lifts = []
    for jet in [2 * (j - 958), 2 * j - 1244]:
        residual = sp.Poly(2 * lattice - j * jet, j)
        assert all(c % degree == 0 for c in residual.all_coeffs())
        function = jet * lift + residual.as_expr() / degree * identity
        assert sp.expand(function.trace() - 2 * lattice) == 0
        lifts.append(function)
    defect = lifts[1] - lifts[0] - 672 * (lift - j / degree * identity)
    assert defect.applyfunc(sp.expand) == sp.zeros(degree)
    raw_residue = sp.expand(2 * lattice - j * sp.diff(lattice, j))
    assert raw_residue == -958 * j and 958 % degree != 0
    component = 4 * (j - 958) * lift
    assert sp.expand(component.trace() - 4 * lattice) == 0
    print(f"Level {ell}: trace basis, CM fiber, Monster and both charge lifts verified")


def check_lattice():
    root_count = 2 + 2 * 240
    lattice_weight_one = 48 + root_count
    orbifold_weight_one = root_count // 2
    lattice_linear = lattice_weight_one - 2 * 744
    orbifold_linear = orbifold_weight_one - 2 * 744
    constant_j_squared = 744**2 + 2 * 196884
    lattice_critical = constant_j_squared + lattice_linear * 744
    twined_critical = comb(49, 2) - 48
    orbifold_critical, remainder = divmod(lattice_critical + twined_critical, 2)
    assert remainder == 0
    orbifold_constant = orbifold_critical - constant_j_squared - orbifold_linear * 744
    assert (lattice_linear, orbifold_linear, orbifold_constant) == (-958, -1247, 98304)
    assert (lattice_critical, twined_critical, orbifold_critical) == (234552, 1128, 117840)
    print("Charge 48: lattice and inversion-orbifold polynomials verified")
    return orbifold_constant


def paley_matrix():
    finite = list(range(1, 11)) + [0]
    squares = {value**2 % 11 for value in range(1, 11)}
    matrix = np.zeros((12, 12), dtype=np.int64)
    matrix[0, 1:] = 1
    matrix[1:, 0] = -1
    for row, x in enumerate(finite, start=1):
        for col, y in enumerate(finite, start=1):
            if x != y:
                matrix[row, col] = 1 if (y - x) % 11 in squares else -1
    return matrix


def check_ternary_code():
    # Pei (3.1)-(3.14), using the Paley construction instead of a stored table.
    hadamard = np.array([[1, 1, 1, 1], [1, 1, -1, -1],
                         [1, -1, 1, -1], [1, -1, -1, 1]], dtype=np.int64)
    orthogonal = np.kron(np.eye(3, dtype=np.int64), hadamard)
    paley = paley_matrix()
    unit = np.eye(12, dtype=np.int64)
    assert np.array_equal(orthogonal @ orthogonal.T, 4 * unit)
    assert np.array_equal(paley @ paley.T, 11 * unit)
    boundary = [3, 5, 8]
    projection = np.zeros_like(unit)
    projection[boundary, boundary] = 1
    internal = orthogonal @ (unit - projection) @ paley
    external = orthogonal @ projection @ paley
    zero = np.zeros_like(unit)
    generator_right = np.block([[internal, external, zero], [zero, internal, external],
                                [-external, zero, internal]])
    assert not np.any((generator_right @ generator_right.T + np.eye(36, dtype=np.int64)) % 3)

    spins = np.array(list(product([1, -1], repeat=12)), dtype=np.int64)
    spin_parity = spins.prod(axis=1)
    block = spins @ orthogonal % 3
    radix = np.array([9, 3, 1], dtype=np.int64)
    outgoing = block[:, boundary] @ radix
    block[:, boundary] = 0
    states = np.array(list(product(range(3), repeat=3)), dtype=np.int64)
    signed = np.zeros((27, 27), dtype=np.int64)
    counted = np.zeros_like(signed)
    sign = np.array([0, 1, -1], dtype=np.int64)
    for i, state in enumerate(states):
        joined = block.copy()
        joined[:, boundary] = state
        signed_word = sign[(joined @ paley) % 3].prod(axis=1) * spin_parity
        np.add.at(signed[i], outgoing, signed_word)
        np.add.at(counted[i], outgoing, np.abs(signed_word))

    opposite = ((-states) % 3) @ radix
    rows = np.arange(len(states))
    # Row sums of absolute values are at most 2**12, even before sign cancellation.
    assert np.all(counted.sum(axis=1) <= 2**12)
    assert 27 * (2**12)**3 < 2**63

    def twisted_trace(matrix, power):
        return int(np.linalg.matrix_power(matrix, power)[opposite, rows].sum())

    indices = [twisted_trace(signed, k) for k in (1, 2, 3)]
    full_support = twisted_trace(counted, 3)
    assert indices == [0, -240, -24] and full_support == 83000
    print(f"Rank 72: self-dual code, signed traces {indices}, {full_support} full-support words")
    return abs(indices[-1])


def cyclic_constant(value, prime):
    quotient, remainder = divmod(value**prime + (prime**2 - 1) * value, prime)
    assert remainder == 0
    return quotient


def check_assembly(orbifold_constant, code_index):
    c1 = (744 - 708) - (744 - 720)
    c2 = gcd(c1**2, cyclic_constant(c1, 2), orbifold_constant)
    c3 = gcd(cyclic_constant(c1, 3), c1 * c2, code_index // 2)
    c4 = gcd(cyclic_constant(c2, 2), c2**2, c1 * c3)
    constants = [1, c1, c2, c3, c4]
    assert constants == [1, 12, 6, 4, 3]
    assert -comb(74, 3) + 72**2 - 72 == -59712 and (-59712) % 8 == 0
    assert 19 * c4**3 - 2 * c3**4 == 1
    for n in range(1, 121):
        witnesses = [c4**(n // 4) * constants[n % 4],
                     c3**(n // 3) * constants[n % 3], c1**n]
        assert gcd(*witnesses) == 12 // gcd(12, n)
        for k in range(1, n + 1):
            m = n - k
            assert m % 4 <= 3 * k and m % 3 <= 3 * k
            assert gcd(c4**(m // 4), c3**(m // 3)) == 1
    for r in range(16):
        for i in range(r + 1):
            value = sum((-1)**(k - 1) * comb(r + 1, k) * comb(k, i)
                        for k in range(1, r + 2))
            assert value == int(i == 0)
    print("Virtual constants 12, 6, 4, 3; assembly through n=120; interpolation through r=15")


if __name__ == "__main__":
    j, t = sp.symbols("j t")
    check_level(2, (t + 256)**3 - j * t**2, 256, 24, 4096, j, t)
    check_level(3, (t + 27) * (t + 243)**3 - j * t**3, 189, 12, 729, j, t)
    check_assembly(check_lattice(), check_ternary_code())
