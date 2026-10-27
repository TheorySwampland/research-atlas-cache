#!/usr/bin/env python3
"""Exact general algebra for work/compatible-graph-range.md.

This certificate checks rational exponents and formal noncommutative
identities. It runs no rank scan, matrix example, or numerical physics test.
The functional-analytic and pinned-source premises are separately listed.
"""

import argparse
from fractions import Fraction as F
import json
from pathlib import Path


checks = []


def equal(name, got, want, statement):
    assert got == want, (name, got, want)
    checks.append({"name": name, "status": "PASS", "exact_value": str(got),
                   "statement": statement})


def compare(name, pairs, statement, assumptions):
    assert all(a <= b for a, b in pairs), (name, pairs)
    checks.append({"name": name, "status": "PASS", "statement": statement,
                   "exact_comparisons": [f"{a} <= {b}" for a, b in pairs],
                   "assumptions": assumptions})


def poly_clean(p):
    return {w: F(c) for w, c in p.items() if c}


def plus(p, q):
    keys = p.keys() | q.keys()
    return poly_clean({w: p.get(w, F(0))+q.get(w, F(0)) for w in keys})


def scale(c, p):
    return poly_clean({w: F(c)*v for w, v in p.items()})


def minus(p, q):
    return plus(p, scale(-1, q))


def times(p, q):
    out = {}
    for w, c in p.items():
        for z, d in q.items():
            out[w+z] = out.get(w+z, F(0))+c*d
    return poly_clean(out)


def mul(*factors):
    out = {(): F(1)}
    for factor in factors:
        out = times(out, factor)
    return out


def sym(name):
    return {(name,): F(1)}


def adjoint(p):
    def star(s):
        return s[:-1] if s.endswith("*") else s+"*"
    return {tuple(star(s) for s in reversed(w)): c for w, c in p.items()}


def normalize(p, rules):
    out = {}
    for word, coefficient in p.items():
        word = tuple(word)
        changed = True
        while changed:
            changed = False
            for left, right in rules:
                for j in range(len(word)-len(left)+1):
                    if word[j:j+len(left)] == left:
                        word = word[:j]+right+word[j+len(left):]
                        changed = True
                        break
                if changed:
                    break
        out[word] = out.get(word, F(0))+coefficient
    return poly_clean(out)


def algebra(name, left, right, statement, rules=()):
    residual = normalize(minus(left, right), rules)
    assert residual == {}, (name, residual)
    checks.append({"name": name, "status": "PASS", "statement": statement,
                   "formal_residual": "0",
                   "relations": [{"left": list(l), "right": list(r)} for l, r in rules]})


# All-form source powers, before any exact-witness specialization.
equal("whole_band_kappa_power", 1+F(77, 4)-F(1, 2), F(79, 4),
      "N*kappa*q_+ contributes N^(79/4)*R^(-3/2).")
equal("whole_band_first_mass_power", 1+F(65, 4), F(69, 4),
      "The first iterated mass term has power N^(69/4).")
equal("whole_band_second_mass_power", 1+F(207, 8), F(215, 8),
      "The diagonal source term has power N^(215/8).")
equal("whole_band_third_mass_power", 1+F(13, 2), F(15, 2),
      "The gate source term has power N^(15/2).")
base = F(227, 14)
equal("kappa_floor_substitution", F(79, 4)-F(3, 2)*base, -F(32, 7),
      "N^(79/4)*R^(-3/2)=C_*^(-3/2)*N^(-32/7).")
equal("first_mass_floor_substitution", F(69, 4)-F(3, 2)*base, -F(99, 14),
      "The first mass term becomes C_*^(-3/2)*N^(-99/14).")
equal("second_mass_floor_substitution", F(215, 8)-F(7, 4)*base, -F(3, 2),
      "The diagonal source becomes C_*^(-7/4)*N^(-3/2).")
equal("third_mass_floor_substitution", F(15, 2)-base, -F(61, 7),
      "The gate source becomes C_*^-1*N^(-61/7).")
compare("absorption_into_complete_source",
        [(-F(99, 14), -F(32, 7)), (-F(61, 7), -F(32, 7)),
         (-F(3, 2), F(-1))],
        "The four all-form terms imply the original two-term bound on the whole band.",
        ["N>=1", "C_*>=1"])
equal("natural_floor_power", 2+base, F(255, 14),
      "The natural-window external floor is at least G*N^(255/14).")
equal("natural_source_first_term", -F(7, 4)*2-F(3, 2), F(-5),
      "The first source contribution is G^(-7/4)*N^-5.")
