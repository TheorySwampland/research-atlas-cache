#!/usr/bin/env python3
"""Exact charge/first-jet check for actual forbidden transport.

Only algebraic arithmetic is used.  The physical complex scalar is
not conjugated by the Clifford transpose.  No parameter sampling,
floating-point spectral calculation, or trajectory integration occurs.
"""
from pathlib import Path
import runpy
import sympy as s


def main():
    root = Path(__file__).parent
    quantum = runpy.run_path(str(root / "quantum_shape_correction.py"))
    data = quantum["main"]()
    shape = runpy.run_path(str(root / "shape_transport_jet.py"))
    simp = lambda a: a.applyfunc(s.simplify)
    sharp = data["sharp"]
    M, Mq, R, Rq = (data[k] for k in ("M", "Mq", "R", "Rq"))
    J, K, D = (data[k] for k in ("J", "K", "D"))
    L = shape["L"]
    nu = s.sqrt(42) / 2

    # Actual Agmon linear momentum: p_a=i*nu*q_a.
    Lq = simp((shape["Ldot"] + s.I * nu * shape["Lrad"]) / s.sqrt(2))
    T0f = -s.I * s.sqrt(3) * shape["T"]
    Tqf = -s.I * shape["T1"] / s.sqrt(2)
    Af0, Afq = -s.I * M, -s.I * Mq
    assert simp(nu * sharp(Lq) - Af0 * sharp(Lq)
                - Afq * sharp(L) - sharp(Lq) * T0f
                - sharp(L) * Tqf) == s.zeros(14, 4)
    assert simp(Lq * R + L * Rq) == s.zeros(4, 2)
    assert simp(Lq * sharp(L) + L * sharp(Lq)) == s.zeros(4)
    assert simp(L * D) == s.zeros(4, 2)
    assert simp(L * data["D_external"]) == s.zeros(4, 2)

    # The actual four-flavor Lanczos frame, with its fixed orientation.
    a1, a2, a3 = s.sqrt(15) / 2, s.sqrt(s.Rational(27, 10)), 3 / s.sqrt(5)
    F = [R]
    F.append(simp(M * F[0] / a1))
    F.append(simp((M * F[1] + a1 * F[0]) / a2))
    F.append(simp((M * F[2] + a2 * F[1]) / a3))
    g4 = shape["g4"]
    expected = [
        -s.Rational(193, 2470) * s.sqrt(5) * g4,
        -s.I * s.Rational(87, 3458) * s.sqrt(7) * g4,
        s.Rational(81, 2470) * s.sqrt(30) * g4,
    ]
    for frame, value in zip(F[1:], expected):
        assert simp(sharp(frame) * D - value) == s.zeros(2)
    W0 = shape["W"] / s.sqrt(72)
    external = (s.I * s.Rational(48, 479) * s.sqrt(42) * s.eye(2)
                - s.Rational(639, 1916) * s.sqrt(3) * g4)
    assert simp(sharp(W0) * D - external) == s.zeros(2)
    assert simp((s.eye(14) - W0 * sharp(W0)) * data["D_external"]) == s.zeros(14, 2)

    # Entire isosceles coefficient family: exact parameter identities.
    ph, qh, aa, cc, om1, om2 = s.symbols(
        "ph qh aa cc om1 om2", positive=True, real=True
    )
    eye2 = s.eye(2)
    z2 = s.diag(1, -1)
    x2 = s.Matrix([[0, 1], [1, 0]])
    g3, g4 = shape["g3"], shape["g4"]
    Tg = (om2 * s.kronecker_product(z2, g4)
          - om1 * s.kronecker_product(x2, g3)) / 2
    Sr = [
        s.Matrix.vstack(eye2, s.zeros(2)),
        s.Matrix.vstack(ph * eye2, qh * eye2),
        s.Matrix.vstack(ph * eye2, -qh * eye2),
    ]
    roots = [
        s.sqrt(2) * s.Matrix([1, 0]),
        s.Matrix([-1, s.sqrt(3)]) / s.sqrt(2),
        s.Matrix([-1, -s.sqrt(3)]) / s.sqrt(2),
    ]
    Bg = s.Matrix.hstack(*[
        s.kronecker_product(alpha, frame) / s.sqrt(2 * freq)
        for alpha, frame, freq in zip(roots, Sr, (cc, aa, aa))
    ])
    Kg = s.diag(*[sharp(frame) * Tg * frame for frame in Sr])
    Mg = (-Kg).row_join(s.sqrt(2) * sharp(Bg)).col_join(
        (-s.sqrt(2) * Bg).row_join(-s.kronecker_product(eye2, Tg))
    )
    swap = s.Matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
    Jcal = s.diag(s.kronecker_product(swap, g4),
                  s.kronecker_product(s.kronecker_product(z2, z2), g4))
    assert simp(Jcal * Mg - Mg * Jcal) == s.zeros(14)
    h0, h1 = s.symbols("h0 h1", real=True)
    Rg = s.kronecker_product(s.Matrix([h0, h1, h1]), eye2).col_join(s.zeros(8, 2))
    assert simp(Jcal * Rg - Rg * g4) == s.zeros(14, 2)
    assert simp(Jcal * Jcal) == -s.eye(14)

    # Fixed phasing and signs in (G.5); no physical fiber is truncated.
    Ep = s.zeros(14, 7)
    Ep[0, 0] = -1
    Ep[2, 1] = Ep[4, 1] = 1 / s.sqrt(2)
    Ep[3, 2], Ep[5, 2] = 1 / s.sqrt(2), -1 / s.sqrt(2)
    for row, col, value in ((6, 3, -s.I), (9, 4, -s.I),
                            (11, 5, s.I), (12, 6, s.I)):
        Ep[row, col] = value
    assert simp(Ep.H * Ep) == s.eye(7)
    assert simp(Jcal * Ep - s.I * Ep) == s.zeros(14, 7)
    Fg = s.Matrix([
        [-om2 / 2, 0, 0],
        [0, om2 * (qh**2 - ph**2) / 2, om1 * ph * qh],
        [0, om1 * ph * qh, -om2 * (qh**2 - ph**2) / 2],
    ])
    Ct = s.Matrix([
        [s.sqrt(2 / cc), ph / s.sqrt(aa), 0],
        [0, 0, qh / s.sqrt(aa)],
        [0, 0, s.sqrt(3) * ph / s.sqrt(aa)],
        [0, s.sqrt(3) * qh / s.sqrt(aa), 0],
    ])
    Td = s.diag(s.Matrix([[-om2, om1], [om1, -om2]]) / 2,
                s.Matrix([[om2, om1], [om1, om2]]) / 2)
    H = Fg.row_join(Ct.T).col_join(Ct.row_join(Td))
    assert simp((-s.I * Mg) * Ep - Ep * H) == s.zeros(14, 7)
    assert simp(Ep.H * Rg[:, 0]) == s.Matrix([-h0, s.sqrt(2) * h1, 0, 0, 0, 0, 0])
    print("Actual imaginary-time Ward identity holds to the audited first jet.")
    print("Corrected external direction lies in the original non-charge eight-space.")
    print("All three active quaternionic blocks and the external block agree exactly.")
    print("Entire isosceles commutant, fixed phasing, and cooperative 7x7 equation hold.")


if __name__ == "__main__":
    main()
