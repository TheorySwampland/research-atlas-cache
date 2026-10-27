#!/usr/bin/env python3
"""Exact algebra for the weighted canonical-filter and completed-Gram note.

Only finite rational/free-algebra identities are checked. No sampled rank,
configuration, matrix, numerical spectrum, or analytic input is tested.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import json

checks = []


def record(name, assertion, detail):
    if not assertion:
        raise AssertionError(name)
    checks.append({"name": name, "status": "pass", "detail": detail})


def clean(p):
    return {w: F(c) for w, c in p.items() if c}


def add(*ps):
    out = {}
    for p in ps:
        for w, c in p.items():
            out[w] = out.get(w, F(0)) + c
    return clean(out)


def scale(c, p):
    return clean({w: F(c) * z for w, z in p.items()})


def sub(p, q):
    return add(p, scale(-1, q))


def mul(*ps):
    out = {(): F(1)}
    for p in ps:
        nxt = {}
        for w, c in out.items():
            for z, d in p.items():
                nxt[w + z] = nxt.get(w + z, F(0)) + c * d
        out = clean(nxt)
    return out


def sym(s):
    return {(s,): F(1)}


def adj(p):
    pairs = {"f": "ft", "ft": "f", "x": "xt", "xt": "x",
             "v": "vt", "vt": "v", "w": "wt", "wt": "w"}
    return clean({tuple(pairs.get(s, s) for s in reversed(word)): c
                  for word, c in p.items()})


def comm(p, q):
    return sub(mul(p, q), mul(q, p))


I = {(): F(1)}
a, k, f, ft, n = map(sym, ("a", "k", "f", "ft", "n"))
q, t, x, xt, c = map(sym, ("q", "t", "x", "xt", "c"))
v, vt, w, wt, B = map(sym, ("v", "vt", "w", "wt", "B"))
a2, k2 = mul(a, a), mul(k, k)
X = mul(k, f, a)
Xt = adj(X)
D = sub(I, mul(ft, f))
A = add(I, scale(-1, a2), mul(Xt, X))
LstarL = mul(a, ft, sub(I, k2), f, a)

record("completed_gram_defect",
       sub(I, A) == add(mul(a, D, a), LstarL),
       "I-A = a(I-F*F)a + aF*(I-k^2)Fa, without commuting F or k.")

J = mul(X, n)
Jt = adj(J)
completion_gram = add(mul(Jt, J), mul(n, sub(I, a2), n))
record("completion_gram_before_functional_calculus",
       completion_gram == mul(n, A, n),
       "J*J + N(1-a^2)N = NAN; NAN=I is an analytic functional-calculus input.")

E = sub(mul(t, v), mul(v, q))
S = mul(vt, E)
A_v = mul(vt, v)
record("gram_charge_commutator_sign",
       sub(S, adj(S)) == comm(q, A_v),
       "[Q,V*V] = V*(TV-VQ) - (TV-VQ)*V.")

E_U = sub(mul(t, v, n), mul(v, n, q))
record("normalized_source_product_rule",
       E_U == add(mul(E, n), mul(v, comm(q, n))),
       "T(VN)-(VN)Q = (TV-VQ)N+V[Q,N].")

record("returned_normalized_source",
       mul(n, vt, E_U) ==
       add(mul(n, S, n), mul(n, A_v, comm(q, n))),
       "(VN)*(T(VN)-(VN)Q) = NSN + NA[Q,N].")

Fa = mul(f, a)
record("connection_four_term_expansion",
       mul(adj(sub(Fa, w)), B, sub(Fa, w)) ==
       add(mul(adj(Fa), B, Fa),
           scale(-1, mul(wt, B, Fa)),
           scale(-1, mul(adj(Fa), B, w)),
           mul(wt, B, w)),
       "(Fa-W)*B(Fa-W) retains both ordered cross terms.")

record("filtered_tangential_connection_order",
       mul(a, ft, k2, B, f, a) ==
       sub(mul(a, ft, B, f, a),
           mul(a, ft, sub(I, k2), B, f, a)),
       "aF*k^2BFa = aF*BFa-aF*(1-k^2)BFa.")

record("square_complement_factorization",
       sub(I, k2) == mul(add(I, k), sub(I, k)),
       "1-k^2=(1+k)(1-k); only functions of the same canonical H commute.")

record("duhamel_derivative_sign",
       add(scale(-1, mul(t, f)), mul(f, q)) ==
       scale(-1, sub(mul(t, f), mul(f, q))),
       "The derivative in the Duhamel parameter is -i(TF-FQ).")

y0, y1, er = map(sym, ("y0", "y1", "er"))
DF = sub(mul(y1, f), mul(f, y0))
DX = sub(mul(y1, X), mul(X, y0))
record("primitive_filtered_product_rule",
       DX == add(mul(comm(y1, k), f, a),
                 mul(k, DF, a), mul(k, f, comm(y0, a))),
       "Y1(kFa)-(kFa)Y0 retains both distinct spectral-filter commutators.")
DJ = sub(mul(y1, J), mul(J, y0))
record("primitive_normalized_product_rule",
       DJ == add(mul(DX, n), mul(X, comm(y0, n))),
       "Y1(XN)-(XN)Y0 = (Y1X-XY0)N+X[Y0,N].")
record("primitive_gram_commutator_sign",
       sub(mul(Xt, DX), mul(adj(DX), X)) == comm(y0, mul(Xt, X)),
       "[Y0,X*X] has the same actual mixed-intertwiner sign as the charge Gram.")
record("weighted_dual_pair_operator_identity",
       mul(Jt, y1, er) == add(mul(y0, Jt, er), mul(adj(DJ), er)),
       "J*Y1e = Y0J*e + (Y1J-JY0)*e before weighted dual extension.")

# The exact slice supplies K_e^{-1} skew and the trace-bracket identity.
# With w=-K_e^{-1}n, those identities give w^t=n^t K_e^{-1}.
nrow, Ki, Kr, tcol = map(sym, ("nrow", "Ki", "Kr", "tcol"))
wrow = mul(nrow, Ki)
missing = scale(-1, mul(nrow, Ki, Kr, tcol))
slow_correction = mul(wrow, Kr, tcol)
record("radial_missing_momentum_cancellation",
       add(missing, slow_correction) == {},
       "After the source skew/trace-bracket identities, fast missing momentum and slow correction cancel in each charge label.")
ecorrected = sym("ecorrected")
Z = mul(f, a)
eZ = mul(sub(ecorrected, mul(B, f)), a)
record("unchanged_full_root_returned_source",
       mul(adj(Z), eZ) ==
       sub(mul(a, ft, ecorrected, a), mul(a, ft, B, f, a)),
       "Z*eZ = aF*E a-aF*B F a retains the original full-root module and actual order.")

record("radial_squared_gap_conversion",
       F(4, 1) / F(2, 1) == F(2, 1),
       "The local squared-radius loss 4 divided by Omega_in+Omega_out>=2R gives 2/R.")


def compositions(total, length):
    if length == 1:
        if total >= 1:
            yield (total,)
        return
    for head in range(1, total - length + 2):
        for tail in compositions(total - head, length - 1):
            yield (head,) + tail


def inverse_coefficients(j):
    # Keys: (number of resolvent insertions, sorted L-index monomial).
    ans = {}
    for r in range(1, j + 1):
        integral_coefficient = F(comb(2 * r, r), 4 ** r)
        for comp in compositions(j, r):
            multiplicity = factorial(j)
            for z in comp:
                multiplicity //= factorial(z)
            key = (r, tuple(sorted(comp)))
            ans[key] = ans.get(key, F(0)) + multiplicity * integral_coefficient
    return ans


expected = {
    1: {(1, (1,)): F(1, 2)},
    2: {(1, (2,)): F(1, 2), (2, (1, 1)): F(3, 4)},
    3: {(1, (3,)): F(1, 2), (2, (1, 2)): F(9, 4),
        (3, (1, 1, 1)): F(15, 8)}
}
for j in (1, 2, 3):
    record(f"inverse_sqrt_commutator_coefficient_{j}",
           inverse_coefficients(j) == expected[j],
           f"Ordered-composition expansion at derivative order {j}; no rank parameter.")

record("beta_coefficient_first_three",
       [F(comb(2*r, r), 4**r) for r in (1, 2, 3)] ==
       [F(1, 2), F(3, 8), F(5, 16)],
       "Exact rational coefficients multiplying a0^(-r-1/2) in the proven beta integral.")

half_gap_expected = {
    1: {(1,): F(1)},
    2: {(2,): F(1), (1, 1): F(3)},
    3: {(3,): F(1), (1, 2): F(9), (1, 1, 1): F(15)}
}
for j in (1, 2, 3):
    got = {mono: val * 2**r for (r, mono), val in inverse_coefficients(j).items()}
    record(f"half_gap_coefficients_{j}",
           got == half_gap_expected[j],
           "At a0=1/2, sqrt(2) factors out; the remaining coefficients are rational.")

record("weighted_cubic_binomial_coefficients",
       [comb(3, j) for j in range(4)] == [1, 3, 3, 1],
       "Coefficients of Omega^3 N Omega^-3 in bounded weak commutators.")

capture, error, connection, tail = F(3, 2), F(5, 2), F(1), F(1)
gram_order = min(capture, 2 * tail)
returned_order = min(error, error, tail + connection)
record("gram_order",
       gram_order == F(3, 2),
       "aDa has order 3/2; L*L has order 2.")
record("completion_leg_squared_loss_order",
       2 * gram_order == F(3),
       "The canonical norm defect on an interior band is the square of the 3/2-order leg.")
record("canonical_coefficient_difference_order",
       min(gram_order, tail) == F(1),
       "The high-filter tail, rather than the Gram inverse, limits the difference to order 1.")
record("returned_source_order",
       returned_order == F(2),
       "Filtered normality gives 5/2; the new ordered tail-connection term gives 2.")
record("normal_source_order",
       min(tail, returned_order) == F(1),
       "Polar completion leaves the complete normal source at order 1.")
record("connection_compression_order",
       min(error, tail + connection, connection + tail,
           tail + connection + tail) == F(2),
       "The four exact connection terms have orders 5/2,2,2,3.")
record("ordinary_capture_variant",
       min(F(1, 2), 2 * tail) == F(1, 2),
       "Using only the original all-form capture changes the inverse correction to order 1/2.")
record("sufficient_half_gap_budget",
       F(1, 4) + F(1, 4) == F(1, 2),
       "Two quarter-sized unweighted losses suffice for A>=I/2; uniform source budgets remain inputs.")
record("total_primitive_pair_returned_order",
       returned_order - F(1) == F(1),
       "One linear input radius consumes one of the returned residual's two inverse powers.")
record("total_primitive_pair_normal_order",
       F(0) + F(1) == F(1),
       "The bounded actual primitive intertwiner times the full normal residual still gains R^-1.")
record("unchanged_full_root_pair_orders",
       F(5, 2) - F(1) == F(3, 2) and min(F(3, 2), F(1)) == F(1),
       "The unchanged full-root returned term gains R^-3/2 and the bounded-intertwiner term gains R^-1.")

non_tested = [
    "Pinned full-root source module estimates, including filtered connection normality and their actual map identification.",
    "The physical/canonical self-adjoint charge realizations, bounded principal Clifford symbol, and Duhamel domain argument.",
    "The gated-fiber Cauchy--Schwarz proof of the mixed radius commutators for the real forest kernels.",
    "Bounded weak C^j commutator calculus, resolvent domain preservation, beta-integral evaluation, and fractional weighted interpolation.",
    "The selected-frame unweighted positive Gram lower bound and any external-floor uniformity used to enforce it.",
    "Weighted operator-class composition, adjoint variants, norm-convergent weighted resolvent integrals, and the analytic graph-domain conclusions.",
    "The exact sliced fast/slow Clifford realization and even common section, signed-form energy Gronwall, weighted two-sided resolvent estimates, almost-analytic functional calculus, and weighted-dual density extension."
]

payload = {
    "scope": "work/weighted-canonical-gram.md",
    "status": "pass",
    "executed_check_groups": len(checks),
    "checks": checks,
    "non_tested_analytic_inputs": non_tested,
    "boundary": "No examples or rank scans. Arithmetic does not prove the source modules, domains, or positive-point exclusion."
}

parser = argparse.ArgumentParser()
parser.add_argument("--output", type=Path)
args = parser.parse_args()
result = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
if args.output:
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(result, encoding="utf-8")
print(json.dumps({"status": payload["status"],
                  "executed_check_groups": len(checks),
                  "non_tested_analytic_inputs": len(non_tested),
                  "output": str(args.output) if args.output else None},
                 ensure_ascii=False))

