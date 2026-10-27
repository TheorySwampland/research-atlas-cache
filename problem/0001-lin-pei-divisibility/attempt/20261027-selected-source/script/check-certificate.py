#!/usr/bin/env python3
"""Exact finite certificates for a selected integral formal source.

This verifier uses only Python's standard library. Coefficients belong to
Z_(p); polynomials are lists in ascending degree, with integer or "a/b"
coefficients. It verifies supplied identities, not VOA realizability or the
existence of a finite carrier. No finite Taylor test is labelled all-order.
"""

from __future__ import annotations

import argparse
import copy
from fractions import Fraction
import json
from pathlib import Path


class CertificateError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise CertificateError(message)


def rational(value):
    require(type(value) in (int, str), "coefficients must be integers or rational strings")
    return Fraction(value)


def valuation(value, prime):
    value = Fraction(value)
    if not value:
        return float("inf")
    numerator, denominator = abs(value.numerator), value.denominator
    answer = 0
    while numerator % prime == 0:
        numerator //= prime
        answer += 1
    while denominator % prime == 0:
        denominator //= prime
        answer -= 1
    return answer


def trim(poly):
    poly = list(poly)
    while len(poly) > 1 and not poly[-1]:
        poly.pop()
    return poly or [Fraction(0)]


def polynomial(value, prime):
    require(isinstance(value, list) and bool(value), "a polynomial needs a nonempty coefficient list")
    result = [rational(item) for item in value]
    require(all(valuation(item, prime) >= 0 for item in result), "nonintegral coefficient in Z_(p)")
    return trim(result)


def add(left, right):
    result = [Fraction(0)] * max(len(left), len(right))
    for index, value in enumerate(left):
        result[index] += value
    for index, value in enumerate(right):
        result[index] += value
    return trim(result)


def multiply(left, right):
    result = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return trim(result)


def scale(poly, scalar):
    return trim([scalar * entry for entry in poly])


def evaluate(poly, point):
    result = Fraction(0)
    for entry in reversed(poly):
        result = result * point + entry
    return result


def coefficient(poly, index):
    return poly[index] if 0 <= index < len(poly) else Fraction(0)


def read_system(item):
    prime = item["prime"]
    require(type(prime) is int and prime >= 2, "prime must be an integer >= 2")
    divisor = 2
    while divisor * divisor <= prime:
        require(prime % divisor != 0, "prime is composite")
        divisor += 1
    matrix = [[polynomial(poly, prime) for poly in row] for row in item["matrix"]]
    require(bool(matrix) and bool(matrix[0]), "empty matrix")
    columns = len(matrix[0])
    require(all(len(row) == columns for row in matrix), "ragged matrix")
    target = [polynomial(poly, prime) for poly in item["target"]]
    require(len(target) == len(matrix), "target length does not match all retained rows")
    return prime, matrix, target


