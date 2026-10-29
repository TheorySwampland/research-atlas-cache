#!/usr/bin/env python3
"""Exact arithmetic checks for the canonical/normalization defect notes.

Run with `uv run --no-project python script/check_canonical_defects.py` from
this attempt. This certifies polynomial and local monomial calculations,
not the inherited CY theorems, geometric realization, or global boundedness.
"""

from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json


def add(*polys):
    size = max(map(len, polys), default=0)
    result = [Q(0)] * size
    for poly in polys:
        for degree, value in enumerate(poly):
            result[degree] += value
    while result and result[-1] == 0:
        result.pop()
    return tuple(result)


def scale(poly, coefficient):
    return add(tuple(coefficient * value for value in poly))


def mul(left, right):
    result = [Q(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return add(result)


def same(left, right):
    assert add(left) == add(right), (left, right)


n = (Q(0), Q(1))
choose2 = scale(mul(n, (-Q(1), Q(1))), Q(1, 2))
choose3 = scale(mul(mul(n, (-Q(1), Q(1))), (-Q(2), Q(1))), Q(1, 6))
shifted_choose3 = scale(mul(mul(n, (Q(1), Q(1))), (Q(2), Q(1))), Q(1, 6))

# Compare coefficients of Delta and eta independently, for every n.
adj_delta = (Q(0), -Q(1, 6), Q(0), Q(1, 6))
adj_eta = (Q(0), Q(1, 4), -Q(1, 4))
norm_eta = (Q(0), Q(1, 4), Q(1, 4))
same(adj_delta, add(choose3, choose2))
same(adj_eta, scale(choose2, -Q(1, 2)))
same(add(norm_eta, scale(adj_eta, -1)), (Q(0), Q(0), Q(1, 2)))
same(add(adj_delta, scale(adj_eta, 2)), choose3)
same(add(adj_delta, scale(norm_eta, 2)), shifted_choose3)

# Surface formulas: one formal base multiplicity b, and independent KZ, NZ.
b_squared = (Q(0), Q(0), Q(1))
b_times_b_plus_one = (Q(0), Q(1), Q(1))
same(add(b_squared, scale(b_times_b_plus_one, -Q(1, 2))),
     (Q(0), -Q(1, 2), Q(1, 2)))
assert Q(1) - Q(0, 2) == 1       # K_Sigma . Z_fixed coefficient
assert Q(1) - Q(1, 2) == Q(1, 2) # N . Z_fixed coefficient

def multivariate_add(left, right, sign=1):
    result = dict(left)
    for monomial, value in right.items():
        result[monomial] = result.get(monomial, 0) + sign * value
    return {monomial: value for monomial, value in result.items() if value}


def multivariate_mul(left, right):
    result = {}
    for a, coefficient_a in left.items():
        for b, coefficient_b in right.items():
            monomial = tuple(x + y for x, y in zip(a, b))
            result[monomial] = result.get(monomial, 0) + coefficient_a * coefficient_b
    return result


# Expand (d+alpha)^2 - (d+Delta)d independently in the three variables.
d_var = {(1, 0, 0): 1}
alpha_var = {(0, 1, 0): 1}
delta_var = {(0, 0, 1): 1}
mixed = multivariate_add(d_var, alpha_var)
mixed_expansion = multivariate_add(
    multivariate_mul(mixed, mixed),
    multivariate_mul(multivariate_add(d_var, delta_var), d_var), -1)
assert mixed_expansion == {(1, 1, 0): 2, (1, 0, 1): -1, (0, 2, 0): 1}

monomial_cases = 0
colength_cases = 0
thresholds = []
for k in range(1, 13):
    # Successive point blowups: each new center is only on the newest E.
    base_order = discrepancy = 0
    valuations = []
    for j in range(1, k + 1):
        base_order += 1
        discrepancy += 2
        assert (base_order, discrepancy) == (j, 2 * j)
        valuations.append((j, 2 * j))
    sigma = min(Q(a, b) for b, a in valuations)
    lct = min(Q(a + 1, b) for b, a in valuations)
    assert sigma == 2
    assert lct == 2 + Q(1, k)
    thresholds.append({"k": k, "sigma": str(sigma), "lct": str(lct)})

    for degree in range(1, 9):
        missing_power = missing_multiplier = 0
        for x in range(degree + 1):
            for y in range(degree + 1):
                for z in range(k * degree + 1):
                    weighted = k * x + k * y + z
                    ordinary_power = x + y + z // k >= degree
                    newton_power = weighted >= k * degree
                    assert ordinary_power == newton_power

                    howald = k * (x + 1) + k * (y + 1) + z + 1 > k * degree
                    resolution = all(j * x + j * y + z >= (degree - 2) * j
                                     for j, _ in valuations)
                    ordinary_shifted = x + y + z // k >= max(degree - 2, 0)
                    assert howald == resolution == ordinary_shifted
                    missing_power += not ordinary_power
                    missing_multiplier += not howald
                    monomial_cases += 1
        assert missing_power == k * comb(degree + 2, 3)
        assert missing_multiplier == k * (comb(degree, 3) if degree >= 3 else 0)
        colength_cases += 1

report = {
    "status": "passed",
    "date_utc": "2026-10-29",
    "scope": "Exact polynomial identities and local curvilinear arithmetic only; no CY existence, inherited theorem, or global bound is certified.",
    "universal_identities": [
        "delta_n = binom(n,3)*Delta + binom(n,2)*delta_2",
        "epsilon_n - delta_n = n^2*eta/2 - h1(nM)",
        "eta=2*Delta: delta_n=Delta*binom(n,3)",
        "eta=2*Delta: epsilon_n=Delta*binom(n+2,3)-h1(nM)",
        "surface delta_2 = K.Z + N.Z/2 + sum b*(b-1)/2",
        "(d+alpha)^2 - (d+Delta)*d = d*(2*alpha-Delta)+alpha^2",
    ],
    "local_enumeration": {
        "k_range": [1, 12],
        "degree_range": [1, 8],
        "monomial_cases": monomial_cases,
        "colength_cases": colength_cases,
        "power_colength": "k*binom(n+2,3)",
        "multiplier_colength": "k*binom(n,3)",
        "all_powers_integrally_closed": "Finite enumeration agrees with the general membership proof in the note.",
    },
    "point_principalization": thresholds,
    "evidence_boundary": [
        "The all-Chern Du Val theorem is an inherited internal pending-review input.",
        "Local models are not asserted to occur on an actual minimum-volume CY.",
        "The quadratic adjoint gap is not the quadratic normalized-ring gap.",
        "No old-quartic MMP tau bound or sublinear complete source-volume divisor is produced.",
    ],
}
destination = Path(__file__).resolve().parents[1] / "output" / "canonical-defect-check.json"
destination.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"status": "passed", "monomial_cases": monomial_cases,
                  "colength_cases": colength_cases, "output": str(destination)},
                 ensure_ascii=False))
