"""Exact finite Ward-jet checks for the free-field crossing attempt.

Run: uv run --no-project python script/verify_ward.py [--output result.json]
Only SymPy and the standard library are required. All comparisons are
exact; stdout is a single JSON object, with rational values as strings.
"""

import argparse
from itertools import product
import json
from pathlib import Path

import sympy as s


def exact(value):
    return s.factor(s.simplify(value))


def run():
    r = s.Rational(1, 2)
    b, k = s.symbols("b k", real=True)
    axis = [s.Matrix([1, 0, 0]), s.Matrix([0, 1, 0]), s.Matrix([0, 0, 1])]
    y = r * axis[2]
    sign = [-1, -1, 1]

    def one_particle(u, v, delta=s.Rational(1, 2)):
        return (1 - 2 * u.dot(v) + u.dot(u) * v.dot(v)) ** (-delta)

    def pair_kernel(bra_center, ket_center, delta=s.Rational(1, 2)):
        # The pair normalization is (2r)^(2delta) on each side.
        return (2*r)**(4*delta) * (
            one_particle(bra_center+y, ket_center+y, delta)
            * one_particle(bra_center-y, ket_center-y, delta)
            + one_particle(bra_center+y, ket_center-y, delta)
            * one_particle(bra_center-y, ket_center+y, delta)
        )

    # Q^2 by one independent midpoint Hessian on each side of the kernel.
    q2_both = s.Integer(0)
    for i, j in product(range(3), repeat=2):
        kernel = pair_kernel(b*axis[i], k*axis[j])
        fourth = s.diff(s.diff(kernel, b, 2).subs(b, 0), k, 2).subs(k, 0)
        q2_both += r**4 * sign[i] * sign[j] * fourth
    q2_both = exact(q2_both)
    assert q2_both == s.Rational(262272128, 11390625)

    # An intentionally incorrect operation: iterate the frozen antipodal Q.
    x, z = s.symbols("x z", real=True)
    zero = s.zeros(3, 1)
    frozen = s.Integer(0)
    for i, j in product(range(3), repeat=2):
        if i == j:
            kernel = pair_kernel(zero, x*axis[i])
            fourth = s.diff(kernel, x, 4).subs(x, 0)
        else:
            kernel = pair_kernel(zero, x*axis[i]+z*axis[j])
            fourth = s.diff(s.diff(kernel, x, 2).subs(x, 0), z, 2).subs(z, 0)
        frozen += r**4 * sign[i] * sign[j] * fourth
    frozen = exact(frozen)
    assert frozen == s.Rational(39772928, 11390625)

    # Full off-slice Q composition. These are the terms lost by freezing:
    # second midpoint derivatives of its A coefficient, and first midpoint
    # derivatives of B. The normalizing |Y| factor must also be differentiated.
    y0, y1, y2 = s.symbols("y0 y1 y2", real=True)
    Y = s.Matrix([y0, y1, y2])
    a0 = 1 - 2*y.dot(Y) + r*r*Y.dot(Y)
    a1 = 1 + 2*y.dot(Y) + r*r*Y.dot(Y)
    b0, b1 = r*r*Y-y, r*r*Y+y
    hessian = 4*r*s.sqrt(Y.dot(Y)) * (
        -2*r*r*(a0**-2+a1**-2)*s.eye(3)
        + 4*(b0*b0.T/a0**3+b1*b1.T/a1**3)
    )
    at_axis = {y0: 0, y1: 0, y2: r}
    extra_a = r*r*(-2*hessian[0,0]-2*hessian[1,1]+6*hessian[2,2])
    extra_b = 4*r**3*(
        -s.diff(hessian[0,0], y2)-s.diff(hessian[1,1], y2)
        + s.diff(hessian[2,2], y2)
    ) - 8*r**3*(s.diff(hessian[0,2], y0)+s.diff(hessian[1,2], y1))
    q2_full = exact(frozen + (extra_a+extra_b).subs(at_axis))
    assert q2_full == q2_both

    q = s.symbols("q", positive=True)
    c = s.symbols("c", real=True)
    aminus, aplus = 1+q*q-2*q*c, 1+q*q+2*q*c
    K = 4*q*(1/aminus+1/aplus)
    QK = 8*q**3*(
        (4*(q-c)**2-aminus)/aminus**3
        + (4*(q+c)**2-aplus)/aplus**3
    )
    D = lambda f: q*s.diff(f, q)
    J = lambda f: 2*c*s.diff(f, c)-(1-c*c)*s.diff(f, c, 2)
    evaluate = lambda f: exact(f.subs({q: s.Rational(1,4), c: 1}))

    H = s.Matrix([
        [evaluate(K), evaluate(D(K)), evaluate(QK), evaluate(J(K))],
        [evaluate(D(K)), evaluate(D(D(K))), evaluate(D(QK)), evaluate(D(J(K)))],
        [evaluate(QK), evaluate(D(QK)), q2_full, evaluate(J(QK))],
        [evaluate(J(K)), evaluate(D(J(K))), evaluate(J(QK)), evaluate(J(J(K)))],
    ])
    expected = s.Matrix([
        [s.Rational(544,225), s.Rational(11296,3375), s.Rational(22592,16875), s.Rational(139264,50625)],
        [s.Rational(11296,3375), s.Rational(110432,16875), s.Rational(1385536,253125), s.Rational(7626752,759375)],
        [s.Rational(22592,16875), s.Rational(1385536,253125), s.Rational(262272128,11390625), s.Rational(35946496,2278125)],
        [s.Rational(139264,50625), s.Rational(7626752,759375), s.Rational(35946496,2278125), s.Rational(330612736,11390625)],
    ])
    assert H == expected
    minors = [exact(H[:i,:i].det()) for i in range(1,5)]
    assert all(value > 0 for value in minors)
    bad = H[:3,:3].copy()
    bad[2,2] = frozen
    bad_det = exact(bad.det())
    assert bad_det == -s.Rational(2463091342180352,129746337890625)

    # Direct midpoint derivatives check the closed first-Q formula. Its
    # low-energy P2 coefficient also matches the independent Fock split.
    low_level = []
    for delta, expected_p2 in [(s.Rational(1,2), s.Rational(128,3)),
                               (s.Rational(3,4), s.Integer(128))]:
        direct_q = s.Integer(0)
        for j in range(3):
            kernel = pair_kernel(zero, k*axis[j], delta)
            direct_q += r*r*sign[j]*s.diff(kernel, k, 2).subs(k, 0)
        closed_q = (4*q)**(2*delta)*4*delta*q*q*(
            (4*(q-c)**2-aminus)/aminus**(2*delta+2)
            + (4*(q+c)**2-aplus)/aplus**(2*delta+2)
        )
        assert exact(direct_q) == evaluate(closed_q)
        leading = 4**(2*delta)*8*delta*(4*c*c-1)
        p2 = exact(s.Rational(5,2)*s.integrate(leading*s.legendre(2,c),(c,-1,1)))
        descendant = 4**(2*delta)*16*delta/(3*(2*delta+1))
        assert p2 == expected_p2 == exact(descendant*4*(2*delta+1))
        low_level.append({"external_dimension": str(delta), "energy": str(2*delta+2),
                          "Q_P2_coefficient": str(p2), "direct_Q_at_configuration": str(exact(direct_q))})

    bounds = []
    cases = [
        ("1,D", H[:2,:2], s.Matrix([1,s.Rational(7,2)]), s.Rational(205568,1369809)),
        ("1,D,Q", H[:3,:3], s.Matrix([1,s.Rational(7,2),0]), s.Rational(1037375488,10297043811)),
        ("1,D,Q,J2", H, s.Matrix([1,s.Rational(7,2),0,6]), s.Rational(218989987840,2352211192241)),
    ]
    for name, moment, target, expected_normalized in cases:
        bound = exact(1/(target.T*moment.inv()*target)[0])
        normalized = exact(bound/H[0,0])
        assert normalized == expected_normalized
        bounds.append({"basis": name, "raw": str(bound), "normalized": str(normalized)})
    stress = s.Matrix([1,3,0,6])
    stress_bound = exact(1/(stress.T*H.inv()*stress)[0])
    assert stress_bound == s.Rational(372282979328,979845153705)
    assert stress_bound > s.Rational(1,4)

    return {
        "status": "pass",
        "arithmetic": "exact SymPy rational and symbolic differentiation",
        "radius": "1/2", "q": "1/4", "c": "1",
        "basis": ["1", "D", "Q", "J2"],
        "gram": [[str(value) for value in H.row(i)] for i in range(4)],
        "leading_principal_minor": [str(value) for value in minors],
        "Q2_bra_ket": str(q2_both), "Q2_full_composition": str(q2_full),
        "incorrect_frozen_Q2": str(frozen), "incorrect_frozen_gram_determinant": str(bad_det),
        "low_level_Q": low_level,
        "target_energy": "7/2", "atom_bound": bounds,
        "stress_atom_bound": str(stress_bound), "actual_stress_atom_mass": "1/4",
        "scope": "known free-field jet calibration; no interacting crossing optimization executed",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(run(), indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered)
    print(rendered, end="")


if __name__ == "__main__":
    main()