def check(item):
    prime, matrix, target = read_system(item)
    rows, columns = len(matrix), len(matrix[0])
    kind = item["kind"]
    result = {"id": item["id"], "kind": kind, "verified": True}

    if kind == "all_order":
        exponent = item["exponent"]
        require(type(exponent) is int and exponent >= 0, "invalid clearing exponent")
        unit = polynomial(item["unit"], prime)
        require(valuation(unit[0], prime) == 0, "g(0) is not a p-adic unit")
        witness = [polynomial(poly, prime) for poly in item["witness"]]
        require(len(witness) == columns, "witness length does not match matrix columns")
        for row in range(rows):
            left = [Fraction(0)]
            for column in range(columns):
                left = add(left, multiply(matrix[row][column], witness[column]))
            right = scale(multiply(unit, target[row]), prime**exponent)
            require(left == right, f"exact polynomial identity fails in retained row {row}")
        result.update(exponent=exponent, claim="uniform source witness u/g at all orders")

    elif kind == "jet_witness":
        length, exponent = item["jet_length"], item["exponent"]
        require(type(length) is int and length >= 1, "invalid jet length")
        require(type(exponent) is int and exponent >= 0, "invalid clearing exponent")
        witness = [polynomial(poly, prime) for poly in item["witness"]]
        boundary = [polynomial(poly, prime) for poly in item["boundary"]]
        require(len(witness) == columns and len(boundary) == rows, "jet witness dimension mismatch")
        for row in range(rows):
            left = [Fraction(0)]
            for column in range(columns):
                left = add(left, multiply(matrix[row][column], witness[column]))
            right = add(scale(target[row], prime**exponent), [Fraction(0)] * length + boundary[row])
            require(left == right, f"jet identity with explicit boundary fails in row {row}")
        result.update(exponent=exponent, jet_length=length,
                      claim="finite jet witness only; the t^N boundary is retained")

    elif kind == "jet_obstruction":
        length, modulus, exponent = item["jet_length"], item["modulus_exponent"], item["exponent"]
        require(type(length) is int and length >= 1, "invalid jet length")
        require(type(modulus) is int and modulus >= 1, "invalid modulus exponent")
        require(type(exponent) is int and exponent >= 0, "invalid clearing exponent")
        detector = [rational(x) for x in item["detector"]]
        require(len(detector) == rows * length, "detector must retain every row at every jet degree")
        require(all(valuation(x, prime) >= 0 for x in detector), "nonintegral detector")
        # Degree-major row order: degree 0, all rows; degree 1, all rows; ... .
        for degree in range(length):
            for column in range(columns):
                value = sum(
                    (detector[k * rows + row] * coefficient(matrix[row][column], k - degree)
                     for k in range(degree, length) for row in range(rows)),
                    Fraction(0),
                )
                require(valuation(value, prime) >= modulus, "detector does not kill the full jet relation image")
        target_value = prime**exponent * sum(
            (detector[k * rows + row] * coefficient(target[row], k)
             for k in range(length) for row in range(rows)), Fraction(0)
        )
        require(valuation(target_value, prime) < modulus, "detector does not separate the selected target")
        result.update(exponent=exponent, jet_length=length, modulus_exponent=modulus,
                      target_residue_valuation=valuation(target_value, prime),
                      claim="no source witness at this exponent, already at the stated finite jet")

    elif kind == "local_root_obstruction":
        point = rational(item["point"])
        require(valuation(point, prime) >= 1, "evaluation point must be in p Z_(p)")
        detector = [rational(x) for x in item["detector"]]
        require(len(detector) == rows, "root detector must retain every row")
        require(all(valuation(x, prime) >= 0 for x in detector), "nonintegral root detector")
        for column in range(columns):
            value = sum((detector[row] * evaluate(matrix[row][column], point)
                         for row in range(rows)), Fraction(0))
            require(value == 0, "root detector does not kill relation image exactly")
        target_value = sum((detector[row] * evaluate(target[row], point)
                            for row in range(rows)), Fraction(0))
        require(target_value != 0, "root detector does not separate target")
        result.update(point=str(point), target_value=str(target_value),
                      claim="no uniform scalar at any exponent for this fixed presentation")
    else:
        raise CertificateError(f"unknown certificate kind: {kind}")
    return result


def self_check(examples):
    """Reject specific tempting false certificates; not a test of Lin-Pei."""
    positive = next(item for item in examples if item["id"] == "retained-source-row")
    cases = []
    wrong_scalar = copy.deepcopy(positive)
    wrong_scalar["exponent"] = 0
    cases.append(wrong_scalar)
    wrong_source = copy.deepcopy(positive)
    wrong_source["target"][1] = [1]
    cases.append(wrong_source)
    bad_unit = {"id": "nonunit-inversion", "kind": "all_order", "prime": 3,
                "matrix": [[[3, 1]]], "target": [[1]], "exponent": 0,
                "unit": [3, 1], "witness": [[1]]}
    cases.append(bad_unit)  # Polynomial identity is true, but u/g is not integral.
    root = copy.deepcopy(next(item for item in examples if item["kind"] == "local_root_obstruction"))
    root["target"] = [[0]]
    cases.append(root)
    for item in cases:
        try:
            check(item)
        except CertificateError:
            continue
        raise AssertionError(f"accepted invalid certificate {item['id']}")
    return len(cases)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--self-check", action="store_true")
    args = parser.parse_args()
    data = json.loads(args.certificate.read_text())
    results = [check(item) for item in data["certificate"]]
    report = {"scope": "exact finite algebraic certificate; no VOA realization asserted",
              "verified_count": len(results), "result": results}
    if args.self_check:
        report["invalid_certificate_rejected_count"] = self_check(data["certificate"])
    rendered = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(rendered)
    print(json.dumps({key: value for key, value in report.items() if key != "result"}))


if __name__ == "__main__":
    main()
