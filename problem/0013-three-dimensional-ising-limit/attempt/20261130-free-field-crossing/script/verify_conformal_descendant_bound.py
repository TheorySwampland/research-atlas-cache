"""Exact checks for the conformal-algebra defect bound.

Run: uv run --no-project python script/verify_conformal_descendant_bound.py
Requires SymPy and the Python standard library; no numerical SDP solver.
"""
import json
import sympy as sp

E = sp.symbols("E", nonnegative=True)
S = lambda x: 2*x**2 + 4*x + sp.Rational(9, 4)
P = sp.factor((3*S(E)*S(E+1) + 4*(E+1)**4) / 8)
P_expected = (
    256*E**4 + 1408*E**3 + 2928*E**2 + 2704*E + 955
) / 128
assert sp.simplify(P - P_expected) == 0

a = sp.Rational(139, 100)
majorant_gap = sp.factor(2*(E+a)**4 - P)
expected_gap = (
    3*(1000000*E**3 + 2585000*E**2 + 2999600*E + 42361)
    / 25000000
)
assert sp.simplify(majorant_gap - expected_gap) == 0
assert all(c > 0 for c in sp.Poly(majorant_gap, E).all_coeffs())

# The scalar part of the Ward operator is bounded by 2(E+1)^2:
# |E-2delta| <= E+2 and |E-2delta+1| <= E+1 for 1/2 <= delta <= 1.
assert sp.expand((E+2)*(E+1) + E*(E+1) - 2*(E+1)**2) == 0

# The crossing-frame beta lies in (1,2). First, e < 11/4:
# sum_{n=0}^4 1/n! = 65/24 and the remaining tail is <= 1/100.
e_upper = sp.Rational(65, 24) + sp.Rational(1, 100)
assert e_upper < sp.Rational(11, 4)
ratio = (3 + 2*sp.sqrt(2))/2
assert sp.simplify(ratio - sp.Rational(11, 4)) > 0
assert sp.simplify(3-ratio) > 0
assert sum(sp.Integer(2)**k/sp.factorial(k) for k in range(5)) == 7

beta = sp.log(ratio)
filter_constant = sp.simplify(
    2*(4/beta)**4 * sp.exp(-4 + a*beta)
)

# The positive-coefficient quartic gives E*P'(E) <= 4*P(E), hence
# P(E)*exp(-beta*E) decreases for E >= 4/beta. Since beta>1, L>=6
# implies L-2 >= 4 > 4/beta.
tail_derivative = sp.Poly(
    sp.expand(4*P - E*sp.diff(P, E)), E
)
assert all(c > 0 for c in tail_derivative.all_coeffs())

rstar = sp.sqrt(2)-1
qstar = 3-2*sp.sqrt(2)

# Exact generalized-free external-defect norm at the self-dual radius.
def xi_plus(delta):
    q = qstar
    chi = 2*delta*(2*delta-1)
    one = (4*q)**(2*delta)*q**2 * (
        chi*(6+4*(2*delta-1)*q+chi*q**2)/(1-q)**(4*delta+4)
        + chi**2*q**2/(1+q)**(4*delta+4)
    )
    cross = (4*q)**(2*delta)*q**2 * (
        chi**2*q**2/(1-q)**(4*delta+4)
        + chi*(6-4*(2*delta-1)*q+chi*q**2)/(1+q)**(4*delta+4)
    )
    return sp.simplify((one+cross)/2)

xi_free = xi_plus(sp.Rational(1, 2))
xi_gff = xi_plus(sp.Rational(3, 4))
assert xi_free == 0
xi_gff_expected = (
    3*(491*sp.sqrt(2)-162)*(sp.sqrt(2)-1)/4096
)
assert sp.simplify(xi_gff-xi_gff_expected) == 0

# Exact outer-radius pair norms and their conditional crossing caps.
K_free = sp.Rational(80, 9)
K_gff = 448*sp.sqrt(2)/27
cap_free = 8*sp.sqrt(2)-1
cap_gff = 64*sp.sqrt(2)-65
assert sp.simplify(cap_free-K_free) > 0
assert sp.simplify(cap_gff-K_gff) > 0

result = {
    "status": "pass",
    "arithmetic": "exact SymPy algebra and rational inequalities",
    "energy_operator_bound": {
        "S_E": "2*E**2 + 4*E + 9/4",
        "P2_norm_squared": "3*S(E)*S(E+1)",
        "defect_majorant": str(P),
        "majorant": "P(E) <= 2*(E+139/100)**4",
        "majorant_difference": str(majorant_gap),
    },
    "crossing_frame": {
        "beta": str(beta),
        "beta_interval": "(1,2)",
        "defect_filter_constant": str(filter_constant),
        "tail_cutoff": "L >= 6",
    },
    "free_control": {
        "delta": "1/2",
        "defect_norm": str(xi_free),
        "outer_pair_norm": str(K_free),
        "crossing_gap_cap": str(cap_free),
    },
    "generalized_free_control": {
        "delta": "3/4",
        "defect_norm": str(xi_gff),
        "outer_pair_norm": str(K_gff),
        "crossing_gap": "g=3/2",
        "crossing_gap_cap": str(cap_gff),
    },
    "scope": (
        "finite defect norm and tail follow from the pair-state outer norm "
        "under g>sqrt(2)*delta; no O(delta-1/2) estimate is claimed"
    ),
}
print(json.dumps(result, indent=2))
