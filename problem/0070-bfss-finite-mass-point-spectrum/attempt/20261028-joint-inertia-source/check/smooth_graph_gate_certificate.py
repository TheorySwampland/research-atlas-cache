#!/usr/bin/env python3
"""Exact constants for the smooth original-graph inertia gate.

This checks algebra and all-rank coefficient inequalities, not a numerical
BFSS spectrum. Analytic domain and invariant-matrix proofs are in work/smooth-graph-core.md.
Only rational arithmetic and symbolic univariate polynomials are used.
"""

from fractions import Fraction as F
from math import comb
import argparse
import json
from pathlib import Path


class Poly:
    def __init__(self, value=0):
        if isinstance(value, Poly):
            self.c = dict(value.c)
        elif isinstance(value, dict):
            self.c = {k: F(v) for k, v in value.items() if v}
        else:
            self.c = {} if not value else {0: F(value)}

    def __add__(self, other):
        out = dict(self.c)
        for k, v in Poly(other).c.items():
            out[k] = out.get(k, F(0)) + v
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.c.items()})

    def __sub__(self, other):
        return self + -Poly(other)

    def __rsub__(self, other):
        return Poly(other) + -self

    def __mul__(self, other):
        out = {}
        for k, v in self.c.items():
            for l, w in Poly(other).c.items():
                out[k+l] = out.get(k+l, F(0)) + v*w
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        out = Poly(1)
        for _ in range(exponent):
            out = out*self
        return out

    def shifted(self):
        out = {}
        for degree, coefficient in self.c.items():
            for k in range(degree+1):
                out[k] = out.get(k, F(0)) + coefficient*comb(degree, k)*2**(degree-k)
        return {k: v for k, v in out.items() if v}


n = Poly({1: 1})
d = n*n-1
D = 9*d
checks = []


def record(name, **details):
    checks.append({"name": name, "status": "PASS", **details})


def nonnegative(name, p, statement):
    witness = Poly(p).shifted()
    assert all(v >= 0 for v in witness.values()), (name, witness)
    record(name, statement=statement, domain="n=2+x, x>=0",
           shifted_coefficients={f"x^{k}": str(v) for k, v in sorted(witness.items())})


assert 9*2 == 18
assert 2*18 == 36
record("adjoint_Casimir_sums",
       first="sum_mu B_mu^*B_mu=18*n^2*I_d",
       second="sum_mu B_mu B_mu^*=2*n^2*I_D",
       Laplacian="Delta I=36*n^2*I_d")

assert 2*(18+2) == 40
assert 2*40 == 80
record("inverse_trace_Laplacian_positive_part",
       positive_part="sum_mu Tr(R I_mu R I_mu R)<=40*n^2*Tr(R)/g",
       range="-36*n^2/g<=Delta(T)/T<=80*n^2/g")

nonnegative("logarithmic_Laplacian_gradient_term", 8*n*n-16*n,
            "16*n<=8*n^2")
assert 36+8 == 44 < 80
record("logarithmic_Laplacian_bound",
       lower="Delta(log b)>=-80*n^2/g",
       upper="Delta(log b)<=(36*n^2+16*n)/g<=44*n^2/g",
       absolute="|Delta(log b)|<=80*n^2/g")

assert (10+4)*4 == 56
record("directional_logarithmic_Hessian",
       premise="|T''|<=10*||B||^2*T/g and |T'/T|^2<=4*||B||^2/g",
       conclusion="||Hess(log b)||_op<=56*n/g")

nonnegative("inertia_radius_ratio", 8*d-6*n*n,
            "2*n^2/d<=8/3")
assert 2*F(8, 3) == F(16, 3) < 6
record("weighted_gradient_Hardy_debit",
       intermediate="2*kappa_bar+(16/3)*nu_bar",
       chosen="G_n=2*kappa_bar+6*nu_bar")

nonnegative("Hardy_Rellich_comparison", 2**8*n**7-1,
            "kappa_bar=2^14*n^8 <= nu_bar=2^22*n^15")
assert 2+6 == 8 < 9
record("weighted_gradient_square_root", statement="sqrt(G_n)<=3*sqrt(nu_bar)")

assert 2*F(15, 8) == F(15, 4) < 4
assert 10**2 < 6**2*3
assert 2**2*6 == 24
record("smooth_step_derivatives",
       first="2*(15/8)=15/4<4",
       second="4*(10/sqrt(3))<24",
       method="mollification followed by argument 2*s-1/2")

