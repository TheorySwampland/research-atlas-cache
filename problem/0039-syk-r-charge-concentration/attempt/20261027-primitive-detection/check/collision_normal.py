"""Exact scalar identities for the actual three-cluster first normal.

All calculations take place in Q(q), with q an indeterminate. No physical
parameter value, finite exterior algebra instance, or numerical matrix rank
is computed. Run with Python 3; only the standard library is used.
"""

import json
from fractions import Fraction
from pathlib import Path


def trim(values):
    values = list(map(Fraction, values))
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return values


def add(left, right):
    return trim([
        (left[i] if i < len(left) else 0)
        + (right[i] if i < len(right) else 0)
        for i in range(max(len(left), len(right)))
    ])


def mul(left, right):
    result = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return trim(result)


def divrem(numerator, denominator):
    numerator, denominator = trim(numerator), trim(denominator)
    if denominator == [0]:
        raise ZeroDivisionError("zero polynomial denominator")
    quotient = [Fraction(0)] * max(1, len(numerator) - len(denominator) + 1)
    while numerator != [0] and len(numerator) >= len(denominator):
        degree = len(numerator) - len(denominator)
        coefficient = numerator[-1] / denominator[-1]
        quotient[degree] += coefficient
        numerator = add(
            numerator,
            [Fraction(0)] * degree + [-coefficient * x for x in denominator],
        )
    return trim(quotient), numerator


def gcd(left, right):
    while right != [0]:
        left, right = right, divrem(left, right)[1]
    return [x / left[-1] for x in left]


class Rational:
    """A reduced rational function with ascending polynomial coefficients."""

    def __init__(self, numerator=0, denominator=1):
        numerator = trim(numerator if isinstance(numerator, list) else [numerator])
        denominator = trim(
            denominator if isinstance(denominator, list) else [denominator]
        )
        if denominator == [0]:
            raise ZeroDivisionError("zero rational-function denominator")
        divisor = gcd(numerator, denominator)
        numerator = divrem(numerator, divisor)[0]
        denominator = divrem(denominator, divisor)[0]
        self.numerator = [x / denominator[-1] for x in numerator]
        self.denominator = [x / denominator[-1] for x in denominator]

    @staticmethod
    def coerce(value):
        return value if isinstance(value, Rational) else Rational(value)

    def __add__(self, other):
        other = self.coerce(other)
        return Rational(
            add(mul(self.numerator, other.denominator),
                mul(other.numerator, self.denominator)),
            mul(self.denominator, other.denominator),
        )

    __radd__ = __add__

    def __neg__(self):
        return Rational([-x for x in self.numerator], self.denominator)

    def __sub__(self, other):
        return self + -self.coerce(other)

    def __rsub__(self, other):
        return self.coerce(other) + -self

    def __mul__(self, other):
        other = self.coerce(other)
        return Rational(mul(self.numerator, other.numerator),
                        mul(self.denominator, other.denominator))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.coerce(other)
        return Rational(mul(self.numerator, other.denominator),
                        mul(self.denominator, other.numerator))

    def __rtruediv__(self, other):
        return self.coerce(other) / self

    def __pow__(self, exponent):
        result = Rational(1)
        for _ in range(exponent):
            result *= self
        return result


def zero(value):
    return value.numerator == [0]


q = Rational([0, 1])
u0 = -(2*q + 1)*(q + 2)**2 / (2*(q + 1))
k0 = -(q - 2)*(2*q + 1) / 2
j0 = q*q*(q - 1) / (4*(q + 1))
h0 = u0 + k0 + j0
h1 = -(q - 1)*u0 + (2 - q)*k0 + (3 - q + 2/q)*j0
f0 = q*(-q*q + 2*q + 2) / 2
f1 = q*q*(q - 1)**2 / 2
ff0 = q*q*(q - 1)*(q + 2) / 2
ff1 = -(q - 2)*(q + 1)*ff0 / q
g0 = -q*(2*q + 1)
g1 = -(q - 1)*g0
cv = q*q / 4

# Odd boundary derivative coordinates, including -(partial G) beta.
a1 = (q*h1 + f0 + f1) / (2*q*(q + 1))
b0 = -(q*f0 + ff0 - q*q*g0) / (4*q*(q + 1))
b1 = -(q*f1 + ff0 + ff1 - q*q*g1) / (4*q*(q + 1))
odd = -cv*h1 / (q*(q + 1))
alpha = q / 4
beta = q*(5*q + 3) / (4*(q + 1))
gamma = (13*q*q + 15*q + 4) / (8*(q + 1)**2)
middle = alpha*a1 + beta*b0 + gamma*b1 + odd

highest_a = (q - 1)*(2*q + 1)*(q - 2) / (4*(q + 1))
highest_b0 = -q*(q - 1)*(q + 2) / (8*(q + 1))
highest_b1 = (q - 1)*(q + 2)*(q*q - q - 1) / (4*(q + 1))
highest = alpha*highest_a + beta*highest_b0 + gamma*highest_b1
positive_polynomial = 12*q**5 + 12*q**4 - 51*q**3 - 87*q*q - 46*q - 8
mu = (2*q**6 - 101*q**5 - 242*q**4 - 117*q**3
      + 78*q*q + 76*q + 16) / (64*(q + 1)**3)
h = q - 3
positive_expansion = (12*h**5 + 192*h**4 + 1173*h**3
                      + 3342*h*h + 4211*h + 1582)

even_denominator = (q + 1)*(q + 2)
even_a1 = -(q*h0 + f0) / 2
even_b = (q*f0 + ff0 - q*q*g0) / 4
even_first = -((q + 1)**2*even_a1 + (3*q + 2)*even_b/2) / even_denominator
even_second = -cv*h0 / even_denominator

checks = {
    "actual_h_zero_coefficient": zero(h0 + (7*q*q + 10*q + 4)/4),
    "actual_h_first_coefficient": zero(h1 - q*(7*q*q + q - 2)/4),
    "odd_cokernel_middle_column":
        zero(alpha*q*(2*q + 1) + beta*cv - gamma*2*(q + 1)*cv),
    "odd_cokernel_lowest_column":
        zero(alpha*(3*q + 2)*(q - 1)/2 + beta*(q + 1)**2
             - gamma*q*(q + 1)**2),
    "odd_cokernel_odd_column": zero(-beta + 2*(q + 1)*gamma - (2*q + 1)),
    "odd_middle_normal_scalar": zero(middle - mu),
    "odd_highest_normal_scalar":
        zero(highest - (q - 1)*positive_polynomial / (32*(q + 1)**3)),
    "odd_nonzero_positivity_expansion": zero(positive_polynomial - positive_expansion),
    "even_first_normal_coordinate":
        zero(even_first + q*q*(3*q + 2)*(10*q*q + 17*q + 6)
             / (16*even_denominator)),
    "even_second_normal_coordinate":
        zero(even_second - q*q*(7*q*q + 10*q + 4) / (16*even_denominator)),
}
assert all(checks.values()), checks
report = {
    "scope": "exact rational-function identities in the indeterminate q",
    "finite_parameter_substitution_count": 0,
    "finite_exterior_instance_count": 0,
    "numerical_rank_computation_count": 0,
    "checks": checks,
    "limitation": (
        "This checks scalar simplifications of the displayed actual normal, "
        "including the old-image covector and the positivity expansion. "
        "It does not independently certify the primitive derivative formulas, "
        "the generic weighted-lowering input, the full determinant, or RC."
    ),
}
output = json.dumps(report, indent=2) + "\n"
Path(__file__).with_suffix(".json").write_text(output)
print(output, end="")
