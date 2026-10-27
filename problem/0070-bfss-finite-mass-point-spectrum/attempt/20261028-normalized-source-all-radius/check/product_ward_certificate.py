#!/usr/bin/env python3
"""Universal symbolic checks for the common-width product Ward theorem.

No rank sweep, sampled configuration or numerical example is run.
Every reported check is an exact identity, a rational constant comparison,
or a mass-window exponent calculation.  The analytic estimates and operator
domains are proved in work/product-inertia-ward.md, not inferred from this certificate.
"""

import argparse
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json


counts = Counter()
names = []


def check(category, name, condition):
    assert condition, f"{category}: {name}"
    counts[category] += 1
    names.append(f"{category}: {name}")


def add(*ps):
    result = {}
    for p in ps:
        for word, coefficient in p.items():
            result[word] = result.get(word, F(0)) + coefficient
    return {w: c for w, c in result.items() if c}


def scale(p, coefficient):
    return {w: F(coefficient) * c for w, c in p.items() if F(coefficient) * c}


def mul(*ps, commutative=False):
    result = {(): F(1)}
    for p in ps:
        product = {}
        for u, a in result.items():
            for v, b in p.items():
                word = tuple(sorted(u + v)) if commutative else u + v
                product[word] = product.get(word, F(0)) + a * b
        result = {w: c for w, c in product.items() if c}
    return result


def cmul(*ps):
    return mul(*ps, commutative=True)


def comm(p, q):
    return add(mul(p, q), scale(mul(q, p), -1))


def anti(p, q):
    return add(mul(p, q), mul(q, p))


def symbol(name):
    return {(name,): F(1)}


one = {(): F(1)}
P, E, x = map(symbol, ("P", "E", "x"))
P_new = cmul(P, x)
E_new = add(cmul(E, x), cmul(P, add(one, scale(x, -1))))
remainder_new = add(one, scale(P_new, -1), scale(E_new, -1))
remainder_induction = add(
    cmul(add(one, scale(P, -1)), add(one, scale(x, -1))),
    cmul(x, add(one, scale(P, -1), scale(E, -1))),
)
check(
    "universal_product",
    "nonnegative remainder induction at arbitrary child count",
    add(remainder_new, scale(remainder_induction, -1)) == {},
)

gradient_new = add(
    scale(cmul(x, x, P, E), 4),
    scale(cmul(P, P, x, add(one, scale(x, -1))), 4),
)
check(
    "universal_product",
    "exact squared angle-gradient induction",
    add(gradient_new, scale(cmul(P_new, E_new), -4)) == {},
)
check(
    "universal_product",
    "one minus four F times one-minus-F is a square",
    add(
        one,
        scale(cmul(P, add(one, scale(P, -1))), -4),
        scale(cmul(add(scale(P, 2), scale(one, -1)),
                    add(scale(P, 2), scale(one, -1))), -1),
    ) == {},
)
c, s = map(symbol, ("c", "s"))
check(
    "universal_product",
    "sine-cosine partition mixed derivative cancels symbolically",
    add(cmul(c, scale(s, -1)), cmul(s, c)) == {},
)
check(
    "universal_product",
    "unit tangent has the same squared norm as unit position",
    add(
        cmul(scale(s, -1), scale(s, -1)), cmul(c, c),
        scale(add(cmul(c, c), cmul(s, s)), -1),
    ) == {},
)

# Necessary rank-uniform normalizations, after the analytic inequalities
# d<=n^2, d>=3n^2/4, kappa<=2^14*n^8 and beta>=4/5.
check("constants", "lambda dimension factor", F(4, 3 * 1536) == F(1, 1152))
check("constants", "Hardy coefficient in J_a", F(6 * 2**14, 2**20) == F(3, 32))
check(
    "constants", "Hardy n exponent after d<=n^2",
    1 + 8 + F(1, 3) - F(40, 3) + 2 == -2,
)
check(
    "constants", "sigma observation coefficient in J_a",
    F(27, 1536) * F(16, 9) == F(1, 32),
)
check("constants", "combined first two J_a coefficients", F(3, 32) + F(1, 32) == F(1, 8))
check(
    "constants", "radial energy coefficient",
    F(27, 8) * 32 * F(1, 1152) == F(3, 32),
)
check(
    "constants", "radial norm coefficient",
    F(27, 8) * 2 * F(1, 1152) == F(3, 512),
)
check(
    "constants", "coarse final J_a energy majorant",
    F(1, 24) + F(3, 32) < 1,
)
check(
    "constants", "coarse final J_a norm majorant",
    F(1, 8) < 1 and F(3, 512) < 1,
)
check(
    "constants", "radial source-gradient coefficient",
    27 * F(1, 1152) == F(3, 128),
)
check(
    "constants", "source-gradient square-root comparison",
    3**2 <= (4**2) * 2,
)
check(
    "constants", "angle source debit majorant",
    F(1, 8) * F(1, 4) + F(1, 32) == F(1, 16),
)
check(
    "constants", "sum of angle source debits fits physical form",
    F(1, 16) * F(2, 3) == F(1, 24)
    and F(1, 16) * 13 * F(1, 2) < 1,
)
check(
    "constants", "K dominates radial denominator term at all ranks",
    2**10 * 3 >= F(2, 1) / F(4, 5),
)

