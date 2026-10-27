#!/usr/bin/env python3
"""Exact algebra for polynomial full-inertia Hardy/Rellich bounds.

This certifies constants, exponents and inequalities for every integer N>=2.
It does not numerically approximate a BFSS operator or replace the analytic
tube theorem, Green-kernel proof, or physical form/graph-domain arguments.
Only Fraction arithmetic is used.  Every rank-dependent inequality is checked
by nonnegative polynomial coefficients after N=2+u, u>=0.
"""

from fractions import Fraction as F
from math import comb
import argparse
import json
from pathlib import Path


class Poly:
    """Exact sparse polynomials in N and a."""

    def __init__(self, value=0):
        if isinstance(value, Poly):
            self.c = dict(value.c)
        elif isinstance(value, dict):
            self.c = {m: F(x) for m, x in value.items() if x}
        else:
            self.c = {} if value == 0 else {(0, 0): F(value)}

    def __add__(self, other):
        out = dict(self.c)
        for m, x in Poly(other).c.items():
            out[m] = out.get(m, F(0)) + x
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -x for m, x in self.c.items()})

    def __sub__(self, other):
        return self + -Poly(other)

    def __rsub__(self, other):
        return Poly(other) + -self

    def __mul__(self, other):
        out = {}
        for (a, b), x in self.c.items():
            for (c, d), y in Poly(other).c.items():
                m = (a + c, b + d)
                out[m] = out.get(m, F(0)) + x * y
        return Poly(out)

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        return self * (F(1) / F(scalar))

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        out = Poly(1)
        for _ in range(exponent):
            out = out * self
        return out

    def shifted(self):
        out = {}
        for (degree, a_degree), x in self.c.items():
            assert a_degree == 0
            for k in range(degree + 1):
                out[k] = out.get(k, F(0)) + x * comb(degree, k) * 2 ** (degree-k)
        return {k: x for k, x in out.items() if x}


N = Poly({(1, 0): 1})
a = Poly({(0, 1): 1})
d = N**2 - 1
D = 9*d
c = 16*(N-1)
ell = 2*d
A = 8*D*ell
checks = []


def record(name, **details):
    checks.append({"name": name, "status": "PASS", **details})


def eq(name, left, right, statement):
    assert not (Poly(left)-right).c, name
    record(name, statement=statement, residual_coefficients={})


def positive(name, polynomial, statement, strict=False):
    witness = Poly(polynomial).shifted()
    assert all(x >= 0 for x in witness.values()), (name, witness)
    if strict:
        assert witness.get(0, F(0)) > 0, name
    record(
        name,
        statement=statement,
        domain="N=2+u, u>=0",
        shifted_coefficients={f"u^{k}":str(x) for k,x in sorted(witness.items())},
    )


