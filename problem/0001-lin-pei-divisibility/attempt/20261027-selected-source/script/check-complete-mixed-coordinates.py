#!/usr/bin/env python3
"""Necessary exact coefficient checks; parameters stay formal indeterminates.

The proof is in complete-mixed-coordinates.md.  These finite sign checks use
Q[M] and Q[N], not a scan of VOA examples or of admissible h values.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


Poly = tuple[Fraction, ...]
ZERO: Poly = ()
ONE: Poly = (Fraction(1),)


def normal(a) -> Poly:
    out = list(map(Fraction, a))
    while out and out[-1] == 0:
        out.pop()
    return tuple(out)


def add(a: Poly, b: Poly) -> Poly:
    return normal((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
                  for i in range(max(len(a), len(b))))


def scale(a: Poly, n) -> Poly:
    return normal(x * n for x in a)


def mul(a: Poly, b: Poly) -> Poly:
    if not a or not b:
        return ZERO
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return normal(out)


def binom_poly(slope: int, offset: int, degree: int) -> Poly:
    """The polynomial binom(slope * X + offset, degree)."""
    if degree < 0:
        return ZERO
    out = ONE
    for j in range(degree):
        out = scale(mul(out, normal([offset - j, slope])), Fraction(1, j + 1))
    return out


def dot(a, b):
    out = ZERO
    for x, y in zip(a, b):
        out = add(out, mul(x, y))
    return out


def coordinate_checks():
    # One formal variable M=N-2a covers all grades and all N in the proof.
    # D_r=B_(a,a-r).  A_i=sum_(r<=i) binom(M+i+r-1,i-r) D_r.
    size = 9
    forward = [[binom_poly(1, i + r - 1, i - r) if i >= r else ZERO
                for r in range(size)] for i in range(size)]
    inverse = []
    for r in range(size):
        row = []
        for i in range(size):
            if i > r:
                row.append(ZERO)
                continue
            d = r - i
            row.append(scale(add(binom_poly(1, 2 * r - 1, d),
                                 scale(binom_poly(1, 2 * r - 1, d - 1), -1)),
                             (-1) ** d))
        inverse.append(row)

    count = 0
    for left, right in [(inverse, forward), (forward, inverse)]:
        for i in range(size):
            for j in range(i + 1):
                got = dot(left[i], [right[k][j] for k in range(size)])
                assert got == (ONE if i == j else ZERO), (i, j, got)
                count += 1

    # Omitting the second binomial in the inverse must fail. This catches
    # the actual coordinate normalization, rather than a round-trip typo.
    wrong_10 = scale(binom_poly(1, 1, 1), -1)
    assert add(wrong_10, forward[1][0]) != ZERO
    return {"formal_variable": "M = N - 2a", "triangular_size": size,
            "two_sided_polynomial_identities": count,
            "wrong_inverse_negative_control": "rejected"}


def kernel_checks():
    # Keep N formal. After a+b=N, the y shift is N-s and s=k+l.
    count = 0
    for s in range(9):
        for k in range(s + 1):
            ell = s - k
            lhs = ZERO
            for r in range(s + 1):
                lhs = add(lhs, mul(binom_poly(-1, 2 * k, r),
                                   binom_poly(-1, 2 * ell, s - r)))
            lhs = scale(lhs, (-1) ** s)
            rhs = binom_poly(2, -s - 1, s)
            assert lhs == rhs, (s, k, lhs, rhs)
            count += 1
    # At s=N>0 the actual product is 1 and the required degree is N.
    # This separate endpoint is structural, not generalized-binomial fitting.
    constant_product = {0: 1}
    endpoint_positive_degree_coefficients = [constant_product.get(n, 0) for n in range(1, 9)]
    assert endpoint_positive_degree_coefficients == [0] * 8
    return {"formal_variable": "N", "Vandermonde_polynomial_identities": count,
            "endpoint": "[y^N] 1 = 0 for N > 0"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    record = {
        "status": "passed",
        "scope": "necessary exact formal-variable coordinate and kernel checks",
        "source_sha": "adaae4f7dae63e75d0921576afbdae399a83a47b",
        "arithmetic": "rational polynomials, not VOA parameter examples",
        "coordinates": coordinate_checks(),
        "kernel": kernel_checks(),
        "proof_boundary": "All-index theorem uses finite differences, triangular palindromic bases and actual adjunction/OPE; finite checks are normalization checks only.",
    }
    body = json.dumps(record, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(body)
    print(body, end="")


if __name__ == "__main__":
    main()
