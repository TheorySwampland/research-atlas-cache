#!/usr/bin/env python3
"""Exact arithmetic certificates for the CY3 first-image continuation.

Only standard-library Fraction arithmetic and polynomial coefficient
dictionaries are used.  These checks do not certify any geometric input,
vanishing theorem, nefness claim, cone criterion, or realization by a CY3.
"""

from fractions import Fraction
from pathlib import Path
import json


VARIABLES = ("V", "m", "c", "Delta", "d", "n", "ell", "J", "x", "k", "t", "s", "u")
ZERO_MONOMIAL = (0,) * len(VARIABLES)


class Poly:
    """Multivariate Q-polynomial represented by exponent tuple -> Fraction."""

    def __init__(self, terms=None):
        self.terms = {
            monomial: Fraction(coefficient)
            for monomial, coefficient in (terms or {}).items()
            if coefficient
        }

    @staticmethod
    def coerce(value):
        if isinstance(value, Poly):
            return value
        return Poly({ZERO_MONOMIAL: Fraction(value)})

    def __add__(self, other):
        other = Poly.coerce(other)
        result = dict(self.terms)
        for monomial, coefficient in other.terms.items():
            result[monomial] = result.get(monomial, Fraction(0)) + coefficient
        return Poly(result)

    __radd__ = __add__

    def __neg__(self):
        return Poly({monomial: -coefficient for monomial, coefficient in self.terms.items()})

    def __sub__(self, other):
        return self + (-Poly.coerce(other))

    def __rsub__(self, other):
        return Poly.coerce(other) - self

    def __mul__(self, other):
        other = Poly.coerce(other)
        result = {}
        for left, a in self.terms.items():
            for right, b in other.terms.items():
                monomial = tuple(i + j for i, j in zip(left, right))
                result[monomial] = result.get(monomial, Fraction(0)) + a * b
        return Poly(result)

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        return self * (Fraction(1) / Fraction(scalar))

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        result = Poly.coerce(1)
        factor = self
        while exponent:
            if exponent & 1:
                result = result * factor
            factor = factor * factor
            exponent >>= 1
        return result

    def substitute(self, replacements):
        result = Poly()
        for monomial, coefficient in self.terms.items():
            term = Poly.coerce(coefficient)
            for name, exponent in zip(VARIABLES, monomial):
                if exponent:
                    term = term * (Poly.coerce(replacements.get(name, variable(name))) ** exponent)
            result = result + term
        return result

    def derivative(self, name):
        index = VARIABLES.index(name)
        terms = {}
        for monomial, coefficient in self.terms.items():
            exponent = monomial[index]
            if exponent:
                new = list(monomial)
                new[index] -= 1
                terms[tuple(new)] = coefficient * exponent
        return Poly(terms)

    def as_dict(self):
        def label(monomial):
            factors = []
            for name, exponent in zip(VARIABLES, monomial):
                if exponent == 1:
                    factors.append(name)
                elif exponent:
                    factors.append(f"{name}^{exponent}")
            return "*".join(factors) or "1"

        return {
            label(monomial): str(coefficient)
            for monomial, coefficient in sorted(self.terms.items())
        }


def variable(name):
    monomial = [0] * len(VARIABLES)
    monomial[VARIABLES.index(name)] = 1
    return Poly({tuple(monomial): Fraction(1)})


V, m, c, Delta, d, n, ell, J, x, k, t, s, u = map(variable, VARIABLES)

report = {
    "title": "Exact first-image arithmetic certificates",
    "arithmetic": "standard Python Fraction; exact multivariate coefficient dictionaries",
    "scope": (
        "Conditional arithmetic only. No check here certifies geometry, nefness, "
        "cohomology vanishing, cone deformation criteria, or realization by an actual CY selector."
    ),
    "hypotheses": {
        "floor_volume": "m is a nonnegative integer, V >= m^4, c >= 0, r = V/6 + c/12",
        "integer_base_budget": "Delta is a nonnegative integer and Delta < 26*m^3, hence Delta <= 26*m^3-1",
        "continuous_volume": "x = V^(1/4) > 0, Delta < 26*x^3, c < 48*x^3-36",
        "cone_interval": "0 <= c <= cmax = 48*x^3-36; cone weight w is 1 or 2 in the endpoint checks",
    },
    "identities": [],
    "positive_coefficient_certificates": [],
    "cone_certificates": [],
}


def identity(name, lhs, rhs, description):
    difference = Poly.coerce(lhs) - rhs
    assert not difference.terms, (name, difference.as_dict())
    report["identities"].append({
        "name": name,
        "description": description,
        "holds": True,
        "lhs_coefficients": Poly.coerce(lhs).as_dict(),
        "rhs_coefficients": Poly.coerce(rhs).as_dict(),
        "difference_coefficients": {},
    })


