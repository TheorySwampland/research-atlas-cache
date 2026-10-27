"""Exact bivariate algebra for the second-normal proof.

No finite parameter value, exterior algebra instance, or numerical matrix is
constructed. Polynomials have integer coefficients in independent p and r.
Run via uv --cache-dir /tmp/syk-rc-uv-cache run --no-project python this_file.py.
"""
import json
from pathlib import Path


def constant(value):
    return {(0, 0): value} if value else {}


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for exponent, coefficient in polynomial.items():
            result[exponent] = result.get(exponent, 0) + coefficient
    return {exponent: value for exponent, value in result.items() if value}


def scale(value, polynomial):
    return {exponent: value * coefficient
            for exponent, coefficient in polynomial.items() if value * coefficient}


def mul(*polynomials):
    result = constant(1)
    for polynomial in polynomials:
        product = {}
        for (a, b), left in result.items():
            for (c, d), right in polynomial.items():
                exponent = (a + c, b + d)
                product[exponent] = product.get(exponent, 0) + left * right
        result = {exponent: value for exponent, value in product.items() if value}
    return result


one = constant(1)
two = constant(2)
p = {(1, 0): 1}
r = {(0, 1): 1}
u = add(p, scale(-1, r))
p_minus_one = add(p, constant(-1))
p_minus_two = add(p, constant(-2))
two_p_minus_one = add(scale(2, p), constant(-1))
r_minus_one = add(r, constant(-1))
u_plus_one = add(u, one)
u_plus_two = add(u, two)
u_plus_three = add(u, constant(3))

g_plus = scale(2, mul(p, add(scale(2, p), one)))
g_minus_numerator = scale(
    2, mul(p, add(mul(two_p_minus_one, r), scale(-2, u_plus_two)))
)
f_plus_numerator = add(
    mul(add(scale(-6, mul(p, p)), scale(3, p), two), u),
    scale(-1, add(scale(2, mul(p, p)), scale(-1, p), constant(-2))),
)
f_minus_numerator = mul(
    u_plus_one,
    add(
        scale(-1, mul(two_p_minus_one, add(scale(3, p), constant(-2)), r)),
        scale(4, mul(p_minus_one, u_plus_two)),
    ),
)


def raw_g_numerator(a):
    """r(r-1) G_a, directly from the old-image coefficient ratios."""
    return add(
        mul(r, r_minus_one, add(p, a, constant(-2)),
            add(p, a, constant(-1))),
        scale(2, mul(u_plus_two, a, add(p, a, constant(-2)), r_minus_one)),
        mul(u_plus_two, u_plus_three, a, add(a, constant(-1))),
    )


def raw_f_numerator(a):
    """2ur F_a, directly from h_2 - h_1 R after factorial cancellation."""
    p_minus_a = add(p, scale(-1, a))
    return add(
        mul(r, two_p_minus_one, p_minus_a,
            add(p_minus_a, constant(-1)), p_minus_two),
        scale(-4, mul(
            u, p_minus_one,
            add(
                mul(r, p_minus_a, add(p, a, constant(-2))),
                mul(u_plus_one, a, add(p_minus_a, one)),
            ),
        )),
    )


checks = {
    "old_image_plus_coefficient":
        raw_g_numerator(r) == mul(r, r_minus_one, g_plus),
    "old_image_minus_coefficient":
        raw_g_numerator(r_minus_one) == mul(r_minus_one, g_minus_numerator),
    "second_normal_plus_coefficient":
        raw_f_numerator(r) == mul(u, r, f_plus_numerator),
    "second_normal_minus_coefficient":
        raw_f_numerator(r_minus_one) == mul(u, f_minus_numerator),
}

determinant_left = add(
    mul(f_minus_numerator, g_plus),
    scale(-1, mul(f_plus_numerator, g_minus_numerator)),
)
determinant_right = scale(
    -4, mul(p, p, two_p_minus_one, p_minus_one, add(p, r, two))
)
checks["nonzero_quotient_determinant"] = determinant_left == determinant_right

assert all(checks.values()), checks
report = {
    "scope": "exact integer polynomial algebra in independent indeterminates p,r",
    "finite_parameter_substitution_count": 0,
    "finite_exterior_instance_count": 0,
    "numerical_rank_computation_count": 0,
    "checks": checks,
    "verified_identity":
        "2r(F_minus G_plus - F_plus G_minus)"
        " = -4p^2(2p-1)(p-1)(p+r+2)",
    "limitation":
        "This verifies the scalar simplifications after the primitive-product "
        "calculation. It does not certify that calculation, generic ranks "
        "outside the stated stable range, the full determinant, or RC.",
}
output = json.dumps(report, indent=2) + "\n"
Path(__file__).with_suffix(".json").write_text(output)
print(output, end="")
