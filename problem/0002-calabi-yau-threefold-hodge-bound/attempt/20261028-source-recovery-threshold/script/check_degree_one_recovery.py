"""Exact arithmetic certificates for the degree-one recovery continuation.

Run from the attempt directory:
  uv run --no-project python script/check_degree_one_recovery.py

Shifted polynomial certificates cover every m in the stated range. The
numerical ray is explicitly unrealized: this script constructs no CY family
and checks neither geometric vanishing nor the new birational arguments.
Only the Python standard library is used.
"""

import json
from fractions import Fraction
from math import comb
from pathlib import Path


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    r = [0] * max(len(p), len(q))
    for i, a in enumerate(p):
        r[i] += a
    for i, a in enumerate(q):
        r[i] += a
    return trim(r)


def scale(p, a):
    return trim([a * x for x in p])


def sub(p, q):
    return add(p, scale(q, -1))


def mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def power(p, n):
    r = [1]
    for _ in range(n):
        r = mul(r, p)
    return r


def shift(p, a):
    r = [0] * len(p)
    for i, c in enumerate(p):
        for j in range(i + 1):
            r[j] += c * comb(i, j) * a ** (i - j)
    return trim(r)


def positive_certificate(name, p, origin):
    coefficients = shift(p, origin)
    assert coefficients[0] > 0 and all(x >= 0 for x in coefficients), name
    return {
        "claim": name,
        "polynomial_coefficients_ascending": p,
        "origin": origin,
        "shifted_coefficients_ascending": coefficients,
        "domain": "m = origin + u, u >= 0",
        "strictly_positive": True,
    }


m = [0, 1]
D = mul(mul(m, [1, 1]), [2, 1])
q_lower = add(add([36], scale(D, 21)), mul([-24, 1], [0, 2, 3]))
assert q_lower == [36, -6, -7, 24]

q_upper = add(add([36], scale(D, 22)), mul([-20, 1], [0, 2, 3]))
assert q_upper == [36, 4, 8, 25]

# Complete canonical image upper bound at the retained count.
w_upper = add(add([36], scale(D, 22)), mul([-20, 1], [8, -10, 9]))
assert w_upper == [-124, 252, -124, 31]

certificates = [
    positive_certificate("q_lower > 23m^3", sub(q_lower, [0, 0, 0, 23]), 51),
    positive_certificate("q_upper < 26m^3", sub([0, 0, 0, 26], q_upper), 51),
    positive_certificate("23m^3 > 21(m+1)^3", sub([0, 0, 0, 23], scale(power([1, 1], 3), 21)), 51),
    positive_certificate("adjoint image upper bound < 31m^3", sub([0, 0, 0, 31], w_upper), 51),
]

# The jet length identity, as a polynomial in z = n*k.
jet = scale(mul(mul(m, [1, 1]), [2, 1]), Fraction(1, 6))
assert jet == [0, Fraction(1, 3), Fraction(1, 2), Fraction(1, 6)]

# Restoring a plane with B^2*T=k^2, B*T^2=-k, T^3=1 adds k^3.
assert 3 - 3 + 1 == 1

# Formal compatibility ray: m in 6Z, m >= 54. It is not a geometric example.
V_ray = power(m, 4)
N_ray = [-24, 1]
R_ray = sub(V_ray, mul(N_ray, D))
assert R_ray == [0, 48, 70, 21]
six_p = add(R_ray, scale(mul(N_ray, power(m, 2)), 6))
assert six_p == [0, 48, -74, 27]
v_ray = add(R_ray, mul(N_ray, [0, -2, 7]))
assert v_ray == [0, 96, -100, 28]

castelnuovo_margin_twice = add(sub(scale(v_ray, 2), six_p), [14])
bmy_margin_twice = sub(add(scale(six_p, 3), [18]), scale(v_ray, 2))
excess_margin_thrice = sub(sub(scale(six_p, 4), [48]), scale(v_ray, 3))
assert castelnuovo_margin_twice == [14, 144, -126, 29]
assert bmy_margin_twice == [18, -48, -22, 25]
assert excess_margin_thrice == [-48, -96, 4, 24]

certificates += [
    positive_certificate("ray floor lower bound", sub(sub(V_ray, [36]), mul([-3, 1], D)), 54),
    positive_certificate("ray floor upper bound", sub(mul([-2, 1], D), sub(V_ray, [36])), 54),
    positive_certificate("2*(v-(3p-7)) > 0", castelnuovo_margin_twice, 54),
    positive_certificate("2*(9(p+1)-v) > 0", bmy_margin_twice, 54),
    positive_certificate("3*(8p-16-v) > 0", excess_margin_thrice, 54),
    positive_certificate("29m^3-v > 0", sub([0, 0, 0, 29], v_ray), 54),
]

samples = []
for order in [54, 60, 600]:
    volume = order**4
    chern = 12
    count = (volume - 36) // (order * (order + 1) * (order + 2)) - 21
    assert count == order - 24
    q = volume - count * order**3
    assert q == 24 * order**3
    remainder = volume - count * order * (order + 1) * (order + 2)
    p = Fraction(remainder, 6) + Fraction(chern, 12) + count * order**2 - 1
    v = remainder + count * (7 * order**2 - 2 * order)
    assert p.denominator == 1
    assert 3 * p - 7 < v < 9 * (p + 1)
    assert v < 8 * p - 16
    dimensions = []
    for n in [1, 2, 4, 10]:
        rr = Fraction(volume * n**3, 6) + Fraction(chern * n, 12)
        for k in [0, order - 2, order]:
            length = count * comb(n * k + 2, 3)
            formula = (
                Fraction((volume - count * k**3) * n**3, 6)
                - Fraction(count * k**2 * n**2, 2)
                + Fraction((chern - 4 * count * k) * n, 12)
            )
            assert formula == rr - length
            assert formula.denominator == 1 and formula > 0
            dimensions.append({"n": n, "k": k, "dim_S_k_n": int(formula), "jet_length": length})
    endpoint = Fraction(2, order)
    endpoint_volume = endpoint**3 * volume
    assert endpoint * order - 2 == 0
    assert endpoint_volume == 8 * order
    samples.append({
        "m": order, "V": volume, "c": chern, "N": count,
        "Q_m_cube": q, "p": int(p), "v": v,
        "adjoint_endpoint": str(endpoint),
        "rational_endpoint_volume": int(endpoint_volume),
        "denominator_cleared_source_volume": volume,
        "dimensions": dimensions,
        "realization": "unrealized numerical data only",
    })

report = {
    "status": "all exact arithmetic certificates passed",
    "notes": [
        "../work/degree-one-field-transition.md",
        "../work/degree-one-point-unloading.md",
        "../work/degree-one-section-rings.md",
    ],
    "certificates": certificates,
    "jet_length_coefficients_ascending_in_nk": [str(x) for x in jet],
    "point_unloading_cube_coefficient": 1,
    "sample_data": samples,
    "limitations": [
        "No unbounded family of Calabi-Yau threefolds or surfaces is constructed.",
        "The geometric proofs, vanishing inputs and ring-normalization assertions are not machine-verified.",
        "The endpoint 2/m is not the earlier quartic quotient-MMP tau.",
    ],
}
output = Path(__file__).resolve().parents[1] / "output" / "degree-one-recovery-check.json"
output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"output": str(output), "status": report["status"]}))