# Full Ward algebra: the scalar F commutes with B, but never with C or H.
H, B, Fsym, C, Y, Q, Psym = map(symbol, ("H", "B", "F", "C", "Y", "Q", "P"))


def commute_scalar_with_B(p):
    result = {}
    for word, coefficient in p.items():
        word = list(word)
        changed = True
        while changed:
            changed = False
            for j in range(len(word) - 1):
                if word[j:j+2] == ["B", "F"]:
                    word[j:j+2] = ["F", "B"]
                    changed = True
        key = tuple(word)
        result[key] = result.get(key, F(0)) + coefficient
    return {w: c for w, c in result.items() if c}


ward_difference = add(
    scale(comm(H, mul(Fsym, B)), 2),
    scale(anti(Fsym, comm(H, B)), -1),
    scale(anti(comm(H, Fsym), B), -1),
)
check(
    "noncommutative_algebra", "complete scalar-product Ward identity",
    commute_scalar_with_B(ward_difference) == {},
)
projection_F = add(mul(comm(H, C), Y, C), mul(C, Y, comm(H, C)))
check(
    "noncommutative_algebra", "hard compression retains positive iF correction",
    add(mul(C, comm(H, Y), C),
        scale(comm(H, mul(C, Y, C)), -1), projection_F) == {},
)
C_expanded = add(one, scale(Psym, -1))
soft_Q = add(mul(Psym, Q), mul(Q, Psym), scale(mul(Psym, Q, Psym), -1))
check(
    "noncommutative_algebra", "actual hard charge equals charge minus all soft legs",
    add(mul(C_expanded, Q, C_expanded), scale(Q, -1), soft_Q) == {},
)

# The first-order scalar Leibniz rule gives
# [Q,Phi^2]=Phi[Q,Phi]+[Q,Phi]Phi and the symbol commutes with Phi.
# The following exact free-algebra expansion checks its symmetrized form.
Phi, A = map(symbol, ("Phi", "A"))
QPhi = add(mul(Phi, Q), A)
left = mul(Phi, QPhi)
right = add(mul(Phi, Phi, Q), scale(add(mul(Phi, A), mul(A, Phi)), F(1, 2)))
scalar_diff = add(left, scale(right, -1))
# Normalize A Phi = Phi A, precisely the scalar first-order symbol rule.
normalized_scalar_diff = {}
for word, coefficient in scalar_diff.items():
    key = ("Phi", "A") if word == ("A", "Phi") else word
    normalized_scalar_diff[key] = normalized_scalar_diff.get(key, F(0)) + coefficient
check(
    "noncommutative_algebra", "half anticommutator is Phi Q Phi",
    all(v == 0 for v in normalized_scalar_diff.values()),
)

eps_power, q_power = F(-4), F(-1, 2)
check(
    "mass_window_powers", "ordinary product flux relative exponent",
    eps_power + (F(3, 2) + 1) / 2 - q_power == F(-9, 4),
)
check(
    "mass_window_powers", "hard-row product flux relative exponent",
    eps_power + (F(5, 2) + 2) / 2 - q_power == F(-5, 4),
)
check(
    "mass_window_powers", "soft-charge relative exponent",
    F(-2, 2) - q_power == F(-1, 2),
)
check(
    "mass_window_powers", "original source relative exponent",
    F(-13, 4) - q_power == F(-11, 4),
)
check(
    "mass_window_powers", "gated hard charge relative exponent",
    eps_power + F(-1, 2) + 1 - q_power == -3,
)
check(
    "mass_window_powers", "Hamiltonian projection correction relative exponent",
    -3 + 1 - q_power == F(-3, 2),
)
check(
    "mass_window_powers", "joint hard current loss relative exponent",
    2 * eps_power + 2 - q_power == F(-11, 2),
)
check(
    "mass_window_powers", "new first-order source cost is below existing floor",
    eps_power + F(1, 2) == F(-7, 2)
    and eps_power + F(1, 2) < F(-13, 4),
)

report = {
    "status": "passed",
    "total_executed_assertions": sum(counts.values()),
    "assertions_by_category": dict(counts),
    "rank_sweeps": 0,
    "sampled_configurations": 0,
    "numerical_examples": 0,
    "method": "Universal polynomial identities, free operator algebra, rational constants and exact exponents only.",
    "analytic_inputs_not_computationally_certified": [
        "Original physical forms, canonical kinetic coordinates and graded Clifford symbol.",
        "Published full-inertia tail and polynomial Hardy inequality.",
        "Physical and Hamiltonian core closure.",
        "Actual complete source and noncommuting compact-response estimates.",
    ],
    "remaining_term": "The good-primitive Hamiltonian commutator remains a weak form; no unbounded source cancellation is inferred.",
    "checks": names,
}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path)
args = parser.parse_args()
path = args.output or (Path(__file__).resolve().parents[1] / "output" / "product-ward-certificate.json")
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({
    "status": report["status"],
    "total_executed_assertions": report["total_executed_assertions"],
    "assertions_by_category": report["assertions_by_category"],
    "rank_sweeps": 0,
    "sampled_configurations": 0,
    "report": str(path),
}, indent=2))
