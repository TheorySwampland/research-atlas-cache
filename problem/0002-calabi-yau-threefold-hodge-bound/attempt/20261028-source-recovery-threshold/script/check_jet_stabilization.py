"""Exact arithmetic for the eighth source-recovery continuation.

This checks polynomial identities and universal cutoff certificates only.
It does not certify nefness, vanishing, deformations, or an actual CY example.
Run with: uv run --no-project python script/check_jet_stabilization.py
"""

from fractions import Fraction
from math import comb
from pathlib import Path
import json


NAMES = ("V", "m", "c", "D", "d", "j", "n", "ell", "J", "t")
ZERO = (0,) * len(NAMES)


class Poly:
    def __init__(self, terms=None):
        self.terms = {a: Fraction(b) for a, b in (terms or {}).items() if b}

    @staticmethod
    def of(value):
        return value if isinstance(value, Poly) else Poly({ZERO: value})

    def __add__(self, other):
        terms = dict(self.terms)
        for a, b in self.of(other).terms.items():
            terms[a] = terms.get(a, 0) + b
        return Poly(terms)

    __radd__ = __add__

    def __neg__(self):
        return Poly({a: -b for a, b in self.terms.items()})

    def __sub__(self, other):
        return self + (-self.of(other))

    def __rsub__(self, other):
        return self.of(other) - self

    def __mul__(self, other):
        terms = {}
        for a, b in self.terms.items():
            for c, d in self.of(other).terms.items():
                key = tuple(x + y for x, y in zip(a, c))
                terms[key] = terms.get(key, 0) + b * d
        return Poly(terms)

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        return self * (Fraction(1) / scalar)

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        value = Poly.of(1)
        for _ in range(exponent):
            value = value * self
        return value

    def substitute(self, changes):
        result = Poly()
        for monomial, coefficient in self.terms.items():
            term = Poly.of(coefficient)
            for name, exponent in zip(NAMES, monomial):
                if exponent:
                    term *= Poly.of(changes.get(name, variable(name))) ** exponent
            result += term
        return result

    def encoded(self):
        def label(exponents):
            pieces = [
                name if exponent == 1 else f"{name}^{exponent}"
                for name, exponent in zip(NAMES, exponents) if exponent
            ]
            return "*".join(pieces) or "1"
        return {
            label(a): str(b) for a, b in sorted(self.terms.items())
        }


def variable(name):
    exponents = [0] * len(NAMES)
    exponents[NAMES.index(name)] = 1
    return Poly({tuple(exponents): 1})


V, m, c, D, d, j, n, ell, J, t = map(variable, NAMES)
report = {
    "title": "Source jet and effective-stabilization arithmetic",
    "scope": (
        "Exact arithmetic conditional on the displayed geometric inputs. "
        "No geometry, cotangent lifting, or actual-selector existence is certified."
    ),
    "hypotheses": [
        "V >= m^4, m an integer; c >= 0; r=V/6+c/12",
        "D=Delta is a positive integer, D<26m^3, so D<=26m^3-1",
        "d=V-D; ell^2=d, ell.J=D, J^2=-D",
    ],
    "identities": [],
    "universal_positive_certificates": [],
}


def identity(name, lhs, rhs, role):
    lhs, rhs = Poly.of(lhs), Poly.of(rhs)
    assert not (lhs - rhs).terms, (name, (lhs - rhs).encoded())
    report["identities"].append({
        "name": name, "role": role, "lhs": lhs.encoded(),
        "rhs": rhs.encoded(), "difference": {},
    })


def cutoff(name, polynomial, threshold, role):
    shifted = polynomial.substitute({"m": threshold + t})
    index = NAMES.index("t")
    assert all(
        coefficient >= 0 and all(e == 0 or k == index for k, e in enumerate(a))
        for a, coefficient in shifted.terms.items()
    )
    constant = shifted.terms.get(ZERO, Fraction(0))
    assert constant > 0, (name, shifted.encoded())
    report["universal_positive_certificates"].append({
        "name": name, "scope": f"Every m={threshold}+t with real t>=0",
        "role": role, "shifted_coefficients": shifted.encoded(),
        "positive_constant": str(constant),
        "all_coefficients_nonnegative": True,
    })


