#!/usr/bin/env python3
"""Universal coefficient audit for critical-pair-observation.md.

This file checks exact identities used in the proof, not matrix examples,
rank scans, operator domains, or a claim about the physical spectrum.
"""

import argparse
from fractions import Fraction as F
import json
from pathlib import Path


def multiply(a, b):
    result = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += F(x) * F(y)
    return tuple(result)


def certificate():
    checks = []

    def equal(name, actual, expected, statement):
        assert actual == expected, (name, actual, expected)
        checks.append({"name": name, "status": "PASS",
                       "statement": statement, "exact_value": str(actual)})

    def positive(name, margin, statement):
        assert margin > 0, (name, margin)
        checks.append({"name": name, "status": "PASS",
                       "statement": statement,
                       "strict_positive_margin": str(margin)})

    equal("IMS_gradient_cancellation",
          multiply((-1, 1), (1, 1)), (-1, 0, 1),
          "(sigma-1)(sigma+1)=r^2 cancels the apparent IMS singularity.")
    equal("IMS_gradient_bound_polynomial",
          multiply((-1, 1), (1, 2, 2, 2)), (-1, -1, 0, 0, 2),
          "2 sigma^4-sigma-1=(sigma-1)(2 sigma^3+2 sigma^2+2 sigma+1)>=0 for sigma>=1.")
    equal("critical_Hardy_coefficient", F(2)**2, F(4),
          "The integration-by-parts Cauchy-Schwarz coefficient is four.")
    equal("cutoff_kinetic_coefficient", F(4)*2, F(8),
          "The squared triangle inequality costs two in the cutoff gradient.")
    equal("cutoff_mass_coefficient", F(4)*2*2**2, F(32),
          "The cutoff derivative bound 2/a contributes 32/a^2.")
    equal("outer_mass_upper_coefficient", F(32)+4, F(36),
          "Given log(4)>1, C_*=32+4/log(4)^2<36.")
    equal("graph_mass_coefficient", F(2)*F(9, 2), F(9),
          "Two anchor mass terms and |E|<=9 Delta/2 give 9 Delta C_*.")
    positive("graph_mass_absorption_margin", F(8)*9*8-9*36,
             "At rank two, d^2=9 and c_2>8 imply 9 C_*<8 d^2 c_2.")
    equal("total_reciprocal_coefficient", F(8)+8, F(16),
          "Kinetic and mass absorption give 16 Delta d^2 H_2.")
    equal("explicit_threshold_log_factor", F(4)*2, F(8),
          "4 sigma divided by delta/(2 sigma^(3/2) L) is 8 sigma^(5/2) L/delta.")
    equal("explicit_threshold_sigma_power", F(1)+F(3, 2), F(5, 2),
          "The logarithmic threshold uses sigma^(5/2).")
    equal("explicit_threshold_cancellation", F(1, 2)*2, F(1),
          "The estimate L+log L<=2L cancels the threshold's factor 2L.")
    equal("weighted_observation_sigma_power", -1+2*F(3, 2), F(2),
          "F<=delta sigma^(-3/2) implies sigma^2<=delta^2/(sigma F^2).")
    equal("relative_rank_two_current_critical_power",
          2*(-F(3, 4))+F(3, 2), F(0),
          "The sufficient rate is delta_N=o(N^(-3/4)).")
    equal("relative_rank_two_current_at_uniform_width",
          2*(-F(1))+F(3, 2), -F(1, 2),
          "The universal choice delta_N=N^-1 gives relative O(N^-1/2).")

    return {
        "scope": "Exact universal coefficient and exponent identities only",
        "matrix_examples": False,
        "rank_scan": False,
        "passed": len(checks),
        "checks": checks,
        "analytic_inputs_not_certified_by_this_script": [
            "The original physical closed form, scalar IMS identity, and nonnegativity of the complementary physical form.",
            "The two-dimensional logarithmic Hardy inequality and its Hilbert-valued extension, proved in the accompanying note.",
            "Measurable frozen-anchor spectral coordinates, Fubini, monotone truncation, and form-core closure.",
            "The actual hard-column energy debit and whole-forest source normalization from the pinned source.",
            "Elementary logarithmic monotonicity, log(4)>1, and log L<=L for L>=1."
        ]
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = certificate()
    data = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(data, encoding="utf-8")
    print(data, end="")
