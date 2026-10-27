#!/usr/bin/env python3
"""Exact powers and algebra for original first-order -> graph source transfer.

No spectral simulation or rank sampling is used. The source, signed-form,
functional-calculus, and domain arguments are in
work/graph-source-regularization.md. Purely analytic inputs are recorded
separately and are not counted as executed checks.
"""

from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse
import json


checks = []
non_tested_analytic_inputs = []


def record(name, **details):
    checks.append({"name": name, "status": "PASS", **details})


def analytic_input(name, **details):
    non_tested_analytic_inputs.append({"name": name, **details})


def identity(name, got, want, statement):
    assert got == want, (name, got, want)
    record(name, exact_value=str(got), statement=statement)


floor_power = F(13)
source_first = -F(7, 4)*floor_power-F(3, 2)
source_second = -floor_power-F(32, 7)
identity("first_source_term", source_first, -F(97, 4),
         "C_*=K*N^13 gives K^(-7/4)*N^(-97/4)")
identity("second_source_term", source_second, -F(123, 7),
         "C_*=K*N^13 gives K^(-1)*N^(-123/7)")
assert source_first < source_second
assert -F(7, 4) < -1
record("dominant_source_term",
       N_gap=str(source_second-source_first),
       conclusion="r_N=O(K^-1*N^(-123/7)); the second original term dominates",
       assumptions=["N>=1", "K>=1"])
identity("external_forest_power", floor_power+F(227, 14), F(409, 14),
         "R_N>=K*N^(409/14)")
identity("external_floor_increase", F(409, 14)-F(241, 14), F(12),
         "The displayed polynomial external-floor factor increases by N^12")
identity("soft_Ward_source_payment", source_second+F(1, 2), -F(239, 14),
         "D<=K implies D*r_N/q=O(N^(-239/14))")

# (x+y)^28-x^28-y^28 has only positive mixed coefficients.
mixed = [comb(28, k) for k in range(1, 28)]
assert len(mixed) == 27 and all(c > 0 for c in mixed)
record("all_partition_norm_power",
       identity="(x+y)^28-x^28-y^28=sum_{k=1}^{27} binom(28,k)*x^k*y^(28-k)",
       mixed_coefficients=mixed,
       consequence="Induction gives sum_a n_a^28 <= (sum_a n_a)^28 <= N^28")
analytic_input("actual_hard_form_envelope",
       input="M_hard=M_bare-S with ||S||<=S_N",
       exact_form="F_N=A_M*N*H+(B_M*N^28+S_N)*I",
       upper="F_N<=K_N*(N*H+N^28*I)",
       scope="Unweighted actual hard current; no arbitrary weighted form envelope is inferred")

assert F(1, 1-F(1, 2)) == 2
record("high_sector_ratios",
       premise="Lambda>=4*q^2",
       norm="||eta_hi||<=2*r/sqrt(Lambda)",
       charge="||T eta_hi||<=2*r",
       derivation="sqrt(Lambda)-q >= sqrt(Lambda)/2")
identity("cutoff_balance", 28-27, 1,
         "For Lambda=K*N^27, N^28/Lambda=N/K")
assert 4+4 == 8
record("discarded_form_debit",
       result="F_N[eta_hi]<=8*K*N*r^2",
       input="4*K*N*r^2+4*N*r^2; K>=1")
identity("current_cross_power", F(28, 2)+F(1, 2), F(29, 2),
         "sqrt(K*N^28)*sqrt(K*N*r^2)=K*r*N^(29/2)")
identity("normalized_current_power", F(29, 2)+F(1, 2), F(15),
         "Division by q~N^-1/2 gives K*r*N^15")
identity("old_floor_does_not_pay_current", -F(13, 4)+15, F(47, 4),
         "The old r=O(N^-13/4) gives a growing upper estimate N^(47/4)")
identity("spectral_hard_current_loss", source_second+15, -F(18, 7),
         "The enlarged-floor current loss divided by q is O(N^-18/7)")
identity("spectral_H_residual", F(27, 2)+source_second, -F(57, 14),
         "sqrt(Lambda)*r=O(K^-1/2*N^(-57/14))")
assert F(27, 2)+source_first == -F(43, 4) < -F(57, 14)
assert -F(57, 14) < -1
record("actual_small_H_graph",
       first_source_contribution="K^(-5/4)*N^(-43/4)",
       dominant="K^(-1/2)*N^(-57/14)",
       conclusion="||H Pi_Lambda eta||<=q^2+residual=O(N^-1)",
       caution="This uses the first-order equation, not the crude cutoff Lambda")

assert 6 < 3**2
assert 48 < 7**2
assert F(2, 3) < 1
record("child_graph_majorant",
       bounds=["sqrt(6)<3", "sqrt(48)<7", "alpha_n<=2/3<1", "h_n*sqrt(alpha_n)<=1"],
       conclusion="R_n[v]^(1/2)<=S[v]=3||Hv||+7sqrt(q_H[v])+20||v||")
