"""Exact certificates for residual-base preservation and adjoint recovery.

Run from this attempt: uv run --no-project python script/check_residual_geometry.py
The positive-coefficient certificates cover every integer m >= 51. They
verify arithmetic used in the proofs, not incidence geometry, vanishing,
or existence of any unbounded family. Only the standard library is used.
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


def positive_certificate(name, p):
    shifted = shift(p, 51)
    assert shifted[0] > 0 and all(x >= 0 for x in shifted), name
    return {
        "claim": name,
        "polynomial_coefficients_ascending": p,
        "origin": 51,
        "shifted_coefficients_ascending": shifted,
        "domain": "m = 51 + u, u >= 0",
        "strictly_positive": True,
    }


m = [0, 1]
one_point_margin = sub(power(m, 4), scale(power([5, 1], 3), 27))
six_step_first = sub(power(m, 4), scale(power([6, 1], 3), 27))
six_step_second = sub(
    mul(power(m, 4), power([-21, 1], 2)),
    mul(power([6, 1], 3), power([-20, 1], 3)),
)
assert six_step_second == [1728000, 604800, 27360, -7336, 213]
assert shift(six_step_first, 51) == [1764990, 267435, 10989, 177, 1]
assert shift(six_step_second, 51) == [571596237, 59171364, 2229030, 36116, 213]

# q > 23m^3 and N <= m-20 imply
# (Q_m-K_T)^2 Q_m > 19m^3+76m^2+80m, enough for Reider.
surface_lower = sub([0, 0, 0, 23], mul([-20, 1], [0, 4, 4]))
assert surface_lower == [0, 80, 76, 19]
certificates = [
    positive_certificate("m^4 > 27(m+5)^3: two correlated points can be separated", one_point_margin),
    positive_certificate("m^4 > 27(m+6)^3: first Seshadri term", six_step_first),
    positive_certificate("m^4(m-21)^2 > (m+6)^3(m-20)^3: second Seshadri term", six_step_second),
    positive_certificate("surface nef square lower bound > 5", sub(surface_lower, [5])),
]

# Exact polynomial in z = n*m: the two marked adjoint layers have length z^2.
z = [0, 1]
jet_length = scale(mul(mul(z, [1, 1]), [2, 1]), Fraction(1, 6))
adjoint_length = scale(mul(mul(z, [-1, 1]), [-2, 1]), Fraction(1, 6))
assert sub(jet_length, adjoint_length) == [0, 0, 1]

# Formal RR identity, coefficient by coefficient in (delta_1, Delta, eta).
# The difference has cubic coefficient Delta/6, quadratic coefficient -eta/4,
# zero constant, and value delta_1 at n=1. No geometric existence is assumed.
n = [0, 1]
rr_delta1 = n
rr_delta = scale(sub(power(n, 3), n), Fraction(1, 6))
rr_eta = scale(sub(power(n, 2), n), Fraction(-1, 4))
assert rr_delta == [0, Fraction(-1, 6), 0, Fraction(1, 6)]
assert rr_eta == [0, Fraction(1, 4), Fraction(-1, 4)]
assert sum(rr_delta) == sum(rr_eta) == 0

# A single ordinary fat point of multiplicity b has Delta=b^3, eta=2b^2,
# delta_1=binom(b,3). Verify the entire polynomial, not sampled n values.
point_checks = []
for b in range(1, 8):
    polynomial = add(
        add(scale(rr_delta1, comb(b, 3)), scale(rr_delta, b**3)),
        scale(rr_eta, 2 * b**2),
    )
    nb = [0, b]
    expected = scale(mul(mul(nb, [-1, b]), [-2, b]), Fraction(1, 6))
    assert polynomial == expected
    point_checks.append({"b": b, "coefficients_in_n": [str(x) for x in polynomial]})

quadratic_constant = Fraction(4, 3) * 26 + Fraction(48, 6)
assert quadratic_constant == Fraction(128, 3)

report = {
    "status": "all exact arithmetic certificates passed",
    "date_utc": "2026-10-29",
    "proofs": [
        "../work/marked-tuple-base-preservation.md",
        "../work/uniform-residual-adjoint-recovery.md",
        "../work/quadratic-normalization-test.md",
    ],
    "positive_certificates": certificates,
    "two_marked_layers_polynomial_in_nm": [0, 0, 1],
    "rr_identity": "delta_n = n*delta_1 + (n^3-n)*Delta/6 - (n^2-n)*eta/4",
    "actual_preserved_base_specialization": "delta_1=0, Delta=V-d_H, eta=M_H^2*K_Z",
    "ordinary_point_polynomial_checks": point_checks,
    "quadratic_gap_upper_constant": str(quadratic_constant),
    "limitations": [
        "Incidence differentiation, Seshadri inputs, KV vanishing, subadjunction, and Reider are not machine-formalized.",
        "The preserved ideals are compared by integral closure and all divisorial orders, not asserted equal as raw ideals.",
        "No unbounded CY family or lower-volume integral source competitor is constructed.",
        "The exact smooth endpoint 2/m is not the earlier quartic quotient-MMP tau.",
    ],
}
output = Path(__file__).resolve().parents[1] / "output" / "residual-geometry-check.json"
output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"output": str(output), "status": report["status"]}))
