"""Exact polynomial certificates for the marked-companion volume exclusion.

Run from this attempt directory:
  uv run --no-project python script/check_marked_companion_budget.py

The script checks arithmetic for all m >= 51 using shifted polynomials
with nonnegative coefficients. It does not check the geometric theorem.
Only the Python standard library is used.
"""

import json
from math import comb
from pathlib import Path


def trim(poly):
    result = list(poly)
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def add(left, right):
    result = [0] * max(len(left), len(right))
    for i, value in enumerate(left):
        result[i] += value
    for i, value in enumerate(right):
        result[i] += value
    return trim(result)


def neg(poly):
    return [-value for value in poly]


def sub(left, right):
    return add(left, neg(right))


def mul(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return trim(result)


def power(poly, exponent):
    result = [1]
    for _ in range(exponent):
        result = mul(result, poly)
    return result


def shift(poly, origin):
    """Return ascending coefficients of poly(origin + u)."""
    result = [0] * len(poly)
    for i, value in enumerate(poly):
        for j in range(i + 1):
            result[j] += value * comb(i, j) * origin ** (i - j)
    return trim(result)


def certificate(name, poly, origin, strict=True):
    coeffs = shift(poly, origin)
    assert all(value >= 0 for value in coeffs), (name, coeffs)
    if strict:
        assert coeffs[0] > 0, (name, coeffs)
    return {
        "name": name,
        "polynomial_coefficients_ascending": poly,
        "variable": "origin + u, u >= 0",
        "origin": origin,
        "shifted_coefficients_ascending": coeffs,
        "strictly_positive": strict,
        "verified": True,
    }


m = [0, 1]
d_m = mul(mul(m, [1, 1]), [2, 1])
assert d_m == [0, 2, 3, 1]

# V >= m^4 gives floor((V - 36)/D_m) >= m - 3.
lower_floor = sub(sub(power(m, 4), [36]), mul([-3, 1], d_m))
assert lower_floor == [-36, 6, 7]

# V < (m + 1)^4 gives floor((V - 36)/D_m) <= m + 1.
upper_floor = sub(mul([2, 1], d_m), sub(power([1, 1], 4), [36]))
assert upper_floor == [35, 0, 2, 1]

# The point reserve permits nef-big Q_(m+5), hence all m,m+1,m+2 jets.
jet_gap = sub(power(m, 4), mul(power([5, 1], 3), [-16, 1]))
assert jet_gap == [2000, 1075, 165, 1]

# For N >= 3, N^3/(N-1)^2 <= N+4.
n_ratio_gap = sub(mul([4, 1], power([-1, 1], 2)), power(m, 3))
assert n_ratio_gap == [4, -7, 2]

# Q_m^3 < 36 + 22D_m + (m-20)(3m^2+2m).
cube_upper = add(
    add([36], mul([22], d_m)),
    mul([-20, 1], [0, 2, 3]),
)
assert cube_upper == [36, 4, 8, 25]
cube_gap = sub(mul([26], power(m, 3)), cube_upper)
assert cube_gap == [-36, -4, -8, 1]

certificates = [
    certificate("lower floor bound N >= m-24", lower_floor, 51),
    certificate("upper floor bound N <= m-20", upper_floor, 51),
    certificate("jet surplus m^4 > (m+5)^3(m-16)", jet_gap, 51),
    certificate("multipoint ratio N^3 <= (N+4)(N-1)^2", n_ratio_gap, 3),
    certificate("residual cube upper bound < 26m^3", cube_gap, 51),
    certificate("m-24 >= 27", [-51, 1], 51, strict=False),
]

examples = []
for order in [51, 52, 100, 1000]:
    for volume in [order**4, (order + 1) ** 4 - 1]:
        denominator = order * (order + 1) * (order + 2)
        count = (volume - 36) // denominator - 21
        residual = volume - count * order**3
        assert order - 24 <= count <= order - 20
        assert residual < 26 * order**3 < 27 * order**3 <= count * order**3
        examples.append(
            {
                "m": order,
                "V": volume,
                "N": count,
                "Q_m_cube": residual,
                "companion_lower_budget": count * order**3,
            }
        )

report = {
    "theorem_note": "../work/marked-companion-volume-exclusion.md",
    "status": "all exact arithmetic certificates passed",
    "domain": "all integers m >= 51, m^4 <= V < (m+1)^4",
    "conclusion": "Q_m^3 < 26m^3 < 27m^3 <= Nm^3",
    "certificates": certificates,
    "endpoint_examples": examples,
    "limitation": "The geometric companion and birth-order lemmas are not machine-verified.",
}

output = Path(__file__).resolve().parents[1] / "output" / "marked-companion-check.json"
output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"output": str(output), "status": report["status"]}))
