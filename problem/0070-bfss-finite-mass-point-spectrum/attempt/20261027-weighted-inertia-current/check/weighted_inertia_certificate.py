#!/usr/bin/env python3
"""Exact constants and exponents for the weighted full-inertia argument.

This is a rational/algebraic certificate, not a numerical BFSS experiment and
not a substitute for the analytic proofs in weighted-inertia.md and global-current.md.  All
rank-dependent equalities are polynomial identities.  All rank-dependent
inequalities checked here have explicit nonnegative-coefficient witnesses
after N = 3 + u, u >= 0, or an explicitly recorded induction.

Only the Python standard library is used.  No floating-point arithmetic is
used.  The elementary bounds pi < 4, e < 3 and sqrt(2) < 3/2 are inputs; their
consequences for the constants are checked with Fraction arithmetic.
"""

from fractions import Fraction as F
from math import comb
import json


class Poly:
    """Sparse exact polynomials in N and j, for identity certificates."""

    def __init__(self, value=0):
        if isinstance(value, Poly):
            self.c = dict(value.c)
        elif isinstance(value, dict):
            self.c = {m: F(a) for m, a in value.items() if a}
        else:
            self.c = {} if value == 0 else {(0, 0): F(value)}

    def __add__(self, other):
        out = dict(self.c)
        for m, a in Poly(other).c.items():
            out[m] = out.get(m, F(0)) + a
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -a for m, a in self.c.items()})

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

    def coefficients(self):
        return {
            f"N^{a} j^{b}": str(x)
            for (a, b), x in sorted(self.c.items())
        }

    def n_shift(self, minimum=3):
        """Coefficients after N = minimum + u; requires no j dependence."""
        out = {}
        for (a, b), x in self.c.items():
            assert b == 0
            for k in range(a + 1):
                out[k] = out.get(k, F(0)) + x * comb(a, k) * minimum ** (a - k)
        return {k: x for k, x in out.items() if x}


N = Poly({(1, 0): 1})
j = Poly({(0, 1): 1})
checks = []


def record(name, **details):
    checks.append({"name": name, "status": "PASS", **details})


def identity(name, lhs, rhs, statement):
    residual = Poly(lhs) - rhs
    assert not residual.c, (name, residual.coefficients())
    record(name, statement=statement, residual_coefficients={})


def nonnegative(name, polynomial, statement, strict=False):
    witness = Poly(polynomial).n_shift(3)
    assert all(x >= 0 for x in witness.values()), (name, witness)
    if strict:
        assert witness.get(0, F(0)) > 0, (name, witness)
    record(
        name,
        statement=statement,
        domain="N >= 3; u = N - 3 >= 0",
        shifted_coefficients={f"u^{k}": str(x) for k, x in sorted(witness.items())},
    )


# The cut is radius free.  This coefficient identity is the entire combinatorial
# input to the weighted path Poincare inequality; it holds for every 1 <= j < N.
cut_coefficient = (
    j * (N * (N + 1) - j * (j + 1)) / 2
    - (N - j) * j * (j + 1) / 2
)
identity(
    "weighted_path_coefficient",
    cut_coefficient,
    N * j * (N - j) / 2,
    "sum_{a<=j<b}(b-a) = N*j*(N-j)/2",
)
assert F(2) * F(2) == F(4)
record(
    "root_cut_normalization",
    statement="g/N >= (2*eta_A^2/N^2)*2, hence f_all^2 <= N*g/4",
    path_constant="2",
    cut_constant="1/4",
)


# Tail matching is symbolic, including both uniform endpoint bounds.
beta_num = 8 * (N - 1)
beta_den = 9 * N - 8
q_min = 2 * N - 2
identity(
    "tail_matching",
    (4 * beta_den - F(9, 2) * beta_num) * q_min,
    beta_num,
    "(4 - (9/2)*beta_N)*(2*N-2) = beta_N",
)
identity(
    "positive_low_tail_power",
    4 * beta_den - F(9, 2) * beta_num,
    4,
    "4 - (9/2)*beta_N = 4/(9*N-8) > 0",
)
nonnegative("beta_denominator", beta_den, "9*N-8 > 0", strict=True)
nonnegative(
    "beta_lower_endpoint",
    19 * beta_num - 16 * beta_den,
    "beta_N >= 16/19",
)
nonnegative(
    "beta_upper_endpoint",
    8 * beta_den - 9 * beta_num,
    "beta_N < 8/9",
    strict=True,
)
nonnegative(
    "all_nontrivial_profiles_included",
    q_min - N,
    "q_min = 2*N-2 >= N = theta*N^2 for theta=1/N",
    strict=True,
)


