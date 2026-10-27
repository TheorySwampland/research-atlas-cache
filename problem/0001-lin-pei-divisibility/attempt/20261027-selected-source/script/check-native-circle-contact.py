#!/usr/bin/env python3
"""Exact checks for native-circle-contact.md; standard library only.

The state model is the characteristic-zero translation string of a nonzero
weight-two quasiprimary v, together with its actual paired label u = Dv/2.
The model is used only to check displayed state identities. It does not
declare u, v, or any divided state integral in a canonical VOA order.

All annulus-parameter identities are checked as polynomials, not by sampling
parameter values. run_checks() returns a JSON-serializable result.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import comb
from pathlib import Path
from typing import Hashable, TypeVar


Index = TypeVar("Index", bound=Hashable)
State = dict[int, Fraction]
PolynomialState = dict[tuple[int, int], Fraction]


def add(*vectors: dict[Index, Fraction]) -> dict[Index, Fraction]:
    result: dict[Index, Fraction] = {}
    for vector in vectors:
        for index, coefficient in vector.items():
            result[index] = result.get(index, Fraction(0)) + coefficient
    return {index: value for index, value in result.items() if value}


def scale(value: int | Fraction, vector: State) -> State:
    return {
        index: value * coefficient
        for index, coefficient in vector.items()
        if value * coefficient
    }


def divided_v(index: int) -> State:
    """I_index v, in the independent homogeneous translation-string basis."""
    return {index: Fraction(1)}


def divided_u(index: int) -> State:
    """The actual relation I_index u = (index + 1) I_(index+1) v / 2."""
    return {index + 1: Fraction(index + 1, 2)}


def vacuum_circle(weight: int, circle_index: int) -> State:
    """Creation formula for C_q(a, 1), for a = v or a = u."""
    if weight not in (2, 3):
        raise ValueError("Only the two original fused labels are allowed.")
    tower = divided_v if weight == 2 else divided_u
    return add(
        *(
            scale(comb(weight, power), tower(circle_index + 1 - power))
            for power in range(min(weight, circle_index + 1) + 1)
        )
    )


def actual_tail(height: int) -> State:
    return add(divided_u(height), scale(-2, divided_v(height + 1)))


def polynomial_term(
    state: State,
    annulus_degree: int = 0,
    coefficient: int | Fraction = 1,
) -> PolynomialState:
    return {
        (annulus_degree, index): coefficient * value
        for index, value in state.items()
        if coefficient * value
    }


def endpoint_coefficient(index: int) -> int:
    """mu(I_index v) / v."""
    return (-1) ** index * (index + 1)


def actual_repaired_annulus(state: State) -> PolynomialState:
    """Pi + (1-Pi) rho^L0, computed directly on the actual state string."""
    terms: list[PolynomialState] = []
    for index, coefficient in state.items():
        weight = index + 2
        endpoint = coefficient * endpoint_coefficient(index)
        terms.append(polynomial_term({index: coefficient}, weight))
        terms.append(polynomial_term(divided_v(0), 0, endpoint))
        terms.append(polynomial_term(divided_v(0), weight, -endpoint))
    return add(*terms)


def h_polynomial(weight: int, coefficient_index: int) -> dict[int, Fraction]:
    """[z^k] ((1+z)/(1+rho*z))^d, keyed by rho exponent."""
    result: dict[int, Fraction] = {}
    for numerator_index in range(min(weight, coefficient_index) + 1):
        exponent = coefficient_index - numerator_index
        coefficient = (
            comb(weight, numerator_index)
            * (-1) ** exponent
            * comb(weight + exponent - 1, exponent)
        )
        result[exponent] = result.get(exponent, Fraction(0)) + coefficient
    return {exponent: value for exponent, value in result.items() if value}


def displayed_circle_image(weight: int, circle_index: int) -> PolynomialState:
    """Right side of note (29) or (30), including the coupled correction."""
    terms: list[PolynomialState] = []
    for output_index in range(circle_index + 1):
        polynomial = h_polynomial(weight, circle_index - output_index)
        for exponent, coefficient in polynomial.items():
            terms.append(
                polynomial_term(
                    vacuum_circle(weight, output_index),
                    weight + output_index + 1 + exponent,
                    coefficient,
                )
            )
    if weight == 3:
        original_circle_correction = add(
            scale(-1, vacuum_circle(3, 0)), vacuum_circle(2, 1)
        )
        for exponent, coefficient in h_polynomial(3, circle_index + 1).items():
            terms.append(
                polynomial_term(
                    original_circle_correction, 3 + exponent, coefficient
                )
            )
    return add(*terms)


def require_equal(actual: dict, expected: dict, label: str) -> None:
    if actual != expected:
        raise AssertionError(
            f"{label}: exact coefficient mismatch\n"
            f"actual={actual!r}\nexpected={expected!r}"
        )


def run_checks() -> dict[str, object]:
    """Run precisely the 40 checks reported in the research note."""
    counts = {
        "nine_circle_native_identity": 0,
        "polynomial_annulus_circle_images": 0,
        "polynomial_annulus_tail_images": 0,
    }

    coefficients_u = [-34, 7, -3, 1]
    coefficients_v = [-16, 33, -8, 4, -2]
    native_witness = add(
        *(
            scale(coefficient, vacuum_circle(3, index))
            for index, coefficient in enumerate(coefficients_u)
        ),
        *(
            scale(coefficient, vacuum_circle(2, index))
            for index, coefficient in enumerate(coefficients_v)
        ),
    )
    original_state = add(divided_v(0), actual_tail(2), actual_tail(4))
    require_equal(original_state, native_witness, "note (17)")
    counts["nine_circle_native_identity"] += 1

    for circle_index in range(13):
        for weight in (2, 3):
            require_equal(
                actual_repaired_annulus(vacuum_circle(weight, circle_index)),
                displayed_circle_image(weight, circle_index),
                f"native circle image: weight={weight}, q={circle_index}",
            )
            counts["polynomial_annulus_circle_images"] += 1

    for height in range(2, 15):
        signed_endpoint = (
            (-1) ** height * Fraction((height + 2) * (3 - height), 2)
        )
        displayed_tail_image = add(
            polynomial_term(actual_tail(height), height + 3),
            polynomial_term(divided_v(0), 0, signed_endpoint),
            polynomial_term(divided_v(0), height + 3, -signed_endpoint),
        )
        require_equal(
            actual_repaired_annulus(actual_tail(height)),
            displayed_tail_image,
            f"note (27): height={height}",
        )
        counts["polynomial_annulus_tail_images"] += 1

    return {
        "status": "passed",
        "total_checks": sum(counts.values()),
        "checks_by_group": counts,
        "native_circle_coefficients": {
            "u_weight_3": coefficients_u,
            "v_weight_2": coefficients_v,
        },
        "circle_indices_checked": {"minimum": 0, "maximum": 12},
        "tail_heights_checked": {"minimum": 2, "maximum": 14},
        "arithmetic": "exact fractions; exact annulus polynomials",
        "state_model": "I_k u = (k+1) I_(k+1) v / 2 in characteristic zero",
        "scope": (
            "Checks the displayed state identities under the stated VOA "
            "relations; does not prove canonical lattice integrality or "
            "membership of the complete original physical source."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, help="Optionally also write the JSON result here."
    )
    args = parser.parse_args()
    result = run_checks()
    rendered = json.dumps(result, indent=2, sort_keys=True)
    if args.output is not None:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