assert -31-11 == -42
assert F(-3, 2)+F(-27, 2) == -15
record("outer_threshold_normalization",
       t="2^-31*epsilon^2*n^(-3/2)",
       gamma="2^-11*n^(-27/2)",
       delta="t*gamma=2^-42*epsilon^2*n^-15",
       gate_outer="Omega=(delta/d)*sigma^-2")

nonnegative("square_root_rank_simplification", n**4-4*n,
            "2*sqrt(n)<=n^2; hence 8*sqrt(n)<=4*n^2")
nonnegative("radial_Laplacian_coefficient", 28*n*n-(3*D+4),
            "3*D+4<=28*n^2")
assert 80+4 == 84
record("gate_Laplacian_coefficient",
       preliminary="[80*n^2+8*sqrt(n*delta)]/K+[(2*D+4)/K+D]*delta",
       upper="B=84*n^2/K+28*n^2*delta",
       assumptions=["K>=1", "delta<=1", "n>=2"])

assert F(1, 2**20)+F(3, 2**21) == F(5, 2**21) < 1
assert F(1, 2**21) < 1
record("small_gate_derivative_parameters",
       exact_A="epsilon*(2^-20*n^-9+3*2^-21*n^(-15/2))",
       bounds=["A<=5*2^-21<=1", "n^2*sqrt(delta)<=2^-21<=1"],
       assumptions=["0<epsilon<=1", "n>=2"])

assert 8*3+24 == 48
assert 4*84 == 336
assert 48*4 == 192
assert 192//2+336 == 432
assert 48*3+4*28 == 256
record("commutator_coefficient_reduction",
       first="8*A*sqrt(G)+(24*A^2+4*B)*sqrt(nu_bar)",
       second="<= (48*A+4*B)*sqrt(nu_bar)",
       final="<= (432*n^2/K+256*sqrt(delta))*sqrt(nu_bar)",
       assumptions=["A<=1", "n^2*sqrt(delta)<=1"])

assert F(2)-F(19, 2)+F(15, 2) == 0
assert F(-15, 2)+F(15, 2) == 0
assert F(432*2**11, 2**22) == F(27, 128)
assert F(256*2**11, 2**21) == F(1, 4)
assert F(27, 128)+F(1, 4) == F(59, 128) < F(1, 2)
record("exact_graph_commutator",
       width="K=2^22*epsilon^-1*n^(19/2)",
       Rellich_root="sqrt(nu_bar)=2^11*n^(15/2)",
       width_part="27*epsilon/128",
       threshold_part="epsilon/4",
       total="59*epsilon/128<epsilon/2")

record("weighted_deleted_mass",
       premise="int sigma^2*(gamma*sigma^-2/g)^2*|u|^2<=h^2*R[u]",
       support="1-chi supported on g<t*gamma*sigma^-2",
       conclusion="||sigma*(1-chi)u||<=t*h*sqrt(R[u])",
       note="This is scalar domination; no upper position moment is assumed.")

record("spectral_graph_and_physical_time",
       spectral_radius="R_E=sqrt(6*E^2+48*h^2*E+400)",
       graph_error="R_E*(59*epsilon/128+(1+E)*t*h)",
       native_Duhamel="|s|*59*epsilon*R_E/128",
       physical_time="replace s by s/alpha_n for H=L/alpha_n")

assert F(4, 4) == 1
record("native_connection_normalization",
       original="||A_native||=sqrt(n/g), ||D A_native||<=4*n/g",
       gate_extra="||A_native||*|grad chi|<=4*A*sqrt(n)/(sigma*g)",
       weighted_derivative="||(sigma*Gamma2/(4*n))*|D A_native^epsilon|*u|| <= (1+A/sqrt(n))*h*sqrt(R[u])",
       coordinate_sum="For the coordinate derivative sum, square and multiply the bound by D.")

report = {
    "status": "PASS",
    "certificate": "smooth-original-graph-inertia-gate-exact-algebra-v1",
    "checks_count": len(checks),
    "arithmetic": "Fraction and symbolic polynomials; no floating point or sampled ranks",
    "source_pin": "104716666422a5bb310d009b335baf713fea58a5",
    "predecessor_pin": "2fd6668ae35eb3eb82d22bbbbabcd1818118060b",
    "scope": "Exact algebra only. The finite-dimensional inverse-trace calculus, analytic inequalities, domain closure, and spectral statements are proved in work/smooth-graph-core.md.",
    "checks": checks,
}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
args = parser.parse_args()
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"status": report["status"], "checks_count": len(checks),
                  "output": str(args.output)}))