# Gamma = 4*eta^2/N.  Coefficients are stored by their exact powers of two.
for name, eta_two, eta_radius, gamma_two, gamma_radius in (
    ("unweighted_gamma", -6, F(-3, 4), -10, F(-3, 2)),
    ("weighted_gamma", -8, F(-3, 2), -14, F(-3)),
):
    assert 2 + 2 * eta_two == gamma_two
    assert 2 * F(-5, 8) - 1 == F(-9, 4)
    assert 2 * eta_radius == gamma_radius
    record(
        name,
        eta_powers={"2": str(eta_two), "N": "-5/8", "rho": str(eta_radius)},
        gamma_powers={"2": str(gamma_two), "N": "-9/4", "rho": str(gamma_radius)},
        identity="Gamma = 4*eta^2/N",
    )
assert F(1, 2**16) * 2**3 < F(1, 2**12)
record(
    "annular_width_comparison",
    statement="(2^-8 * 2^(3/2))^2 < (2^-6)^2",
    left=str(F(1, 2**13)),
    right=str(F(1, 2**12)),
)


# Elementary analytic constants enter only via the three bounds in the header.
assert 1 + 64 * 4 < 2**9
k_square_bound = F(3) * (1 + 32 * F(3, 2)) / 16
assert k_square_bound < 16
base_two_power = 9 + 9 * 2 - 8 * 6
assert base_two_power == -21
assert 5 + 8 * F(-5, 8) == 0
record(
    "profile_base_constant",
    assumptions=["pi < 4", "e < 3", "sqrt(2) < 3/2"],
    net_bound="1+64*pi < 2^9",
    K_squared_upper_bound=str(k_square_bound),
    K_bound="sqrt(e*(1+32*sqrt(2)))/4 < 4",
    total_base_bound="2^-21",
    N_power="5+8*(-5/8)=0",
)
profile_power = 2 + (N - 1) - 21 * q_min
identity(
    "profile_count",
    profile_power,
    43 - 41 * N,
    "4*2^(N-1)*(2^-21)^(2*N-2) = 2^(43-41*N)",
)
assert 8 * F(-3, 2) + 1 + F(9, 2) * 2 == -2
assert 8 * F(-3, 4) + 1 + F(9, 2) == F(-1, 2)
identity(
    "weighted_radius_power",
    -2 * q_min,
    -4 * (N - 1),
    "R^(-2*q_min) = R^(-4*(N-1))",
)
nonnegative(
    "weighted_radius_summability",
    4 * (N - 1) - 2,
    "R^2*R^(-4*(N-1)) <= 1 for R>=1",
    strict=True,
)
nonnegative(
    "weighted_exponential_debit",
    -20 * N - (profile_power + 3),
    "8*2^(43-41*N) <= 2^(-20*N)",
    strict=True,
)
nonnegative(
    "unweighted_exponential_debit",
    -20 * N - (profile_power + 2),
    "4*2^(43-41*N) <= 2^(-20*N)",
    strict=True,
)


# Exact IMS coefficients.  pi^2/(log 2)^2 and h^2 are formal common factors.
annular_ims = F(1, 4)
weighted_energy = F(8)
assert weighted_energy * annular_ims == 2
assert F(2) / (1 - F(1, 2)) == 4
assert F(1, 8) / (1 - F(1, 8)) == F(1, 7)
record(
    "IMS_and_geometric_series",
    annular_gradient_coefficient=str(annular_ims),
    weighted_energy_coefficient=str(weighted_energy),
    weighted_defect="2*pi^2/((log 2)^2*d^2)",
    unweighted_energy_coefficient="4",
    unweighted_defect="pi^2/(7*d^2)",
    geometric_series={"sum 2^-k": "2", "sum 2^(-3*k)": "8/7"},
)


beta_min = F(16, 19)
half = F(1, 2)
assert half / (beta_min - half) == F(19, 13)
assert beta_min / (beta_min - half) == F(32, 13)
assert F(3, 4) / (beta_min - F(3, 4)) == F(57, 7)
record(
    "layer_cake_coefficients",
    beta_min=str(beta_min),
    half_power_excess="19/13",
    half_power_full_bad_weight="32/13",
    three_quarter_power_excess="57/7",
    monotonicity="p/(beta-p) and beta/(beta-p) decrease with beta for beta>p>0",
)


