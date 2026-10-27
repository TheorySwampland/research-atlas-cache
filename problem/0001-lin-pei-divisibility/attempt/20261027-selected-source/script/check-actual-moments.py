#!/usr/bin/env python3
"""Exact coefficients of two complete-source compiler presentations."""

from fractions import Fraction as F
from functools import cache
from math import comb
import argparse
import json
from pathlib import Path


@cache
def choose(a, k):
    if k < 0:
        return 0
    if isinstance(a, int):
        if a >= 0:
            return comb(a, k) if k <= a else 0
        return (-1) ** k * comb(k - a - 1, k)
    if k == 0:
        return F(1)
    return choose(a, k - 1) * (a - k + 1) / k


def actual_moments(h, beta, kappa, cutoff):
    assert cutoff in (12 * h, 12 * h + 1)

    @cache
    def pcoef(a, k):
        return sum(
            (-1) ** s * comb(h + s, s) * choose(a + h, k - s)
            for s in range(h + 1)
        )

    last_u = 6 * h - 2
    g = [
        sum(
            (-1) ** s * comb(h + s, s)
            * choose(kappa + beta, h + s + 1 + u)
            for s in range(h + 1)
        )
        for u in range(last_u + 1)
    ]
    sigma = [
        sum(choose(2 * h - kappa - beta, j - u) * g[u]
            for u in range(j + 1))
        for j in range(2 * h)
    ]
    d = [
        sum(choose(-kappa - 1, u - v) * g[v]
            for v in range(u + 1))
        for u in range(last_u + 1)
    ]

    @cache
    def outer(e, t):
        if t < 0 or t > h + e - 1:
            return 0
        return sum(
            (-1) ** (u - t) * comb(u, t) * d[u]
            for u in range(t, h + e)
        )

    @cache
    def inner(a, e, difference):
        j = a + h - e - 1
        b = a + 2 * h - e - difference
        return sum(
            choose(-a - h, k) * (-1) ** (b + k)
            * choose(j + k, b + k)
            for k in range(e + 1) if b + k >= 0
        )

    @cache
    def original_K(a, t):
        j = 2 * h - a - 1
        return sum(
            choose(-h - cutoff - beta, k)
            * (-1) ** (j + k - t) * comb(j + k, t)
            for k in range(a + 1) if j + k >= t
        )

    @cache
    def pair_coefficient(j, q, left):
        degree = 3 * h + j - kappa - 1
        exponent = 2 * h + (j if left else 0) - kappa - beta
        return sum(
            (-1) ** (r - degree + q)
            * choose(r - 2 * h, r - degree + q)
            * choose(exponent, r - 2)
            for r in range(max(2, degree - q), degree + 1)
        )

    def endpoint(q):
        x = q + 1 - beta
        return choose(h + x, h) * choose(h - x, h)

    g2 = sum(
        endpoint(q) * pair_coefficient(0, q, True)
        for q in range(h - kappa)
    ) + sigma[2 * h - 3]

    left_offsets = (
        list(range(h - kappa)) + list(range(h + 1, 7 * h))
    )
    right_offsets = range(11 * h)
    H = {}
    for a in range(h, 2 * h):
        for q in left_offsets:
            for qp in right_offsets:
                value = endpoint(q) if q < h - kappa and q == qp else F(0)
                if q >= h + 1:
                    value += sum(
                        pcoef(a, e - h) * outer(e, q - h - 1)
                        * inner(a, e, qp - q)
                        for e in range(h, a + 3 * h + 1)
                        if pcoef(a, e - h)
                    )
                if value:
                    H[a, q, qp] = value

    Z = {}
    for q in left_offsets:
        for t in range(2 * h):
            j = cutoff + 2 + q + t
            value = F(0)
            for a in range(h, 2 * h):
                kcoef = original_K(a, t)
                if kcoef:
                    right_sum = sum(
                        H.get((a, q, qp), 0)
                        * pair_coefficient(j, qp, False)
                        for qp in right_offsets
                    )
                    value += comb(h - 1, a - h) * kcoef * right_sum
            value *= pair_coefficient(j, q, True)
            if value:
                Z[j] = Z.get(j, 0) + value

    return {
        "g2": g2,
        "M0": g2 * g2,
        "MA": -sum(j * z for j, z in Z.items()),
        "MB": -sum(comb(j + 1, 3) * z for j, z in Z.items()),
        "Z": Z,
    }


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def valuation(value, p):
    if not value:
        return None
    a, b, result = abs(value.numerator), value.denominator, 0
    while a % p == 0:
        a //= p
        result += 1
    while b % p == 0:
        b //= p
        result -= 1
    return result


def run_checks():
    h, beta, kappa = 5, F(1, 5), 1
    first = actual_moments(h, beta, kappa, 60)
    second = actual_moments(h, beta, kappa, 61)
    assert first["g2"] == second["g2"] == -F(202520993312, 5 ** 21)
    assert first["M0"] == second["M0"]
    assert (min(first["Z"]), max(first["Z"])) == (62, 105)
    assert (min(second["Z"]), max(second["Z"])) == (63, 106)
    assert len(first["Z"]) == len(second["Z"]) == 44
    assert (residue(first["MA"], 9), residue(second["MA"], 9)) == (0, 3)
    assert (residue(first["MA"], 27), residue(second["MA"], 27)) == (0, 3)
    assert (residue(first["MB"], 27), residue(second["MB"], 27)) == (6, 15)
    assert residue(first["M0"], 27) == 13
    difference_A, difference_B = second["MA"] - first["MA"], second["MB"] - first["MB"]
    assert valuation(difference_A, 3) == 1
    assert valuation(difference_B, 3) == 2
    cases = []
    for cutoff, data in ((60, first), (61, second)):
        maximum_module_weight = h - beta + max(data["Z"])
        maximum_neutral_weight = 3 * h + max(data["Z"]) - kappa - 1
        assert maximum_module_weight <= 22 * h + 1
        assert maximum_neutral_weight <= 24 * h - kappa
        for name in ("g2", "M0", "MA", "MB"):
            denominator = data[name].denominator
            while denominator % 5 == 0:
                denominator //= 5
            assert denominator == 1
        cases.append({
            "cutoff": cutoff, "exact_moments": {key: str(data[key]) for key in ("g2", "M0", "MA", "MB")},
            "residues": {"M0_mod27": residue(data["M0"], 27),
                         "MA_mod9": residue(data["MA"], 9), "MA_mod27": residue(data["MA"], 27),
                         "MB_mod27": residue(data["MB"], 27)},
            "middle_offsets": [min(data["Z"]), max(data["Z"])],
            "nonzero_middle_offsets": len(data["Z"]),
            "maximum_module_weight": str(maximum_module_weight),
            "maximum_neutral_weight": maximum_neutral_weight,
            "complete_nested_coefficients": {str(j): str(value) for j, value in sorted(data["Z"].items())}
        })
    return {"status": "passed", "scope": "actual complete-source coefficients; no VOA value asserted",
            "parameters": {"h": h, "m": 5, "n": 1, "beta": str(beta), "kappa": kappa},
            "original_module_window": 22 * h + 1, "original_neutral_cutoff": 24 * h - kappa,
            "coefficient_difference_ternary_valuations": {"A": 1, "B": 2}, "cases": cases}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run_checks()
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": "passed", "legal_compilers": [60, 61],
                      "original_windows_preserved": True,
                      "coefficient_difference_ternary_valuations": result["coefficient_difference_ternary_valuations"]}))


