#!/usr/bin/env python3
"""Exact symbolic audit for work/norm-capture.md.

Only rational powers and polynomial identities are checked. No rank scan,
matrix example, spectral simulation, or external numerical library is used.
Analytic inputs are explicitly excluded from the executed-check count.
"""

import argparse
from fractions import Fraction as F
import json
from pathlib import Path


checks = []


def equality(name, actual, expected, statement):
    assert actual == expected, (name, actual, expected)
    checks.append({"name": name, "status": "PASS", "statement": statement,
                   "exact_value": str(actual)})


def inequalities(name, pairs, statement, assumptions):
    assert all(a <= b for a, b in pairs), (name, pairs)
    checks.append({"name": name, "status": "PASS", "statement": statement,
                   "exact_comparisons": [f"{a} <= {b}" for a, b in pairs],
                   "assumptions": assumptions})


# Polynomials in two formal commuting variables, stored by exponent pair.
def clean(p):
    return {k: F(v) for k, v in p.items() if v}


def plus(p, q):
    keys = p.keys() | q.keys()
    return clean({k: p.get(k, F(0)) + q.get(k, F(0)) for k in keys})


def times(p, q):
    result = {}
    for (a, b), v in p.items():
        for (c, d), w in q.items():
            key = (a+c, b+d)
            result[key] = result.get(key, F(0)) + v*w
    return clean(result)


def scale(c, p):
    return clean({k: F(c)*v for k, v in p.items()})


def polynomial_identity(name, left, right, statement):
    residual = plus(left, scale(-1, right))
    assert residual == {}, (name, residual)
    checks.append({"name": name, "status": "PASS", "statement": statement,
                   "cleared_polynomial_residual": "0"})


one = {(0, 0): F(1)}
x = {(1, 0): F(1)}
y = {(0, 1): F(1)}
one_minus_x = plus(one, scale(-1, x))

floor = F(13) + F(227, 14)
equality("external_floor_power", floor, F(409, 14),
         "The preceding paid floor is R>=K*N^(409/14).")

capture_energy = F(11, 2)-floor-1
capture_mass1 = F(11, 2)-floor
capture_mass2 = F(11)-2*floor
capture_mass3 = F(83, 2)-3*floor
equality("capture_energy_term", capture_energy, -F(173, 7),
         "N^(11/2)*q^2/R costs K^-1*N^(-173/7).")
equality("capture_first_mass_term", capture_mass1, -F(166, 7),
         "N^(11/2)/R costs K^-1*N^(-166/7).")
equality("capture_second_mass_term", capture_mass2, -F(332, 7),
         "N^11/R^2 costs K^-2*N^(-332/7).")
equality("capture_third_mass_term", capture_mass3, -F(323, 7),
         "N^(83/2)/R^3 costs K^-3*N^(-323/7).")
inequalities("dominant_capture_term",
             [(capture_energy, capture_mass1),
              (capture_mass2, capture_mass1),
              (capture_mass3, capture_mass1),
              (F(-2), F(-1)), (F(-3), F(-1))],
             "All capture terms are bounded by a constant times K^-1*N^(-166/7).",
             ["N>=1", "K>=1"])

source_first = -F(7, 4)*13-F(3, 2)
source_second = -F(13)-F(32, 7)
equality("first_source_term", source_first, -F(97, 4),
         "The first source term is K^(-7/4)*N^(-97/4).")
equality("second_source_term", source_second, -F(123, 7),
         "The second source term is K^-1*N^(-123/7).")
inequalities("source_second_term_dominates",
             [(source_first, source_second), (F(-7, 4), F(-1))],
             "The second source term controls the total source at this floor.",
             ["N>=1", "K>=1"])

high_norm = source_second-F(27, 2)
high_norm_squared = 2*high_norm
equality("spectral_norm_tail", high_norm, -F(435, 14),
         "The high-sector norm costs K^(-3/2)*N^(-435/14).")
equality("orthogonal_squared_loss", high_norm_squared, -F(435, 7),
         "Orthogonality makes the squared-norm loss K^-3*N^(-435/7).")
equality("scalar_gate_squared_norm_loss", F(-20)*2, F(-40),
         "The gate's squared-norm loss is O(zeta^2)=O(K^-2*N^-40).")
inequalities("subsequent_losses_below_capture",
             [(high_norm_squared, capture_mass1), (F(-40), capture_mass1),
              (F(-3), F(-1)), (F(-2), F(-1))],
             "Both later norm losses are smaller than the original forest-capture debit.",
             ["N>=1", "K>=1"])