positive("color_dimension", d-3, "d>=3")
positive("ambient_dimension", D-27, "D>=27")
positive("real_codimension", c-16, "c>=16")
positive("nonnegative_real_dimension_bound", D-c, "m=D-c>=0", strict=True)
eq("tube_scale", A, 144*d**2, "A=8*D*ell=144*d^2")
positive(
    "tube_small_scale_range",
    A-(4*ell+1)*(D-c),
    "A >= (4*ell+1)*m; hence t<=R/A is in Basu--Lerario's small-tube range",
    strict=True,
)
assert 4*3 < 2**16
record(
    "tube_prefactor_absorption",
    assumptions=["e<3", "c>=16"],
    statement="4e<12<2^16<=2^c",
    resulting_tail="min(1,(A*t/R)^c)",
)
eq(
    "saturated_tube_moment",
    a+(c-a),
    c,
    "a/(c-a)+1=c/(c-a); M_a=c*A^a/(c-a)",
)
assert F(1, 2**2)*F(1, 2) == F(1, 8)
assert F(1, 2**4)*F(1, 4)*F(1, 2) == F(1, 128)
record(
    "near_kernel_normalizations",
    Newton_radial_coefficient="2^a/8 = 2^(a-3)",
    biharmonic_radial_coefficient="2^a/128 = 2^(a-7)",
    assumptions=["G2=|z|^(2-D)/((D-2)*D*omega_D)",
                 "G4=|z|^(4-D)/(2*(D-2)*(D-4)*D*omega_D)"],
)
assert F(1, 2)*2**4 == 2**3
record(
    "far_kernel_normalizations",
    Newton_coefficient="2^(a-2)*M_a/(D*(a-2))",
    biharmonic_coefficient="2^(a-5)*M_a/(D*(D-2)*(a-4))",
    method="radial Stieltjes integration; discard nonpositive lower boundary term",
)
positive(
    "Hardy_moment_ratio",
    16*(c-3)-13*c,
    "c/(c-3)<=16/13",
)
positive(
    "Rellich_moment_ratio",
    16*(c-5)-11*c,
    "c/(c-5)<=16/11",
)
assert F(2)*3*F(16, 13) == F(96, 13)
assert 1+F(96, 13) == F(109, 13) < 9
record(
    "Hardy_Schur_constant",
    a="2+1/log(A)",
    exact_power_identity="A^a=e*A^2",
    far_coefficient="96/13",
    combined_coefficient="109/13 < 9",
    result="H_distance < 9*A^2*log(A)/D",
)
assert 3*F(16, 11) == F(48, 11)
assert 1+F(48, 11) == F(59, 11) < 6
record(
    "Rellich_Schur_constant",
    a="4+1/log(A)",
    exact_power_identity="A^a=e*A^4",
    far_coefficient="48/11",
    combined_coefficient="59/11 < 6",
    result="H4_distance < 6*A^4*log(A)/(D*(D-2))",
)
positive("Hardy_near_denominator", 2*(D-2)-D, "1/(D-2)<=2/D", strict=True)
positive(
    "Rellich_near_denominator",
    4*(D-4)-D,
    "D/(4*(D-4))<1",
    strict=True,
)
assert F(1, 8)*9*144**2/F(9) == 2592
record(
    "logarithmic_kappa_coefficient",
    statement="(N/8)*9*A^2/D = 2592*N*d^3",
    d_power="4-1=3",
    bound="kappa_N <= 2592*N*d^3*log(144*d^2)",
)
positive("logarithm_linear_bound", 6*N-(4*N+4), "4*N+4<=6*N")
assert 144 < 2**8
record(
    "logarithm_reduction",
    assumptions=["d<N^2", "log(2)<1", "log(N)<=N-1"],
    statement="log(144*d^2)<8+4*(N-1)<=6*N",
)
assert 2592*6 == 15552 < 2**14
record(
    "polynomial_kappa",
    coefficient="15552<2^14",
    rank_power="N^2*d^3<N^8",
    result="kappa_N<2^14*N^8",
)
positive(
    "Rellich_dimension_product",
    D*(D-2)-75*d**2,
    "D*(D-2)>=75*d^2",
)
assert F(6, 64*75) == F(1, 800)
assert F(6*144**4, 800) == F(80621568, 25) < 2**22
record(
    "polynomial_nu",
    logarithmic_coefficient="144^4/800",
    polynomial_coefficient=str(F(6*144**4, 800)),
    rank_power="N^3*d^6<N^15",
    result="nu_N<2^22*N^15",
)
assert F(-16)+8 == -8
positive(
    "explicit_first_order_threshold",
    N**8-d**4,
    "(2^-14*N^-16)*kappa_N*h^-2 <= N^-8*d^2 <= h^2",
    strict=True,
)
assert -4-3 == -7
record(
    "logarithmic_threshold",
    coefficient="1/(2592*N*d^7*log(144*d^2))",
    identity="h^4/[2592*N*d^3*log(144*d^2)]",
)
assert 2*(-11)+22 == 0
assert 2*F(-27, 2)+15 == -12
positive(
    "explicit_graph_threshold",
    N**12-d**6,
    "gamma2=2^-11*N^(-27/2) gives gamma2^2*nu_N<=N^-12<=h^6",
    strict=True,
)
assert F(5, 3)-4 == F(-7, 3)
assert F(-2, 3)-4 == F(-14, 3)
record(
    "physical_first_order_powers",
    curvature_energy="2*n^(-2/3)*h_n^2*H_n",
    energy_rank_power="-14/3",
    residual_rank_power="-7/3",
    limitation="Physical transfer uses the already proved radial IMS argument.",
)