equal("natural_source_second_term", -2-F(32, 7), -F(46, 7),
      "The second source contribution is G^-1*N^(-46/7).")
compare("natural_source_uniform_upper",
        [(-F(46, 7), F(-5)), (-F(7, 4), F(-1))],
        "The sum is O(G^-1*N^-5), with no uniform dominance claim between its two terms.",
        ["N>=1", "G>=1"])

# Operator-tail and gate powers, valid without a right point-multiplet eigenvector.
equal("spectral_ratio_constant", F(2)/(2-1), F(2),
      "sqrt(Lambda)=2*q_+ gives ||TW||<=2r and ||W||<=r/q_+.")
equal("high_tail_norm_power", -5+F(1, 2), -F(9, 2),
      "The band-operator high tail is O(G^-1*N^(-9/2)).")
equal("high_tail_squared_Gram_loss", 2*(-5+F(1, 2)), F(-9),
      "Orthogonal high-tail Gram loss is O(G^-2*N^-9).")
equal("gate_mass_power", 2*(-6), F(-12),
      "The graph gate has norm error O(G^-2*N^-12).")
equal("gate_charge_power", F(-12-1, 2), -F(13, 2),
      "sqrt(a_Y*b_Y)=O(G^-1*N^(-13/2)).")
equal("gate_right_charge_power", -12-F(1, 2), -F(25, 2),
      "q_+*a_Y=O(G^-2*N^(-25/2)).")
compare("charge_intertwiner_is_source_order",
        [(-F(13, 2), F(-5)), (-F(25, 2), F(-5)), (F(-2), F(-1))],
        "The gate terms preserve e_Z=O(G^-1*N^-5).",
        ["N>=1", "G>=1"])
equal("Hamiltonian_intertwiner_power", -5-F(1, 2), -F(11, 2),
      "The regularized Hamiltonian error is O(G^-1*N^(-11/2)).")
compare("Hamiltonian_gate_is_smaller", [(F(-6), -F(11, 2))],
        "The Hamiltonian gate commutator is smaller than the spectrally regularized source.",
        ["N>=1", "G>=1"])
equal("mass_scaled_dynamics_power", -F(11, 2)+1, -F(9, 2),
      "Multiplication of the generator by 2N gives error O(G^-1*N^(-9/2)).")
equal("capture_leading_power", F(11, 2)-F(255, 14), -F(89, 7),
      "The inherited whole-band capture is O(G^-1*N^(-89/7)).")
compare("gate_Gram_loss_below_tail", [(F(-12), F(-9))],
        "The two remaining Gram orders are G^-1*N^(-89/7) and G^-2*N^-9.",
        ["N>=1"])

# Exact algebra with all operator order retained.
I = {(): F(1)}
T, Q, Z, Zs = sym("T"), sym("Q"), sym("Z"), sym("Z*")
E = minus(mul(T, Z), mul(Z, Q))
Es = minus(mul(Zs, T), mul(Q, Zs))
A = mul(Zs, Z)
algebra("Gram_charge_commutator",
        minus(mul(A, Q), mul(Q, A)),
        minus(mul(Es, Z), mul(Zs, E)),
        "[Z*Z,Q]=E*Z-Z*E when E=TZ-ZQ, T*=T, Q*=Q.")

Pi, Fop = sym("Pi"), sym("F")
Rop = minus(mul(T, Fop), mul(Fop, Q))
algebra("low_window_Hamiltonian_intertwiner",
        minus(mul(T, T, Pi, Fop), mul(Pi, Fop, Q, Q)),
        plus(mul(T, Pi, Rop), mul(Pi, Rop, Q)),
        "H Pi F-Pi F Q^2=T Pi R+Pi R Q, only commuting T with its own Pi.",
        rules=((('T', 'Pi'), ('Pi', 'T')),))

Bnorm = sym("Bnorm")
algebra("polar_forward_error",
        minus(mul(T, Z, Bnorm), mul(Z, Bnorm, Q)),
        minus(mul(E, Bnorm), mul(Z, minus(mul(Bnorm, Q), mul(Q, Bnorm)))),
        "T Z B-Z B Q=E B-Z[B,Q], with B=A_Z^-1/2.")

H, K, U, Us = sym("H"), sym("K"), sym("U"), sym("U*")
Dop = minus(mul(H, U), mul(U, K))
Ds = minus(mul(Us, H), mul(K, Us))
Pgood = mul(U, Us)
algebra("projection_Hamiltonian_commutator",
        minus(mul(H, Pgood), mul(Pgood, H)),
        minus(mul(Dop, Us), mul(U, Ds)),
        "[H,UU*]=D U*-U D*, with D=HU-UK and K*=K.")