cost = (j + 1) * (j + 2) * (j + 3) / 6 - 1
identity(
    "actual_jet_colength_cost", cost, j * (j**2 + 6*j + 11) / 6,
    "The coefficient in length(I/I^(j+1)); no evaluation surjectivity assumed.",
)
identity(
    "jet_nef_surface_square", d - 2*j*D - j**2*D,
    d - j*(j + 2)*D, "Intersection-number expansion only, not a nefness proof.",
)
identity(
    "j_two_surface_vanishing", n*ell - (ell + 2*J),
    (n - 2)*ell + (ell - 2*J), "Adjoint decomposition for n>=2.",
)
identity(
    "j_one_surface_vanishing", n*ell - (ell + 2*J),
    (n - 3)*ell + 2*(ell - J), "Adjoint decomposition for n>=3.",
)

r = V / 6 + c / 12
slack = 26*m**3 - 1 - D
for jet_order in (1, 2):
    q = comb(jet_order + 3, 3) - 1
    threshold = 156*q
    lower = m**3*(m - threshold)/6 + q
    identity(
        f"jet_{jet_order}_section_lower_bound_slack",
        r - q*D - lower, (V - m**4)/6 + c/12 + q*slack,
        "All right-hand summands are nonnegative under the inherited budget.",
    )
    cutoff(
        f"jet_{jet_order}_at_least_two_sections",
        lower - 2, threshold, "The universal section lower bound is >2.",
    )
    square_coefficient = (jet_order + 1)**2
    square_threshold = 26*square_coefficient
    square_lower = m**3*(m - square_threshold) + square_coefficient
    identity(
        f"jet_{jet_order}_positive_square_slack",
        V - square_coefficient*D - square_lower,
        V - m**4 + square_coefficient*slack,
        "This is the lower bound for d-j(j+2)Delta.",
    )
    cutoff(
        f"jet_{jet_order}_positive_square",
        square_lower, square_threshold, "The relevant surface square is >0.",
    )

identity(
    "curvilinear_normalization_gap_polynomial",
    ((n**3 - n)/6 + (n**2 + n)/2)*D,
    n*(n + 1)*(n + 2)*D/6,
    "Substitute eta=2Delta in the inherited all-degree gap polynomial.",
)
identity(
    "contracted_budget_rationalization",
    (1 - t)*(1 + t), 1 - t**2,
    "For t=sqrt(d/V), gives V-sqrt(Vd)=Delta/(1+sqrt(d/V)).",
)
identity(
    "nadel_boundary_canonical_cancellation",
    j*(ell - 2*J) - 2*(ell - j*J), (j - 2)*ell,
    "Multiply M-K-(2/j)(M-jF)=(1-2/j)M by j; j>2 is required.",
)

window = [
    {"koszul_column": -p, "cotangent_degree": p + 1,
     "weight": -2 - p, "multiplicity": comb(3, p)}
    for p in range(4)
]
assert [(a["cotangent_degree"], a["weight"], a["multiplicity"]) for a in window] == [
    (1, -2, 1), (2, -3, 3), (3, -4, 3), (4, -5, 1)
]
report["slice_total_degree_one_index_check"] = window
report["cohomology_bounds"] = [
    {"sufficient_m": 468, "lambda_upper": "4Delta",
     "stabilization_degree": "3+4Delta-lambda",
     "regularity_upper": "4+4Delta-lambda"},
    {"sufficient_m": 1404, "lambda_upper": "Delta",
     "stabilization_degree": "3+Delta-lambda",
     "regularity_upper": "4+Delta-lambda"},
]
report["cohomology_bounds_status"] = (
    "Recorded conclusions of the written nef/KV and strict-descent proofs; "
    "the script checks their numerical scopes, not those proofs."
)
assert Fraction(26, 468) == Fraction(1, 18)
report["summary"] = {
    "all_checks_passed": True,
    "exact_identity_count": len(report["identities"]),
    "universal_positive_certificate_count": len(report["universal_positive_certificates"]),
    "finite_sample_testing_used": False,
    "new_dependencies": [],
}
output = Path(__file__).resolve().parent.parent / "output" / "jet-stabilization-check.json"
output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"output": str(output), **report["summary"]}, ensure_ascii=False))