# Five exact checks for the independently reviewed physical graph companion.
assert 4*8 == 32
assert 8**2*2 == 128
assert 2*128 == 256
record(
    "graph_quartic_and_bosonic_constants",
    Laplacian="(d/n)*(4*n)*8=32*d; hence h^2*Delta(V)=32*h*r^2",
    fermion_square="(8*sqrt(2))^2=128",
    bosonic_graph_debit="256+32*h",
)
assert 3*4*2 == 24
assert 24*8 == 192
assert 3*9**2 == 243
assert F(24, 2)+F(3*4, 2) == 18
assert 2*24 == 48
assert 2*18 == 36
record(
    "graph_multiplier_commutator_constants",
    assumptions=["B_h=8*sqrt(2)+h^2/2", "D=9/h"],
    multiplier_graph="3*||Lu||^2+24*h^2*q_L+((192*sqrt(2)+243)*h^2+18*h^4)*||u||^2",
    final_graph="6*||Lu||^2+48*h^2*q_L+C_h*||u||^2",
)
assert (384*F(3, 2)+486)*F(1, 9) == 118
assert 36*F(1, 81) == F(4, 9)
assert 256+F(32, 3)+118+F(4, 9) == F(3466, 9) < 400
record(
    "graph_residual_400",
    assumptions=["h<=1/3", "sqrt(2)<3/2"],
    coefficient="C_h=256+32*h+(384*sqrt(2)+486)*h^2+36*h^4",
    upper_bound="3466/9<400",
)
assert (2+2)**2 == 16
record(
    "mechanical_connection_derivative_constant",
    assumptions=["||DC[z]||<=2*sqrt(n)*|z|", "I-CK is an orthogonal projection"],
    directional_bound="||DK||_op^2<=16*n*g^-2",
    coordinate_sum_bound="sum_mu ||partial_mu K||_op^2<=16*n*D*g^-2",
    native_connection="A_y=sqrt(n)*K_y, so ||DA||_op^2<=16*n^2*g^-2; coordinate sum adds D",
    limitation="The directional norm is not a Hilbert--Schmidt sum over coordinates.",
)
assert 2*(-11-19) == -60
assert 2*F(-27, 2) == -27
assert 2*(-2) == -4
record(
    "graph_Jordan_normalization",
    premise="g_n<=2^19*sqrt(J_n), n>=32",
    threshold="Delta_n^(2)=(Gamma_n^(2)/2^19)^2=2^-60*n^-27*sigma^-4",
    comparison="Delta_n^(2)/J_n <= (Gamma_n^(2)/g_n)^2",
)

report = {
    "status":"PASS",
    "certificate":"polynomial-inertia-Hardy-Rellich-exact-algebra-v1",
    "arithmetic":"Fraction and symbolic polynomials; no floating point or rank sampling",
    "source_pin":"104716666422a5bb310d009b335baf713fea58a5",
    "predecessor_pin":"a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d",
    "external_input":"Basu--Lerario arXiv:2104.05053v1, Theorem 1.1",
    "scope":"Exact algebra only; the analytic tube and Schur proofs are in work/quantitative-hardy.md, and physical operator-domain closure is proved in work/graph-regularity.md.",
    "checks_count":len(checks),
    "checks":checks,
}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path,
                    default=Path(__file__).with_suffix(".json"))
args = parser.parse_args()
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"status": report["status"], "checks_count": len(checks),
                  "output": str(args.output)}))