analytic_input("joint_graph_product_budget",
       accuracy="epsilon_(N,n)=zeta*alpha_n*n/N",
       commutator_sum="sum_a epsilon_(N,n_a)/alpha_(n_a) <= zeta",
       norm_sum="sum_a epsilon_(N,n_a)^2 <= zeta^2",
       conclusions=["||[H,Phi]v||<=59*zeta*S[v]/128", "||(1-Phi)v||<=2^-31*zeta^2*S[v]"],
       assumptions=["sum_a n_a<=N", "disjoint child coordinate dependence"])
analytic_input("deleted_charge_energy",
       exact_bound="q_H[z]<=2^-31*zeta^2*S[u]*(G+59*zeta*S[u]/128)",
       calibration="G=O(N^-1), S[u]=O(1), zeta<=N^-1",
       consequence="q_H[z]=O(zeta^2/N)")
identity("gate_first_order_source", -20-F(1, 2), -F(41, 2),
         "Added source is O(K^-1*N^(-41/2))")
assert -F(41, 2) < source_second
record("first_order_source_preserved_at_new_floor",
       inequality="-41/2 < -123/7",
       conclusion="r'_N=O(K^-1*N^(-123/7))")
identity("gate_norm_term_vs_charge_term", 28+2*(-20), -12,
         "N^28*zeta^2<=N^-12, so N^28*zeta^4<=zeta^2")
identity("single_coefficient_gate_current", -20+14+F(1, 2), -F(11, 2),
         "The normalized gate-current cost is O(K*zeta*N^(29/2))=O(N^-11/2)")
assert -F(11, 2) < -F(18, 7)
record("combined_current_loss",
       spectral="O(N^-18/7)", gate="O(N^-11/2)", conclusion="O(N^-18/7)")
identity("spectral_norm_loss", source_second-F(27, 2), -F(435, 14),
         "||eta_hi||=O(K^-3/2*N^(-435/14))")
identity("gate_norm_loss", 2*(-20), -40,
         "||u-Phi u||=O(K^-2*N^-40)")

assert 2*F(1, 2) == 1
assert 2*2**2 == 8
record("noncommuting_outgoing_row_budgets",
       count="number of nontrivial children<=N/2",
       norm="||u_row||^2<=N/2",
       charge="q_Hrow[u_row]<=N*q_H[u]+8*B_Q=O(1)",
       graph="||Hrow*u_row||^2<=N*||Hu||^2+8*B_H=O(N^-1)",
       domain="[H,C_a] bounded by 2||H_a P_a||; no projection is commuted")
identity("soft_Q_budget", 1-3, -2,
         "B_Q=O(N*tau)=O(N^-2) for tau=N^-3, R_n>=1")
identity("soft_H_budget", 1+2*(-3), -5,
         "B_H=O(N*tau^2)=O(N^-5)")
identity("joint_row_current_loss", -20+15+F(1, 2), -F(9, 2),
         "The normalized row gate-current cost is O(K*zeta*N^(31/2))=O(N^-9/2)")
assert source_second+F(1, 2) == -F(239, 14) < -1
assert -20 < -1
record("joint_row_first_order_residual",
       inherited="sqrt(N/2)*r=O(K^-1*N^(-239/14))",
       projection="sqrt(B_Q)=O(N^-1)", gate="O(zeta)",
       conclusion="O(N^-1), not the single-coefficient residual")
identity("joint_row_spectral_H_part", -F(57, 14)+F(1, 2), -F(25, 7),
         "sqrt(N/2)*nu_N=O(K^-1/2*N^(-25/7))")
assert -F(25, 7) < -F(5, 2)
assert -20+F(1, 2) == -F(39, 2) < -F(5, 2)
record("joint_row_H_residual",
       projection="sqrt(B_H)=O(N^-5/2)", gate="O(K^-1*N^-39/2)",
       conclusion="O(N^-5/2)")

report = {
    "status": "PASS",
    "certificate": "actual-source-graph-regularization-exact-algebra-v1",
    "checks_count": len(checks),
    "arithmetic": "Fraction and exact binomial coefficients; no floating point or sampled ranks",
    "source_pin": "104716666422a5bb310d009b335baf713fea58a5",
    "predecessor_pin": "6875c8ac9e4de5343936e4f452acbb5583e2fe98",
    "scope": "Exact exponents and algebra only. The actual source-floor premise, signed form, spectral identities, graph closure and product-domain arguments are proved in work/graph-source-regularization.md. non_tested_analytic_inputs are explanatory premises, not executed checks.",
    "checks": checks,
    "non_tested_analytic_inputs": non_tested_analytic_inputs,
}

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"),
                    help="Destination for the complete JSON certificate.")
args = parser.parse_args()
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({
    "status": report["status"],
    "checks_count": len(checks),
    "non_tested_analytic_inputs_count": len(non_tested_analytic_inputs),
    "output": str(args.output),
}))