# Physical/native normalization and the two distinct rank powers of the form.
s_n2_n_power = F(-1, 3)
alpha_n_n_power = F(-1, 3)
assert s_n2_n_power + alpha_n_n_power == F(-2, 3)
assert F(32, 13) * 8 * 2 == F(512, 13)
nonnegative(
    "dimension_lower_bound",
    (N**2 - 1) - F(8, 9) * N**2,
    "d_N >= (8/9)*N^2",
)
assert 1 <= 2**20
assert 2**4 <= 2**20
record(
    "polynomial_absorbed_by_exponential",
    statement="N^4 <= 2^(20*N) for every integer N>=1",
    induction_base="1 <= 2^20",
    induction_step="((N+1)/N)^4 <= 16 <= 2^20 for N>=1",
)
assert 2 + F(-1, 3) - 4 == F(-7, 3)
assert -2 + F(-1, 3) == F(-7, 3)
assert F(-7, 3) - 1 == F(-10, 3)
record(
    "physical_curvature_form",
    exact_dilation="s_n^2*alpha_n = 2*n^(-2/3)",
    energy_coefficient="512/13",
    residual_bound="s_n^2*delta_n^w <= (1+(9/8)*c_chi)*n^(-7/3)",
    rank_conservation="sum_{n_a>=m} n_a^(-7/3) <= N*m^(-10/3)",
    singular_weight_definition="monotone truncation; the analytic form bound supplies integrability",
)


# The accepted source floor, including the complete first-order residual.
first_source = F(-13, 4)  # Explicit pinned-source input, not a new residual proof.
soft_budget = F(1) - 3
assert soft_budget == -2
q_power = F(-1, 2)
assert first_source - q_power == F(-11, 4)
assert soft_budget / 2 - q_power == F(-1, 2)
assert max(2 * q_power, 2 * first_source, soft_budget) == -1
assert F(19, 6) + 2 * first_source == F(-10, 3)
record(
    "complete_source_floor_budget",
    hypothesis="Pinned source r_N=O(N^-13/4); tau_a=N^-3, R_{n_a}>=1, sum_a n_a<=N",
    first_residual_exponent=str(first_source),
    soft_budget_exponent=str(soft_budget),
    residual_over_charge_exponent="-11/4",
    sqrt_soft_budget_over_charge_exponent="-1/2",
    hard_energy_exponent="-1",
    inherited_N_19_over_6_r_squared_exponent="-10/3",
    analytic_input="sqrt(E_I) <= q*||eta|| + r_N + C*sqrt(B)",
)


# Relative current exponents for a general rank cutoff m=N^a.
def relative_current_powers(a):
    return F(-1, 2) - F(2, 3) * a, F(3, 2) - F(10, 3) * a


half_rank = relative_current_powers(F(1, 2))
assert half_rank == (F(-5, 6), F(-1, 6))
critical_rank = F(3, 2) / F(10, 3)
assert critical_rank == F(9, 20)
critical_powers = relative_current_powers(critical_rank)
assert critical_powers == (F(-4, 5), F(0))
record(
    "relative_actual_current",
    general_bound="N^(-1/2)*m^(-2/3) + N^(3/2)*m^(-10/3)",
    half_rank_powers=[str(x) for x in half_rank],
    finite_rank_choice="m=max(3,ceil(sqrt(N)))",
    critical_rank_power=str(critical_rank),
    critical_choice="m>=N^(9/20)*ell_N with ell_N -> infinity",
    critical_N_powers=[str(x) for x in critical_powers],
    critical_ell_powers=["-2/3", "-10/3"],
)


# This is an operator norm (inverse square root), not a squared connection form.
assert F(-14, 2) == -7
assert F(-9, 8) == F(-9, 4) / 2
assert 2 + F(-3, 2) == F(1, 2)
record(
    "mechanical_connection_half_power",
    identity="rho^2*Z_n = 2^-7*n^(-9/8)*rho^(1/2)*||K_y||*1_bad",
    assumption="||K_y||=g_n^(-1/2) on g_n>0",
    limitation="No first reciprocal moment or squared connection bound is certified.",
)


print(json.dumps({
    "status": "PASS",
    "certificate": "weighted-full-inertia-exact-algebra-v1",
    "arithmetic": "fractions.Fraction; no floating point; no numerical rank sampling",
    "source_pin": "104716666422a5bb310d009b335baf713fea58a5",
    "predecessor_pin": "4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e",
    "scope": "Exact algebra and constants only; analytic statements are proved in the companion notes.",
    "checks_count": len(checks),
    "checks": checks,
}, indent=2))