polynomial_identity(
    "scalar_gate_loss_factorization",
    plus(scale(2, one_minus_x), scale(-1, plus(one, scale(-1, times(x, x))))),
    times(one_minus_x, one_minus_x),
    "2(1-x)-(1-x^2)=(1-x)^2>=0 for a scalar contraction x.")

equality("safe_normalization_square", 1/(1-F(1, 2)), F(2),
         "Delta<=1/2 gives mu^-2<=2 and mu^-1<=sqrt(2).")
polynomial_identity(
    "normalization_inverse_loss",
    plus(scale(2, times(x, one_minus_x)), scale(-1, x)),
    times(x, plus(one, scale(-2, x))),
    "After multiplying by 1-d: 2d-d/(1-d)=d(1-2d)/(1-d)>=0 for 0<=d<=1/2.")

charge_relative = source_second+F(1, 2)
graph_absolute = source_second+F(27, 2)
graph_relative = graph_absolute+1
equality("normalized_relative_charge", charge_relative, -F(239, 14),
         "Division by q~N^-1/2 gives relative charge residual K^-1*N^(-239/14).")
equality("graph_absolute_residual", graph_absolute, -F(57, 14),
         "The prior Hamiltonian residual is K^-1/2*N^(-57/14).")
equality("normalized_relative_Hamiltonian", graph_relative, -F(43, 14),
         "Division by q^2~N^-1 gives relative Hamiltonian residual K^-1/2*N^(-43/14).")

polynomial_identity(
    "Rayleigh_quadratic_bound",
    plus(times(plus(x, y), plus(x, y)), scale(-1, times(x, x))),
    plus(scale(2, times(x, y)), times(y, y)),
    "(q+e)^2-q^2=2qe+e^2, after Cauchy--Schwarz on the actual cross term.")
inequalities("Rayleigh_relative_quadratic_term_is_smaller",
             [(2*charge_relative, charge_relative), (F(-2), F(-1))],
             "The squared relative source term is bounded by the linear relative source term.",
             ["N>=1", "K>=1"])

polynomial_identity(
    "homogeneous_current_normalization",
    plus(plus(scale(F(1, 3), one), y), scale(-F(1, 3), one_minus_x)),
    plus(y, scale(F(1, 3), x)),
    "Clearing 1-d: ((1/3+e)/(1-d)-1/3)*(1-d)=e+d/3.")

equality("canonical_mass_residual", graph_absolute+1, -F(43, 14),
         "Multiplication by 2N gives the same mass-scaled residual exponent as division by q^2.")
equality("canonical_mass_spectral_probability", 2*(graph_absolute+1), -F(43, 7),
         "Chebyshev for the spectral measure gives K^-1*w^-2*N^(-43/7).")

non_tested_analytic_inputs = [
    {
        "name": "original_all_form_forest_capture",
        "source": "source@104716666422a5bb310d009b335baf713fea58a5/work/adaptive-forest-frame.md (15)",
        "scope": "The original complete adaptive forest map, including all stopped physical cores and centers."
    },
    {
        "name": "same_actual_forest_map",
        "sources": ["forest-physical-current.md", "recursive-eigenstate-source.md (1)-(3)",
                    "stopped-soft-current-cancellation.md (19)"],
        "scope": "Corrections change the retained equation or observables, not the analysis map."
    },
    {
        "name": "preceding_graph_source_and_joint_support",
        "source": "research-atlas-cache@cba923a5636356a5f0438e3a6fdda3e0636e457b/work/graph-source-regularization.md",
        "scope": "The spectral projection is applied before the own-child smooth graph-gate product; no commutation is presumed."
    },
    {
        "name": "current_homogeneity_and_spectral_theorem",
        "scope": "Actual signed weak current is quadratic; the spectral observation does not apply a new support-destroying projection."
    }
]

payload = {
    "status": "PASS",
    "scope": "work/norm-capture.md",
    "checks_count": len(checks),
    "checks": checks,
    "non_tested_analytic_inputs_count": len(non_tested_analytic_inputs),
    "non_tested_analytic_inputs": non_tested_analytic_inputs,
    "policy": {
        "rank_scans": False,
        "matrix_examples": False,
        "numeric_physics": False,
        "proof_scope": "Exact-witness conditional normalized canonical graph source, with all physical sectors retained."
    }
}

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, help="Write the full exact-check JSON to this path.")
args = parser.parse_args()
if args.output is not None:
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2)+"\n", encoding="utf-8")
print(json.dumps({"status": payload["status"], "checks_count": len(checks),
                  "non_tested_analytic_inputs_count": len(non_tested_analytic_inputs),
                  "output": str(args.output) if args.output is not None else None}))
