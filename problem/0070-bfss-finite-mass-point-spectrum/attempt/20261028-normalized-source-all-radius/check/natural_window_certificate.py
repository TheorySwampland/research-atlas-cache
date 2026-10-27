#!/usr/bin/env python3
"""Exact budget audit for the natural-window source.

This checks rational exponents and uniform monomial domination under N,G>=1.
It does not prove any cited analytic input or sample ranks/configurations.
"""

import argparse
from fractions import Fraction as F
import json
from pathlib import Path


checks = []


def exact(name, actual, expected, meaning):
    assert actual == expected, (name, actual, expected)
    checks.append({
        "name": name, "status": "PASS", "meaning": meaning,
        "actual": [str(x) for x in actual] if isinstance(actual, tuple) else str(actual),
    })


def dominated(name, monomials, majorant, meaning):
    """Pairs are (power of G, power of N); no upper bound for G is used."""
    assert all(g <= majorant[0] and n <= majorant[1] for g, n in monomials), name
    checks.append({
        "name": name, "status": "PASS", "meaning": meaning,
        "assumptions": ["G >= 1", "N >= 1"],
        "monomial_powers": [[str(g), str(n)] for g, n in monomials],
        "majorant_powers": [str(x) for x in majorant],
    })


p = F(2)
floor = p + F(227, 14)
source_one = (-F(7, 4), -F(7, 4)*p - F(3, 2))
source_two = (-F(1), -p - F(32, 7))
source_bound = (-F(1), -F(5))
q_power = -F(1, 2)
zeta = (-F(1), -F(6))

exact("external_floor", floor, F(255, 14),
      "The selected external floor is at least G*N^(255/14).")
exact("both_source_terms", source_one + source_two,
      (-F(7, 4), -F(5), -F(1), -F(46, 7)),
      "Both original residual terms survive substitution.")
dominated("source_uniform_bound", [source_one, source_two], source_bound,
          "Each source term is bounded by G^-1*N^-5, with no rank upper bound for G.")

capture = [
    (-F(1), F(11, 2)-floor-1),
    (-F(1), F(11, 2)-floor),
    (-F(2), F(11)-2*floor),
    (-F(3), F(83, 2)-3*floor),
]
exact("capture_exponents", tuple(n for g, n in capture),
      (-F(96, 7), -F(89, 7), -F(178, 7), -F(92, 7)),
      "The energy term and all three original forest norm terms are retained.")
dominated("capture_uniform_bound", capture, (-F(1), -F(89, 7)),
          "The first mass term controls the forest defect.")

relative_charge = (source_bound[0], source_bound[1]-q_power)
H_source = (source_bound[0], source_bound[1]+q_power)
relative_H = (H_source[0], H_source[1]-2*q_power)
exact("first_order_relative_residual", relative_charge,
      (-F(1), -F(9, 2)), "Division by q gives the normalized charge scale.")
exact("natural_window_H_residual", H_source,
      (-F(1), -F(11, 2)), "A cutoff comparable to q^2 costs q*r, not a growing power of N.")
exact("Hamiltonian_relative_residual", relative_H,
      relative_charge, "Division of q*r by q^2 recovers r/q.")

gate_charge = (zeta[0], zeta[1]+q_power)
gate_H_relative = (zeta[0], zeta[1]-2*q_power)
dominated("gate_charge_paid", [gate_charge], source_bound,
          "The gate's zeta*q charge error is smaller than the complete source.")
dominated("gate_Hamiltonian_paid", [gate_H_relative], relative_charge,
          "The gate's zeta/q^2 error is smaller than the relative graph-source bound.")

bare_transfer = (1+source_bound[0], source_bound[1]-q_power)
soft_transfer = (1+source_bound[0], source_bound[1]-2*q_power)
exact("bare_and_soft_current_terms", bare_transfer + soft_transfer,
      (F(0), -F(9, 2), F(0), -F(4)),
      "The bounded soft term costs S*r/q^2 and dominates the charge-scale bare debit.")
dominated("spectral_current_transfer", [bare_transfer, soft_transfer],
          (F(0), -F(4)), "The complete spectral current change is O(q*N^-4).")

gate_bare = (1+zeta[0], zeta[1])
gate_soft = (1+2*zeta[0], 2*zeta[1]-q_power)
exact("gate_current_terms", gate_bare + gate_soft,
      (F(0), -F(6), -F(1), -F(23, 2)),
      "The soft gate debit uses its quadratic norm error.")
dominated("gate_current_transfer", [gate_bare, gate_soft],
          (F(0), -F(6)), "The gate current debit is smaller than the spectral debit.")

orthogonal_loss = (2*source_bound[0], 2*source_bound[1]-2*q_power)
gate_norm_loss = (2*zeta[0], 2*zeta[1])
leakage_probability = (4*zeta[0], 4*zeta[1])
exact("orthogonal_spectral_loss", orthogonal_loss,
      (-F(2), -F(9)), "The orthogonal squared-norm loss is r^2/Λ.")
exact("gate_norm_loss", gate_norm_loss,
      (-F(2), -F(12)), "The norm-squared loss is O(zeta^2), not O(zeta).")
dominated("gate_norm_loss_paid", [gate_norm_loss], orthogonal_loss,
          "The displayed total norm defect needs only the forest and spectral terms.")
exact("post_gate_leakage_probability", leakage_probability,
      (-F(4), -F(24)), "The high-window mass after gating is the square of O(zeta^2).")

analytic_inputs = [
    "The complete canonical forest source and its admissible external-floor enlargement.",
    "The fixed-rank signed charge-scale bilinear curvature envelope, including spectator tensoring.",
    "The bounded compact-soft curvature operator for the actual ordinary hard projections.",
    "The all-form near-isometric capture of the same full forest.",
    "Strong spectral commutation and the spectral theorem for the physical canonical charges.",
    "The previously proved smooth own-child product gate on the total Hamiltonian graph.",
]
payload = {
    "status": "PASS",
    "scope": "work/natural-mass-window-source.md",
    "checks_count": len(checks),
    "checks": checks,
    "non_tested_analytic_inputs_count": len(analytic_inputs),
    "non_tested_analytic_inputs": analytic_inputs,
    "rank_scans": False,
    "matrix_examples": False,
    "numeric_physics": False,
}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path)
args = parser.parse_args()
if args.output:
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2)+"\n")
print(json.dumps({
    "status": payload["status"], "checks_count": len(checks),
    "non_tested_analytic_inputs_count": len(analytic_inputs),
    "output": str(args.output) if args.output else None,
}))
