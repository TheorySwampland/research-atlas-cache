"""Exact arithmetic checks for two constants used in this research batch.

Run from the attempt directory:
    uv run --no-project python script/check_identity.py

This does not verify the geometric input or replace either proof.
Only Python's standard library is used.
"""

from fractions import Fraction as F
import json
from pathlib import Path


def cartan(rank, edges):
    matrix = [[F(2 if i == j else 0) for j in range(rank)] for i in range(rank)]
    for i, j in edges:
        matrix[i][j] = matrix[j][i] = F(-1)
    return matrix


def star(arms):
    edges = []
    next_vertex = 1
    for length in arms:
        previous = 0
        for _ in range(length):
            edges.append((previous, next_vertex))
            previous = next_vertex
            next_vertex += 1
    return cartan(next_vertex, edges)


def inverse(matrix):
    n = len(matrix)
    rows = [row[:] + [F(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        scale = rows[j][j]
        rows[j] = [x / scale for x in rows[j]]
        for i in range(n):
            if i == j:
                continue
            factor = rows[i][j]
            rows[i] = [a - factor * b for a, b in zip(rows[i], rows[j])]
    return [row[n:] for row in rows]


def ade_check():
    matrix = {}
    for n in range(1, 20):
        matrix[f"A{n}"] = cartan(n, [(i, i + 1) for i in range(n - 1)])
    for n in range(4, 20):
        matrix[f"D{n}"] = star([1, 1, n - 3])
    for n in [6, 7, 8]:
        matrix[f"E{n}"] = star([1, 2, n - 4])
    largest = {}
    for name, c in matrix.items():
        ci = inverse(c)
        assert all(x >= 0 for row in ci for x in row)
        for i in range(len(c)):
            for j in range(len(c)):
                assert sum(c[i][k] * ci[k][j] for k in range(len(c))) == (i == j)
        largest[name] = max(map(sum, ci))
    bound = max(largest.values())
    assert bound == 170
    assert 1 + 19 * bound * 3 == 9691
    assert 1 + 19 * bound * 4 == 12921
    return {
        "irreducible_ADE_types_checked": len(matrix),
        "maximum_rank": 19,
        "maximum_inverse_row_sum": str(bound),
        "attained_by": [name for name, value in largest.items() if value == bound],
        "inverse_entries_nonnegative": True,
        "completion_coefficient_constant": 9691,
        "conic_coefficient_constant": 12921,
    }


def hn_check():
    # Substitute delta=(V-1)/5 into 2V-36-9 delta-delta^2/V.
    # Store coefficients of V, 1, and V^{-1}, respectively.
    substituted = (F(2) - F(9, 5) - F(1, 25), F(-36) + F(9, 5) + F(2, 25), F(-1, 25))
    assert substituted == (F(4, 25), F(-853, 25), F(-1, 25))
    value_at_730 = sum([substituted[0] * 730, substituted[1], substituted[2] / 730])
    assert value_at_730 > 0
    # Derivative in V is 4/25 + 1/(25 V^2), positive for every V>0.
    # Derivative of the unsubstituted expression in delta is -9-2 delta/V<0.
    return {
        "bound_coefficients_V_1_inverseV": [str(x) for x in substituted],
        "minimum_at_V_730": str(value_at_730),
        "positive_at_threshold": True,
        "monotonicity": "increasing in V>0; original expression decreases in delta>0",
    }


if __name__ == "__main__":
    result = {
        "scope": "Exact finite arithmetic only; no geometric theorem verification.",
        "ade": ade_check(),
        "weight_three_hn": hn_check(),
    }
    output = Path(__file__).resolve().parents[1] / "output" / "check.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