def positive_certificate(name, polynomial, replacements, nonnegative_variables, description, strict=False):
    shifted = polynomial.substitute(replacements)
    permitted = {VARIABLES.index(name) for name in nonnegative_variables}
    for monomial, coefficient in shifted.terms.items():
        assert coefficient >= 0, (name, shifted.as_dict())
        assert all(exponent == 0 or index in permitted for index, exponent in enumerate(monomial))
    constant = shifted.terms.get(ZERO_MONOMIAL, Fraction(0))
    if strict:
        assert constant > 0, (name, shifted.as_dict())
    certificate = {
        "name": name,
        "description": description,
        "substitutions": {name: Poly.coerce(value).as_dict() for name, value in replacements.items()},
        "nonnegative_variables": list(nonnegative_variables),
        "shifted_coefficients": shifted.as_dict(),
        "all_coefficients_nonnegative": True,
        "constant": str(constant),
        "strictly_positive_for_all_parameters": constant > 0,
    }
    report["positive_coefficient_certificates"].append(certificate)
    return certificate


# 1. The floor-volume source-section and base-plane budget.
r = V / 6 + c / 12
floor_bound = m**3 * (m - 468) / 6 + 3
integer_slack = 26 * m**3 - 1 - Delta
identity(
    "floor_section_budget",
    r - 3 * Delta - floor_bound,
    (V - m**4) / 6 + c / 12 + 3 * integer_slack,
    "Every term on the right is nonnegative under the integer base budget; therefore r-3Delta >= m^3(m-468)/6+3.",
)
positive_certificate(
    "plane_span_codimension_at_m_468",
    floor_bound - 2,
    {"m": 468 + t}, ("t",),
    "For all real t>=0, the lower bound is strictly greater than 2. Hence the required codimension >=2 is certified for integer m>=468.",
    strict=True,
)
positive_certificate(
    "at_least_six_sections_at_m_469",
    floor_bound - 6,
    {"m": 469 + t}, ("t",),
    "For every m>=469, the floor-section lower bound is greater than 6, in particular at least 6.",
    strict=True,
)

# 2. Continuous-volume residual-degree and small-base inequalities.
r_x = x**4 / 6 + c / 12
degree_lower = 2 * x**4 / 3 - 34 * x**3 + 11
identity(
    "residual_degree_exact_positive_slacks",
    (x**4 - Delta) - (2 * r_x - 5) - degree_lower,
    (26 * x**3 - Delta) + (48 * x**3 - 36 - c) / 6,
    "Both slacks are positive under the strict retained bounds, giving d-(2r-5)>2V/3-34V^(3/4)+11.",
)
identity(
    "residual_degree_cutoff_factorization",
    degree_lower,
    2 * x**3 * (x - 51) / 3 + 11,
    "At x>=51 the displayed lower bound is at least 11.",
)
positive_certificate(
    "residual_degree_at_x_51",
    degree_lower,
    {"x": 51 + t}, ("t",),
    "The lower polynomial is >=11 for every x>=51; the actual residual degree difference is strictly larger.",
    strict=True,
)
base_lower = x**4 / 6 - 26 * x**3 - 3
identity(
    "small_base_exact_positive_slack",
    (r_x - 3 - Delta) - base_lower,
    c / 12 + (26 * x**3 - Delta),
    "Thus a-Delta > V/6-26V^(3/4)-3, with a=r-3.",
)
positive_certificate(
    "small_base_at_x_157",
    base_lower,
    {"x": 157 + t}, ("t",),
    "The displayed lower bound is strictly positive for all x>=157.",
    strict=True,
)

# 3. Surface nef-divisor squares and the cohomology-bound arithmetic.
D_square = Delta**2 * d - 2 * Delta**2 - Delta
identity(
    "lambda_surface_square",
    D_square,
    Delta**2 * (d - 2) - Delta,
    "Uses only the formal substitutions ell^2=d, ell.J=Delta, J^2=-Delta in (Delta*ell-J)^2.",
)
positive_certificate(
    "lambda_surface_square_at_d_4_Delta_1",
    D_square - 1,
    {"d": 4 + u, "Delta": 1 + s}, ("s", "u"),
    "All coefficients are nonnegative, so D^2>=1 for every d>=4 and Delta>=1.",
)
identity(
    "adjoint_surface_decomposition",
    n * ell - (ell + 2 * J),
    (n - 1 - 2 * Delta) * ell + 2 * (Delta * ell - J),
    "Exact identity n*ell-K_S=(n-1-2Delta)*ell+2D when K_S=ell+2J.",
)
identity(
    "lambda_cubic_bound_arithmetic",
    (2 * Delta)**2 * Delta,
    4 * Delta**3,
    "Given the separate geometric monotonicity and h^1(nM)<=n^2Delta inputs, substituting n=2Delta gives 4Delta^3.",
)

