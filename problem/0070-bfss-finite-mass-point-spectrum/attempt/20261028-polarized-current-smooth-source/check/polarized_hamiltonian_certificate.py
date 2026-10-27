#!/usr/bin/env python3
"""Exact universal audit for polarized range and Hamiltonian current averaging.

No matrix example, rank scan, spectral discretization, or floating-point
computation is performed. Functional analysis and source inputs are not
certified by this arithmetic script.
"""

import argparse
from fractions import Fraction as F
import json
from pathlib import Path

checks = []


def equal(name, actual, expected, statement):
    assert actual == expected, (name, actual, expected)
    checks.append({"name": name, "status": "PASS",
                   "statement": statement, "exact_value": str(actual)})


def poly_add(a, b):
    keys = a.keys() | b.keys()
    return {k: a.get(k, F(0)) + b.get(k, F(0))
            for k in keys if a.get(k, F(0)) + b.get(k, F(0))}


def poly_scale(c, a):
    return {k: F(c)*v for k, v in a.items() if F(c)*v}


def poly_mul(a, b):
    out = {}
    for w, x in a.items():
        for z, y in b.items():
            out[w+z] = out.get(w+z, F(0)) + x*y
    return {k: v for k, v in out.items() if v}


def sym(name):
    return {(name,): F(1)}


def comm(a, b):
    return poly_add(poly_mul(a, b), poly_scale(-1, poly_mul(b, a)))


def formal(name, actual, expected, statement):
    residual = poly_add(actual, poly_scale(-1, expected))
    assert not residual, (name, residual)
    checks.append({"name": name, "status": "PASS",
                   "statement": statement, "formal_residual": "0"})


equal("joint_negative_row_coefficient", F(4, 16), F(1, 4),
      "Each negative charge sign adds (j/4) q sqrt(lambda) to the sixteen-row mean.")
equal("first_wrong_sector_cross_coefficient", -2+F(1, 4), -F(7, 4),
      "a_1(s,q)=s^2+q^2-(7/4)sq.")
equal("scalar_square_completion_cross", -2*F(7, 8), -F(7, 4),
      "The square (s-7q/8)^2 has the exact mixed coefficient.")
equal("scalar_square_completion_constant", F(7, 8)**2+F(15, 64), F(1),
      "Both scalar square completions leave 15/64 of the other squared variable.")
equal("annular_gap_dominates_joint_gap", F(1, 4)-F(15, 64), F(1, 64),
      "The quarter-gap outside the doubled charge window dominates 15/64.")
equal("point_wrong_sector_inverse", 1/F(15, 64), F(64, 15),
      "The norm and charge-graph projection bounds have the same factor 64/15.")
equal("whole_band_wrong_sector_count", F(16)+1, F(17),
      "Sixteen negative projections and the separate zero projection give 17.")
equal("whole_band_capture_coefficient", F(17)+2**2+1, F(22),
      "Adding low and high annular norm tails gives 22 r^2/q_-^2.")
equal("graph_tail_constant_term", F(16)+1+2**2, F(21),
      "16(1+kappa)^2+5 has constant coefficient 21.")
equal("graph_tail_linear_term", 16*F(2), F(32),
      "The mixed graph-tail coefficient is 32 kappa.")

S, K, Z, Zs, D = map(sym, ("S", "K", "Z", "Z*", "D"))
S2 = poly_mul(S, S)
DK = poly_add(poly_mul(S, K), poly_mul(K, S))
formal("Hamiltonian_Sylvester_identity", comm(S2, K), comm(S, DK),
       "[S^2,K]=[S,SK+KS] turns the square-root Ward form into a Hamiltonian Ward form.")
EZ = poly_add(poly_mul(S, Z), poly_scale(-1, poly_mul(Z, D)))
EZs = poly_add(poly_mul(Zs, S), poly_scale(-1, poly_mul(D, Zs)))
gram = poly_mul(Zs, Z)
formal("polar_Gram_commutator_sign", comm(gram, D),
       poly_add(poly_mul(EZs, Z), poly_scale(-1, poly_mul(Zs, EZ))),
       "[Z*Z,D]=E*Z-Z*E for E=SZ-ZD; the sign is retained.")

equal("Hamiltonian_average_endpoint_coefficient", F(2)*F(1, 2), F(1),
      "Two endpoints and ||K||<=D_*/(2sqrt(a)) yield D_*/(sqrt(a)T).")
equal("mass_time_boundary_power", F(1)+F(1, 2)-1, F(1, 2),
      "D_*=O(N), a=O(N^-1), and generator 2NH give O(sqrt(N)/T).")
equal("mass_time_boundary_schedule", F(1, 2)-F(3, 2), -F(1),
      "The symbolic schedule T=N^(3/2) gives an absolute O(N^-1) boundary.")
equal("relative_mass_time_boundary", -F(1)+F(1, 2), -F(1, 2),
      "The same boundary is O(N^-1/2) relative to q of order N^-1/2.")
equal("polarized_source_squared_loss", 2*(-F(5))+1, -F(9),
      "The squared source loss r^2/q_-^2 has power N^-9.")
equal("Hamiltonian_intertwiner_power", -F(5)-F(1, 2), -F(11, 2),
      "The Hamiltonian error is of order q_+ r.")
equal("mass_Duhamel_power", 1-F(11, 2), -F(9, 2),
      "The mass-scaled dynamical error has power N^-9/2.")
equal("relative_signed_bare_current_power", -F(5)+F(1, 2), -F(9, 2),
      "The intrinsic constant cancels in the bare-current transfer r/q.")
equal("relative_bounded_soft_current_power", -F(5)+1, -F(4),
      "The bounded compact-soft transfer retains the essential extra inverse charge.")
equal("polar_capture_current_power", -F(89, 7)+F(1, 2), -F(171, 14),
      "The original capture contribution to the polar current debit has power -171/14.")
equal("polar_source_current_power", -F(9)+F(1, 2), -F(17, 2),
      "The source-squared contribution to the polar current debit has power -17/2.")

result = {
    "status": "PASS",
    "checks_count": len(checks),
    "checks": checks,
    "scope": [
        "work/polarized-band-range.md",
        "work/hamiltonian-current-average.md"
    ],
    "rank_scans": False,
    "matrix_examples": False,
    "numeric_physics": False,
    "analytic_inputs_not_tested": [
        "The original all-form forest intertwiner and norm-capture bounds, and the actual graded canonical realization.",
        "The closed physical and canonical supersymmetry algebra, joint spectral calculus, and complete Clifford multiplicity evaluation.",
        "Unbounded Sylvester equations, their charge-graph domain justification, and inverse-square-root functional calculus.",
        "The inherited signed hard-current form envelope and the exact bounded hard-current normal form with its soft correction.",
        "The energy-only graded remainder bound and the commutation of child energy observables with the genuine Hamiltonian evolution."
    ]
}

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path)
args = parser.parse_args()
if args.output:
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
print(json.dumps({"status": result["status"], "checks_count": len(checks),
                  "output": str(args.output) if args.output else None}))

