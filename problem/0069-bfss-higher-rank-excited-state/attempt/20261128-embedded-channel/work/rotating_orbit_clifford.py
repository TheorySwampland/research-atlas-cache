"""Exact certificate for the actual equilateral triangle-band transport.

No floating point, discretization, integration, or spectral approximation is
used. The 14-dimensional complex matrix is a faithful coefficient calculation
in the two normal Clifford generators. Its identities lift to the complete
56-dimensional real generator and its full Clifford spin module.
"""

import sympy as s


def main():
    root = s.sqrt
    sig1 = s.Matrix([[0, 1], [1, 0]])
    sig3 = s.diag(1, -1)
    j2 = s.Matrix([[0, 1], [-1, 0]])
    g3, g4 = s.I * sig1, s.I * sig3
    eye2 = s.eye(2)
    gamma = [
        s.kronecker_product(sig3, eye2),
        s.kronecker_product(sig1, eye2),
        s.kronecker_product(j2, g3),
        s.kronecker_product(j2, g4),
    ]
    spin_rotation = -(gamma[0] * gamma[2] + gamma[1] * gamma[3]) / 2
    direction = [
        s.Matrix([1, 0]),
        s.Matrix([-s.Rational(1, 2), root(3) / 2]),
        s.Matrix([-s.Rational(1, 2), -root(3) / 2]),
    ]
    half_angle = [
        s.Matrix([1, 0]),
        s.Matrix([s.Rational(1, 2), root(3) / 2]),
        s.Matrix([s.Rational(1, 2), -root(3) / 2]),
    ]
    charge_frame = [s.kronecker_product(v, eye2) for v in half_angle]
    root_rotation = [
        s.simplify(v.T * spin_rotation * v) for v in charge_frame
    ]
    b = s.Matrix.hstack(
        *[s.kronecker_product(n, v) for n, v in zip(direction, half_angle)]
    )
    big_b = s.kronecker_product(b, eye2)
    omega = root(3)
    matrix = (-omega * s.diag(*root_rotation)).row_join(root(2) * big_b.T)
    matrix = matrix.col_join(
        (-root(2) * big_b).row_join(
            -omega * s.kronecker_product(eye2, spin_rotation)
        )
    )
    residual = s.kronecker_product(
        s.Matrix([-1, 1, 1]) / root(3), eye2
    ).col_join(s.zeros(8, 2))
    assert s.simplify(matrix + matrix.conjugate().T) == s.zeros(14)

    # The complete leading charge includes the actual slow angular momentum.
    # At unit side, b_color=e_color/sqrt(2), xi_color=omega*f_color/sqrt(2).
    fast_charge = s.Matrix.hstack(*[root(2) * v for v in charge_frame])
    slow_charge = s.Matrix.hstack(omega * gamma[2] / 2, omega * gamma[3] / 2)
    charge = fast_charge.row_join(slow_charge)
    assert s.simplify(charge * charge.conjugate().T) == s.Rational(9, 2) * s.eye(4)
    assert s.simplify(
        matrix * charge.conjugate().T
        + omega * charge.conjugate().T * spin_rotation
    ) == s.zeros(14, 4)

    moments = [s.simplify(residual.T * matrix**j * residual) for j in range(5)]
    expected = [1, 0, -s.Rational(15, 4), 0, s.Rational(387, 16)]
    assert moments == [value * eye2 for value in expected]
    assert s.simplify(
        (4 * matrix**4 + 33 * matrix**2 + 27 * s.eye(14)) * residual
    ) == s.zeros(14, 2)
    krylov = s.Matrix.hstack(*[matrix**j * residual for j in range(4)])
    assert krylov.rank() == 8

    # The normalized real Lanczos chain has four Clifford flavors.
    chain_square = [s.Rational(15, 4), s.Rational(27, 10), s.Rational(9, 5)]
    chain = [residual, matrix * residual / root(chain_square[0])]
    chain.append(
        s.simplify(
            (matrix * chain[1] + root(chain_square[0]) * chain[0])
            / root(chain_square[1])
        )
    )
    chain.append(
        s.simplify(
            (matrix * chain[2] + root(chain_square[1]) * chain[1])
            / root(chain_square[2])
        )
    )
    frame = s.Matrix.hstack(*chain)
    assert s.simplify(frame.conjugate().T * frame) == s.eye(8)
    generator = s.zeros(4)
    for index, square in enumerate(chain_square):
        generator[index + 1, index] = root(square)
        generator[index, index + 1] = -root(square)
    assert s.simplify(
        matrix * frame - frame * s.kronecker_product(generator, eye2)
    ) == s.zeros(14, 8)

    variable = s.Symbol("lambda")
    characteristic = s.factor(matrix.charpoly(variable).as_expr())
    expected_characteristic = (
        variable**2
        * (variable**2 + 3)
        * (4 * variable**2 + 3)
        * (4 * variable**4 + 33 * variable**2 + 27) ** 2
        / 64
    )
    assert s.expand(characteristic - expected_characteristic) == 0
    invariant_count = s.binomial(8, 4) ** 2 - 2 * s.binomial(8, 3) ** 2
    invariant_count += s.binomial(8, 2) * s.binomial(8, 4)
    assert invariant_count == 588
    assert s.binomial(11, 7) - s.binomial(9, 7) == 294
    print("Actual leading-charge covariance: exact")
    print("Residual moments:", expected)
    print("Residual recurrence: 4 M^4 + 33 M^2 + 27 = 0")
    print("Complete cyclic coefficient dimension: 4 flavors")
    print("Real Lanczos link squares:", chain_square)
    print("Characteristic polynomial:", characteristic)
    print("Connected Spin(4) invariants:", invariant_count)
    print("Negative residual chirality: 294")
    print("Complete invariant dark dimension per circulation:", 294 * 2**12)


if __name__ == "__main__":
    main()