algebra("projection_idempotence", mul(Pgood, Pgood), Pgood,
        "The isometry identity U*U=I makes UU* an orthogonal projection.",
        rules=((('U*', 'U'), ()),))
algebra("projection_self_adjointness", adjoint(Pgood), Pgood,
        "(UU*)*=UU*.")
S = sym("S")
algebra("projection_vs_actual_graph_Gram",
        minus(Pgood, mul(U, S, S, Us)),
        mul(U, minus(I, mul(S, S)), Us),
        "P-ZZ*=U(I-A_Z)U* when Z=U A_Z^(1/2).")
Fs = sym("F*")
algebra("original_weighted_Gram_defect_identity",
        mul(minus(I, mul(Fop, Fs)), Fop),
        mul(Fop, minus(I, mul(Fs, Fop))),
        "(I-FF*)F=F(I-F*F), before inserting the proved radius weights.")
G, Phi = sym("G"), sym("Phi")
L = minus(I, G)
Bord = mul(Phi, Pi)
algebra("ordered_compatibility_remainder",
        mul(L, Bord),
        plus(mul(Bord, L), minus(mul(L, Bord), mul(Bord, L))),
        "(I-G)Phi Pi=Phi Pi(I-G)+[I-G,Phi Pi].")

compare("polar_commutator_factor", [(F(18), F(25))],
        "At a>=1/2, a^-1/2+a^-3/2<=3sqrt(2)<5, since (3sqrt(2))^2=18<25.",
        ["a>=1/2", "||Z||<=1"])
equal("polar_current_capture_power", -F(89, 7)+F(1, 2), -F(171, 14),
      "The soft current debit G*delta_F/q is O(N^(-171/14)).")
equal("polar_current_tail_power", -9+F(1, 2), -F(17, 2),
      "The tail contribution is O(G^-1*N^(-17/2)).")
compare("polar_current_below_prior_transfer",
        [(-F(171, 14), F(-4)), (-F(17, 2), F(-4))],
        "Polar correction is smaller than the already paid N^-4 relative hard-current transfer.",
        ["N>=1", "G>=1"])
equal("weighted_source_floor_gain", F(5, 2)-1, F(3, 2),
      "A five-halves source pays one radius power with R^-3/2; the connection endpoint retains no such factor.")

non_tested_analytic_inputs = [
    {"name": "original_all_form_intertwiner_and_capture",
     "sources": ["source@104716666422a5bb310d009b335baf713fea58a5/work/forest-physical-current.md (22)-(24)",
                 "source@104716666422a5bb310d009b335baf713fea58a5/work/adaptive-forest-frame.md (15)"],
     "scope": "These are whole-form operator premises, not extrapolations from one exact multiplet."},
    {"name": "native_graph_gate_and_current_envelope",
     "source": "cache@8ba49a5d7cd510a2ccc0739afe1548b2253598a6/work/natural-mass-window-source.md",
     "scope": "The original graph domain and unweighted signed hard-current envelope are retained."},
    {"name": "functional_calculus_and_domains",
     "scope": "Strong spectral commutation, the inverse-square-root resolvent integral, adjoint graph closure, and Duhamel are analytic arguments in the proof."},
    {"name": "original_weighted_source_and_reconstruction",
     "source": "source@104716666422a5bb310d009b335baf713fea58a5/work/recursive-eigenstate-source.md",
     "scope": "The weighted canonical residual still has the critical connection term; no weighted bound for the new sharp spectral filter or Gram inverse is asserted."},
    {"name": "prior_polar_scope",
     "source": "source@104716666422a5bb310d009b335baf713fea58a5/work/stopped-canonical-range-variation.md",
     "scope": "Polar algebra is prior input; the new result concerns the full physical-root mass band, joint graph support, and quantitative canonical dynamics."}
]

result = {"status": "PASS", "scope": "work/compatible-graph-range.md",
          "checks_count": len(checks), "checks": checks,
          "non_tested_analytic_inputs_count": len(non_tested_analytic_inputs),
          "non_tested_analytic_inputs": non_tested_analytic_inputs,
          "rank_scans": False, "matrix_examples": False, "numeric_physics": False}

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path)
args = parser.parse_args()
if args.output is not None:
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
print(json.dumps({"status": result["status"], "checks_count": len(checks),
                  "non_tested_analytic_inputs_count": len(non_tested_analytic_inputs),
                  "output": str(args.output) if args.output is not None else None}))
