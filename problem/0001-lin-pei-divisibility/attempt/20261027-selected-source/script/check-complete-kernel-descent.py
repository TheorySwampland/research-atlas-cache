#!/usr/bin/env python3
"""Check the formal recurrence data for complete kernel descent.

All polynomials are over Z[z,t,d,w].  This checks universal polynomial
identities and recurrence initial conditions; it does not sample h, m,
VOAs or matrix ranks.  The all-index binomial expansions are proved in
the accompanying note.
"""
import argparse
import json
from pathlib import Path

ZERO = {}
ONE = {(0, 0, 0, 0): 1}


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for exponent, coefficient in polynomial.items():
            result[exponent] = result.get(exponent, 0) + coefficient
    return {e: c for e, c in result.items() if c}


def scale(polynomial, scalar):
    return {e: c * scalar for e, c in polynomial.items() if c * scalar}


def mul(left, right):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            e = tuple(i + j for i, j in zip(a, b))
            result[e] = result.get(e, 0) + x * y
    return {e: c for e, c in result.items() if c}


def variable(index):
    exponent = [0] * 4
    exponent[index] = 1
    return {tuple(exponent): 1}


def matmul(left, right):
    return [[add(*(mul(left[i][k], right[k][j]) for k in range(2)))
             for j in range(2)] for i in range(2)]


def matadd(*matrices):
    return [[add(*(matrix[i][j] for matrix in matrices))
             for j in range(2)] for i in range(2)]


def matscale(matrix, polynomial):
    return [[mul(entry, polynomial) for entry in row] for row in matrix]


def trace(matrix):
    return add(matrix[0][0], matrix[1][1])


def determinant(matrix):
    return add(mul(matrix[0][0], matrix[1][1]),
               scale(mul(matrix[0][1], matrix[1][0]), -1))


def certificate():
    z, t, d, w = (variable(i) for i in range(4))
    identity = [[ONE, ZERO], [ZERO, ONE]]
    zero_matrix = [[ZERO, ZERO], [ZERO, ZERO]]
    generic = [[t, scale(d, -1)], [ONE, ZERO]]
    assert matadd(matmul(generic, generic),
                  matscale(generic, scale(t, -1)),
                  matscale(identity, d)) == zero_matrix

    companion = [[ONE, z], [ONE, ZERO]]
    square = matmul(companion, companion)
    cube = matmul(square, companion)
    fourth = matmul(cube, companion)
    z2, z3 = mul(z, z), mul(mul(z, z), z)
    z4 = mul(z2, z2)
    assert companion[1][0] == ONE
    assert fourth[1][0] == add(ONE, scale(z, 2))
    assert trace(cube) == add(ONE, scale(z, 3))
    assert determinant(cube) == scale(z3, -1)
    assert trace(fourth) == add(ONE, scale(z, 4), scale(z2, 2))
    assert determinant(fourth) == z4
    for step in (cube, fourth):
        assert matadd(matmul(step, step),
                      matscale(step, scale(trace(step), -1)),
                      matscale(identity, determinant(step))) == zero_matrix

    # The step-three subsequence starts with 1 and 1+2z.
    # U_(q+1)(t,d)-z U_q(t,d) starts with 1 and t-z.
    assert add(trace(cube), scale(z, -1)) == fourth[1][0]
    # The step-four subsequence starts with 0 and F_4; this, together
    # with the checked characteristic recurrence, proves F_(4h)=F_4 U_h.
    assert identity[1][0] == ZERO

    one_plus_2w = add(ONE, scale(w, 2))
    assert mul(one_plus_2w, one_plus_2w) == add(
        ONE, scale(add(w, mul(w, w)), 4))
    actual_w = add(scale(z, 2), z2)
    assert trace(fourth) == add(ONE, scale(actual_w, 2))
    assert mul(trace(fourth), trace(fourth)) == add(
        ONE, scale(add(actual_w, mul(actual_w, actual_w)), 4))
    # At three, the entire departure from the unit trace is 3z.
    assert add(trace(cube), scale(ONE, -1)) == scale(z, 3)

    return {
        "status": "passed",
        "arithmetic": "formal polynomials over Z[z,t,d,w]",
        "source_sha": "adaae4f7dae63e75d0921576afbdae399a83a47b",
        "scope": "universal recurrence data, no parameter or VOA examples",
        "certificates": [
            "generic companion Cayley-Hamilton identity",
            "step-three trace 1+3z and determinant -z^3",
            "step-four trace 1+4z+2z^2 and determinant z^4",
            "characteristic recurrence for each step matrix",
            "complete step-four subsequence initial values",
            "complete step-three shifted subsequence initial values",
            "(1+2w)^2=1+4(w+w^2)",
            "actual step-four trace substitution",
            "entire ternary trace departure 3z",
        ],
        "all_index_argument": {
            "kernel": "Pascal recurrence gives F_r coefficients",
            "step_four": "Cayley-Hamilton plus initial values",
            "dyadic_remainder": "binomial expansion of (1+4(w+w^2))^e",
            "step_three": "Cayley-Hamilton plus initial values",
            "ternary_remainder": "binomial expansion of (1+3z)^e",
        },
        "limits": "Does not assert actual source integrality or divisibility",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = certificate()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"],
                      "formal_certificates": len(result["certificates"]),
                      "parameter_examples": 0}))


if __name__ == "__main__":
    main()
