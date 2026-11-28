#!/usr/bin/env python3
"""Exact invariant check for actual endpoint transport.

This uses rational/algebraic matrix identities only. There is no
trajectory integration, numerical sampling, or spectral discretization.
"""
import sympy as s


def main():
    rt = s.sqrt
    om = rt(3)
    simp = lambda x: x.applyfunc(s.simplify)
    fast = s.Matrix([
        [-om / 2, 0, 0],
        [0, om / 4, s.Rational(3, 4)],
        [0, s.Rational(3, 4), -om / 4],
    ])
    yuk = s.Matrix([
        [rt(2), s.Rational(1, 2), 0],
        [0, 0, rt(3) / 2],
        [0, 0, rt(3) / 2],
        [0, s.Rational(3, 2), 0],
    ])
    cart = s.diag(
        s.Matrix([[-om, om], [om, -om]]) / 2,
        s.Matrix([[om, om], [om, om]]) / 2,
    )
    angular = s.diag(fast, cart)
    Y = s.zeros(3).row_join(yuk.T).col_join(yuk.row_join(s.zeros(4)))
    H = angular + Y
    r = s.Matrix([1 / rt(3), rt(s.Rational(2, 3)), 0, 0, 0, 0, 0])
    w = s.Matrix([-rt(2), 1, -om, -om, -om, -om, om]) / rt(18)
    assert simp(H * w - om * w / 2) == s.zeros(7, 1)
    assert (w.T * w)[0] == 1

    # Original actual Lanczos phases in the real +i commutant sector.
    a1, a2, a3 = rt(15) / 2, rt(s.Rational(27, 10)), 3 / rt(5)
    F = [r, simp(s.I * H * r / a1)]
    F.append(simp((s.I * H * F[1] + a1 * F[0]) / a2))
    F.append(simp((s.I * H * F[2] + a2 * F[1]) / a3))
    phases = [1, s.I, 1, s.I]
    ell = [simp(f / phase) for f, phase in zip(F, phases)]
    L = s.Matrix.hstack(*ell, w)
    assert simp(L.conjugate() - L) == s.zeros(7, 5)
    assert simp(L.T * L) == s.eye(5)
    S4 = sum(((-1)**j * e * e.T for j, e in enumerate(ell)), s.zeros(7))
    PA = sum((e * e.T for e in ell), s.zeros(7))
    assert simp(S4 * S4 - PA) == s.zeros(7)
    assert simp(H * S4 + S4 * H) == s.zeros(7)

    # The spectator phase W0=iw is checked in the same faithful block
    # used by the existing source certificate, with no changed convention.
    g3 = s.I * s.Matrix([[0, 1], [1, 0]])
    g4 = s.I * s.diag(1, -1)
    jr = s.Matrix([[0, 1], [-1, 0]])
    I2 = s.eye(2)
    W = s.Matrix.vstack(
        2 * rt(2) * g4, rt(2) * g4 - rt(6) * g3,
        rt(2) * g4 + rt(6) * g3,
        -2 * rt(3) * I2, 2 * rt(3) * jr,
        -2 * rt(3) * jr, -2 * rt(3) * I2,
    ) / rt(72)
    Ep = s.zeros(14, 7)
    Ep[0, 0] = -1
    Ep[2, 1] = Ep[4, 1] = 1 / rt(2)
    Ep[3, 2], Ep[5, 2] = 1 / rt(2), -1 / rt(2)
    for row, col, val in ((6, 3, -s.I), (9, 4, -s.I),
                          (11, 5, s.I), (12, 6, s.I)):
        Ep[row, col] = val
    assert simp(Ep.H * W[:, 0] - s.I * w) == s.zeros(7, 1)

    ef = s.Matrix([1 / rt(3), -1 / rt(6), 1 / rt(2), 0, 0, 0, 0])
    ec = s.Matrix([0, 0, 0, -1, -1, -1, 1]) / 2
    N = ef.row_join(ec)
    P2 = N * N.T
    P5 = s.eye(7) - P2
    assert simp(N.T * N) == s.eye(2)
    assert simp(P2 * angular - angular * P2) == s.zeros(7)
    assert simp(P2 * Y - Y * P2) == s.zeros(7)
    assert simp(P2 * r) == s.zeros(7, 1)
    assert simp(N.T * H * N) == s.Matrix([
        [-om / 2, -rt(s.Rational(3, 2))],
        [-rt(s.Rational(3, 2)), 0],
    ])
    assert simp(w + ef / rt(3) - rt(s.Rational(2, 3)) * ec) == s.zeros(7, 1)
    charge_minus = rt(s.Rational(2, 3)) * ef + ec / rt(3)
    assert simp(H * charge_minus + om * charge_minus) == s.zeros(7, 1)

    q0 = s.Matrix([2 * rt(6) / 3, -2 * rt(3) / 3, -2,
                   1, -1, 1, 1]) / rt(12)
    assert simp(H * q0) == s.zeros(7, 1)
    assert (q0.T * q0)[0] == 1
    S5 = S4 - q0 * q0.T
    assert simp(S5 * S5 - P5) == s.zeros(7)
    assert simp(S5 * r - r) == s.zeros(7, 1)
    assert simp(S5 * angular + angular * S5) == s.zeros(7)
    assert simp(S5 * Y + Y * S5) == s.zeros(7)
    lam = s.symbols("lam", positive=True, real=True)
    H_breathing = angular / lam**2 + Y / rt(lam)
    assert simp(P2 * H_breathing - H_breathing * P2) == s.zeros(7)
    assert simp(S5 * H_breathing + H_breathing * S5) == s.zeros(7)

    # Entire anisotropic 2-by-5 block, as a parameter identity.
    p, q, aa, cc, om1, om2 = s.symbols(
        "p q aa cc om1 om2", positive=True, real=True
    )
    kg = q**2 - p**2
    Fg = s.Matrix([
        [-om2 / 2, 0, 0],
        [0, om2 * kg / 2, om1 * p * q],
        [0, om1 * p * q, -om2 * kg / 2],
    ])
    Cg = s.Matrix([
        [rt(2 / cc), p / rt(aa), 0],
        [0, 0, q / rt(aa)],
        [0, 0, rt(3) * p / rt(aa)],
        [0, rt(3) * q / rt(aa), 0],
    ])
    Tg = s.diag(s.Matrix([[-om2, om1], [om1, -om2]]) / 2,
                s.Matrix([[om2, om1], [om1, om2]]) / 2)
    Hg = Fg.row_join(Cg.T).col_join(Cg.row_join(Tg))
    complement = s.Matrix.hstack(
        r,
        s.Matrix([-1 / rt(3), 1 / rt(6), 1 / rt(2), 0, 0, 0, 0]),
        s.Matrix([0, 0, 0, 1, -1, 0, 0]) / rt(2),
        s.Matrix([0, 0, 0, 0, 0, 1, 1]) / rt(2),
        s.Matrix([0, 0, 0, 1, 1, -1, 1]) / 2,
    )
    assert simp(complement.T * complement) == s.eye(5)
    assert simp(N.T * complement) == s.zeros(2, 5)
    u0 = rt(6) / (6 * rt(cc)) - rt(6) * p / (3 * rt(aa))
    expected = s.Matrix([
        [rt(3) * om1 * p * q / 3 - om2 * (kg + 1) / 6,
         om2 * (1 - 2 * kg) / 6,
         rt(3) / (3 * rt(cc)) - rt(3) * p / (6 * rt(aa)) - q / (2 * rt(aa)),
         (rt(3) * p - q) / (2 * rt(aa)), u0],
        [rt(6) * (-1 / rt(cc) - p / rt(aa) + rt(3) * q / rt(aa)) / 6,
         u0, 0, 0, (om2 - om1) / 2],
    ])
    assert simp(N.T * Hg * complement - expected) == s.zeros(2, 5)

    # The inputs are the complete corrected first jet already certified
    # in forbidden_transport_check.py; this check pays the new invariant
    # combinations, without recomputing that Sylvester solve.
    c1 = -s.Rational(193, 2470) * rt(5)
    c2 = s.Rational(87, 3458) * rt(7)
    c3 = s.Rational(81, 2470) * rt(30)
    delta = s.factor(4 * (-c1**2 + c2**2 - c3**2))
    ea = s.Rational(48, 479) * rt(42)
    eb = -s.Rational(639, 1916) * rt(3)
    gamma = s.factor(eb**2 - ea**2)
    assert delta == -s.Rational(99692, 427063)
    assert gamma == -s.Rational(675, 7664)
    print("Original flavor phases and real-form identities hold.")
    print("Entire breathing 5+2 split and rank-five chiral form hold.")
    print("Active Sylvester form anticommutes with the actual well matrix.")
    print("Complete anisotropic 2-by-5 block holds as a parameter identity.")
    print("External factor at the well:", gamma)
    print("Active pair Gram factor at the well:", delta)


if __name__ == "__main__":
    main()
