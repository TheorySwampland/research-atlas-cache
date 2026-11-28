"""Exact static quintic polynomial certificate for rotating-well-escape-crest.md.

This uses symbolic rational/algebraic arithmetic only. It computes the connected
fast-algebraic degree-five component, not the complete slow Weyl/frame K3 or a
radiation amplitude. See C.34--C.43 and the explicit scope discussion in the note.

Run: python rotating_well_quintic.py
Dependency: sympy
"""

from collections import defaultdict
import json

import sympy as sp


ROOTS = ((0, 1), (1, 0), (0, 2), (2, 0), (1, 2), (2, 1))
MODE_POLARIZATIONS = ("u", "z", "zbar")
REAL_POLARIZATIONS = ("u", "f", "g")


def main():
    modes = tuple((a, b, r) for a, b in ROOTS for r in MODE_POLARIZATIONS)
    creators = {
        m: sp.Symbol(f"C{m[0] + 1}{m[1] + 1}_{m[2]}") for m in modes
    }
    annihilators = {
        m: sp.Symbol(f"A{m[0] + 1}{m[1] + 1}_{m[2]}") for m in modes
    }
    variables = tuple(creators.values()) + tuple(annihilators.values())
    mode_count = len(modes)
    center_e = sp.diag(-sp.Rational(1, 2), 0, sp.Rational(1, 2))
    # The common center is removed explicitly. Only differences enter below.
    center_u = sp.diag(0, sp.sqrt(2), 0) - sp.sqrt(2) * sp.eye(3) / 3
    coordinate = {r: sp.zeros(3) for r in REAL_POLARIZATIONS}
    momentum = {r: sp.zeros(3) for r in REAL_POLARIZATIONS}

    for a, b in ROOTS:
        frequency = sp.Integer(1) if {a, b} == {0, 2} else sp.Rational(3, 2)
        for r in REAL_POLARIZATIONS:
            scale = 3 if r == "u" and frequency != 1 else 1
            if r == "u":
                create = creators[a, b, "u"]
                annihilate = annihilators[b, a, "u"]
            elif r == "f":
                create = (creators[a, b, "z"] + creators[a, b, "zbar"]) / sp.sqrt(2)
                annihilate = (
                    annihilators[b, a, "z"] + annihilators[b, a, "zbar"]
                ) / sp.sqrt(2)
            else:
                create = (creators[a, b, "z"] - creators[a, b, "zbar"]) / (
                    sp.I * sp.sqrt(2)
                )
                annihilate = sp.I * (
                    annihilators[b, a, "z"] - annihilators[b, a, "zbar"]
                ) / sp.sqrt(2)
            coordinate[r][a, b] = scale * (create + annihilate) / sp.sqrt(
                2 * frequency
            )
            momentum[r][a, b] = (
                sp.I * sp.sqrt(frequency / 2) * (create - annihilate) / scale
            )

    def matrix_commutator(left, right):
        return left * right - right * left

    orbital = sum(
        (
            matrix_commutator(coordinate[r], momentum[r])
            for r in REAL_POLARIZATIONS
        ),
        sp.zeros(3),
    )
    p0 = sp.zeros(3)
    p1 = sp.zeros(3)
    for a, b in ROOTS:
        d = center_e[a, a] - center_e[b, b]
        v = center_u[a, a] - center_u[b, b]
        p0[a, b] = -v * momentum["u"][a, b] / d
        p1[a, b] = -orbital[a, b] / d

    potential3 = -sum(
        (
            sp.trace(
                matrix_commutator(center_u, coordinate[r])
                * matrix_commutator(coordinate["u"], coordinate[r])
            )
            for r in ("f", "g")
        ),
        sp.S.Zero,
    )
    kinetic3 = sp.trace(p0 * p1)
    potential4 = -sum(
        (
            sp.trace(matrix_commutator(coordinate[r], coordinate[s]) ** 2) / 2
            for i, r in enumerate(REAL_POLARIZATIONS)
            for s in REAL_POLARIZATIONS[i + 1 :]
        ),
        sp.S.Zero,
    )
    kinetic4 = sp.trace(p1 * p1) / 2

    def polynomial(expression):
        return {
            monomial: sp.simplify(coefficient)
            for monomial, coefficient in sp.Poly(
                sp.expand(expression), *variables
            ).terms()
            if coefficient != 0
        }

    cubic = polynomial(potential3 + kinetic3)
    quartic = polynomial(potential4 + kinetic4)
    frequencies = [
        sp.Integer(1) if {a, b} == {0, 2} else sp.Rational(3, 2)
        for a, b, _ in modes
    ]
    generator = {}
    for monomial, coefficient in cubic.items():
        shift = sum(
            frequencies[i] * (monomial[i] - monomial[i + mode_count])
            for i in range(mode_count)
        )
        if shift == 0:
            raise ValueError("Unexpected resonant cubic; no zero gap may be inverted.")
        generator[monomial] = -coefficient / shift

    def fast_bracket(left, right, selected_monomial=None):
        """Highest-degree CCR commutator: one bosonic contraction."""
        result = defaultdict(lambda: sp.S.Zero)
        for left_monomial, left_coefficient in left.items():
            for right_monomial, right_coefficient in right.items():
                total = [a + b for a, b in zip(left_monomial, right_monomial)]
                for i in range(mode_count):
                    multiplicity = (
                        left_monomial[i + mode_count] * right_monomial[i]
                        - left_monomial[i] * right_monomial[i + mode_count]
                    )
                    if not multiplicity:
                        continue
                    total[i] -= 1
                    total[i + mode_count] -= 1
                    monomial = tuple(total)
                    if selected_monomial is None or monomial == selected_monomial:
                        result[monomial] += (
                            left_coefficient * right_coefficient * multiplicity
                        )
                    total[i] += 1
                    total[i + mode_count] += 1
        return {
            monomial: sp.simplify(coefficient)
            for monomial, coefficient in result.items()
            if coefficient != 0
        }

    first_bracket = fast_bracket(cubic, generator)
    common = annihilators[0, 1, "z"] * annihilators[1, 2, "z"]
    selections = {
        "P_minus": common * creators[0, 2, "z"] ** 2 * creators[2, 0, "u"],
        "P_plus": (
            common
            * creators[0, 2, "z"]
            * creators[0, 2, "u"]
            * creators[2, 0, "z"]
        ),
    }
    result = {}
    for label, expression in selections.items():
        selected = sp.Poly(expression, *variables).monoms()[0]
        quartic_cubic = fast_bracket(quartic, generator, selected).get(
            selected, sp.S.Zero
        )
        three_cubic = fast_bracket(first_bracket, generator, selected).get(
            selected, sp.S.Zero
        ) / 3
        total = sp.simplify(quartic_cubic + three_cubic)
        result[label] = {
            "quartic_cubic": str(sp.simplify(quartic_cubic)),
            "three_cubic": str(sp.simplify(three_cubic)),
            "normal_symbol": str(total),
            "normalized_matrix": str(sp.simplify(sp.sqrt(2) * total)),
        }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