# 4. Stronger maximum-thickness version, conditional on its geometric nef lemma.
thickness_square = k**2 * d - (2 * k + 1) * Delta
identity(
    "maximum_thickness_square_decomposition",
    thickness_square,
    (3 * k + 1) * (k - 1) * Delta + k**2 + k**2 * (d - 3 * Delta - 1),
    "At d>=3Delta+1, k>=1, this proves positivity; at d=3Delta+1 the last summand is zero.",
)
positive_certificate(
    "maximum_thickness_square_positive",
    thickness_square - 1,
    {"k": 1 + t, "Delta": 1 + s, "d": 3 * (1 + s) + 1 + u}, ("t", "s", "u"),
    "Coefficientwise nonnegativity proves D_*^2>=1 simultaneously for k>=1, Delta>=1, d>=3Delta+1.",
)
floor_volume_gap = m**3 * (m - 104) + 4
identity(
    "d_greater_than_three_Delta_floor_slack",
    V - 4 * Delta - floor_volume_gap,
    V - m**4 + 4 * integer_slack,
    "Thus d-3Delta=V-4Delta >= m^3(m-104)+4.",
)
positive_certificate(
    "d_greater_than_three_Delta_at_m_104",
    floor_volume_gap,
    {"m": 104 + t}, ("t",),
    "The lower bound is >=4 for every m>=104, hence d>3Delta (and, for integral data, d>=3Delta+1).",
    strict=True,
)
identity(
    "maximum_thickness_adjoint_decomposition",
    n * ell - (ell + 2 * J),
    (n - 1 - 2 * k) * ell + 2 * (k * ell - J),
    "Exact identity needed if D_*=k*ell-J is separately proved nef.",
)
identity(
    "maximum_thickness_lambda_bound_arithmetic",
    (2 * k)**2 * Delta,
    4 * k**2 * Delta,
    "The same conditional cohomology argument now gives 4*k^2*Delta; k=1 specializes to 4*Delta.",
)

# 5. Exact full-cone numerical cutoffs.  Weight is denoted w to avoid
#    confusing it with the integer floor-volume parameter m above.
delta = (2 * x**4 + c - 36) / 12
cmax = 48 * x**3 - 36

for weight, cutoff in ((1, 327), (2, 136)):
    # N = 36*x^4*F; the denominator is strictly positive for x>0.
    numerator_general = 36 * weight * delta * x**4 - 36 * delta**2 - 36 * c * x**4
    derivative_numerator = numerator_general.derivative("c")
    # -72*x^4*dF/dc = -2*dN/dc.
    decreasing_polynomial = (74 - 6 * weight) * x**4 + c - 36
    identity(
        f"cone_weight_{weight}_derivative_numerator",
        -2 * derivative_numerator,
        decreasing_polynomial,
        "After dividing by 72*x^4, this is -dF/dc. A positive value certifies strict decrease in c.",
    )
    derivative_certificate = positive_certificate(
        f"cone_weight_{weight}_strict_c_decrease",
        decreasing_polynomial,
        {"x": 1 + t, "c": s}, ("t", "s"),
        "F decreases strictly with c throughout x>=1, c>=0, hence its minimum on the permitted interval is at cmax.",
        strict=True,
    )
    endpoint_numerator = numerator_general.substitute({"c": cmax})
    expected_endpoint = (
        (6 * weight - 1) * x**8
        + (144 * weight - 1776) * x**7
        - 576 * x**6
        + (1368 - 216 * weight) * x**4
        + 1728 * x**3
        - 1296
    )
    identity(
        f"cone_weight_{weight}_endpoint_numerator",
        endpoint_numerator,
        expected_endpoint,
        "Exact numerator of F(weight, cmax, x), with positive denominator 36*x^4.",
    )
    endpoint_certificate = positive_certificate(
        f"cone_weight_{weight}_endpoint_positive_at_x_{cutoff}",
        endpoint_numerator,
        {"x": cutoff + t}, ("t",),
        f"Every shifted coefficient is nonnegative and the constant is positive, proving F>0 for every x>={cutoff} and 0<=c<=cmax.",
        strict=True,
    )
    report["cone_certificates"].append({
        "weight": weight,
        "cutoff": cutoff,
        "interval": "0 <= c <= 48*x^3-36",
        "endpoint_numerator_coefficients": endpoint_numerator.as_dict(),
        "endpoint_denominator": "36*x^4",
        "derivative_denominator": "72*x^4",
        "negative_derivative_numerator_coefficients": decreasing_polynomial.as_dict(),
        "shifted_endpoint_coefficients": endpoint_certificate["shifted_coefficients"],
        "endpoint_constant": endpoint_certificate["constant"],
        "proved_for_all_parameters": True,
    })

positive_certificate(
    "cone_delta_positive_for_all_weights_extension",
    delta,
    {"x": 136 + t, "c": s}, ("t", "s"),
    "At x>=136, c>=0, delta>0. Thus the weight-2 result also implies F(w)>0 for every w>=2, because F is affine increasing in w.",
    strict=True,
)

report["summary"] = {
    "all_checks_passed": True,
    "identity_count": len(report["identities"]),
    "positive_coefficient_certificate_count": len(report["positive_coefficient_certificates"]),
    "cone_cutoffs": {"weight_1": 327, "weight_2_and_higher": 136},
    "finite_sample_testing_used": False,
    "new_dependencies": [],
}

output = Path(__file__).resolve().parent.parent / "output" / "first-image-check.json"
output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps({"output": str(output), **report["summary"]}, ensure_ascii=False))
