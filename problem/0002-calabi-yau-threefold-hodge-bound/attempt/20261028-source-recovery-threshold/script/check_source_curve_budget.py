"""Exact bookkeeping for the ninth source-recovery continuation.

These are rational-polynomial certificates and grading checks, not tests of
Nadel vanishing, curve existence, Gaussian surjectivity, or CY realizability.
Run: uv run --no-project python script/check_source_curve_budget.py
"""

from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json


def add(*polys):
    out = [Q(0)] * max(map(len, polys))
    for poly in polys:
        for i, coefficient in enumerate(poly):
            out[i] += coefficient
    while len(out) > 1 and not out[-1]:
        out.pop()
    return out


def scale(poly, coefficient):
    return [Q(coefficient) * x for x in poly]


def mul(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def shift(poly, a):
    out = [Q(0)] * len(poly)
    for i, x in enumerate(poly):
        for j in range(i + 1):
            out[j] += x * comb(i, j) * a ** (i - j)
    return out


def encoded(poly):
    return {str(i): str(x) for i, x in enumerate(poly) if x}


report = {
    "scope": "Exact arithmetic only; no geometric theorem or actual CY example is certified.",
    "hypotheses": [
        "V>=m^4; r>=V/6; positive integral Delta<=26m^3-1",
        "W_j=H^0(X,H I^(j+1)); actual curve statements require their proved geometric hypotheses",
        "Full CY section ring has dimension four and a-invariant zero",
    ],
    "identities": [],
    "universal_cutoffs": [],
}


def identity(name, lhs, rhs):
    assert add(lhs, scale(rhs, -1)) == [0], name
    report["identities"].append({"name": name, "lhs": encoded(lhs), "rhs": encoded(rhs)})


cost = add(scale(mul(mul([1, 1], [2, 1]), [3, 1]), Q(1, 6)), [-1])
next_cost = add(scale(mul(mul([2, 1], [3, 1]), [4, 1]), Q(1, 6)), [-1])
identity(
    "leading_jet_target_binomial_difference",
    add(next_cost, scale(cost, -1)),
    scale(mul([2, 1], [3, 1]), Q(1, 2)),
)
assert sum(x * 3**i for i, x in enumerate(cost)) == 19
identity("mixed_multiplier_F_coefficient_times_j", add([-2, 1], [2, 2]), [0, 3])

for name, threshold, polynomial, factored, conclusion in [
    (
        "three_jet_section_budget", 2964,
        [17, 0, 0, -494, Q(1, 6)],
        add([17], scale(mul([0, 0, 0, 1], [-2964, 1]), Q(1, 6))),
        "r-19Delta-2>0 for every m>=2964",
    ),
    (
        "common_curve_nef_failure_cube", 702,
        [27, 0, 0, -702, 1],
        add([27], mul([0, 0, 0, 1], [-702, 1])),
        "V-27Delta>0 for every m>=702",
    ),
]:
    identity(name + "_factorization", polynomial, factored)
    shifted = shift(polynomial, threshold)
    assert shifted[0] > 0 and all(x >= 0 for x in shifted)
    report["universal_cutoffs"].append({
        "name": name, "parameter": f"m={threshold}+t, t>=0",
        "coefficients_in_t": encoded(shifted), "conclusion": conclusion,
    })

assert Q(1, 3) + Q(2, 3) * Q(3, 4) == Q(5, 6)
report["curve_degree_exponent"] = {
    "formula": "V^(1/3) Delta^(2/3), with inherited Delta=O(V^(3/4)), gives O(V^(5/6))",
    "warning": "A degree budget for reduced source curves; not a bound for the complete volume V.",
}

gaussian = []
for n in (4, 5):
    for a in range(1, n):
        b = n - a
        u, v = Q(a, n), Q(-b, n)
        assert u == 1 - Q(b, n) and u*b + v*a == 0
        gaussian.append({"weight": n, "partition": [a, b],
                         "horizontal_coefficients": [str(u), str(v)]})
report["euler_horizontal_checks"] = gaussian
report["lifting_window"] = [
    {"koszul_column": -p, "cotangent_degree": p + 1,
     "negative_weight": -2-p, "multiplicity": comb(3, p),
     "dual_local_cohomology_degree": 3-p, "dual_positive_weight": 2+p}
    for p in range(4)
]
assert [x["dual_local_cohomology_degree"] for x in report["lifting_window"]] == [3, 2, 1, 0]
report["unproved_geometry"] = [
    "The actual jet-system and source-curve conclusions are proved in work notes, not by this script.",
    "Sheaf generation of Omega_T(4A) does not certify global Gaussian surjectivity.",
    "No vanishing of H1(Omega_T(3A)) or degree-five vertex differential torsion is certified.",
    "No old MMP tau bound, sublinear complete CY source divisor, or uniform V bound is certified.",
]

target = Path(__file__).resolve().parents[1] / "output" / "source-curve-budget-check.json"
target.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"identities": len(report["identities"]),
                  "universal_cutoffs": len(report["universal_cutoffs"]),
                  "horizontal_checks": len(gaussian),
                  "window_terms": len(report["lifting_window"]),
                  "output": str(target)}, ensure_ascii=False))
