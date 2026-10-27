"""Exact polynomial identities; no finite (q, N) instance or matrix is built.

Run with:
uv --cache-dir /tmp/syk-rc-uv-cache run --no-project python check/identity.py
"""
import json
from pathlib import Path


def add(*terms):
    size = max(map(len, terms))
    result = [0] * size
    for term in terms:
        for i, coefficient in enumerate(term):
            result[i] += coefficient
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return tuple(result)


def scale(coefficient, polynomial):
    return tuple(coefficient * value for value in polynomial)


def mul(*terms):
    result = (1,)
    for term in terms:
        product = [0] * (len(result) + len(term) - 1)
        for i, left in enumerate(result):
            for j, right in enumerate(term):
                product[i + j] += left * right
        result = tuple(product)
    return result


k = (0, 1)
d1 = mul((5, 2), (4, 2), (3, 2))
a_num = mul((5, 3), (4, 3), (3, 3))
c_num = mul(k, (4, 3), (3, 3))
b_num = scale(6, mul(k, (5, 2), (3, 2)))

# A - B = chi, after adding 1 and dividing by binom(3k+2,k).
euler_left = add(a_num, scale(-1, b_num))
euler_right = add(
    scale(3, mul((5, 2), (4, 2))),
    mul((3, 3), k, (-1, 1)),
)
assert euler_left == euler_right

# C + A - 2 B + 1, with the same binomial normalization.
slope_left = add(c_num, a_num, scale(-2, b_num))
slope_right = scale(-3, (-20, 9, 21, 4))
assert slope_left == slope_right

# The cubic controlling the sign is positive for every k >= 1.
shifted_cubic = add(
    scale(4, mul((1, 1), (1, 1), (1, 1))),
    scale(21, mul((1, 1), (1, 1))),
    scale(9, (1, 1)),
    (-20,),
)
assert shifted_cubic == (14, 63, 33, 4)
assert all(coefficient > 0 for coefficient in shifted_cubic)

# Actual symplectic-line section-map margin, in an indeterminate s.
s = (0, 1)
line_left = add(
    scale(18, mul(s, (3, 4), (5, 4))),
    scale(-1, mul((5, 7), (4, 6), (3, 6))),
)
line_right = scale(6, (-10, -4, 17, 6))
assert line_left == line_right
line_shifted = add(
    scale(6, mul((1, 1), (1, 1), (1, 1))),
    scale(17, mul((1, 1), (1, 1))),
    scale(-4, (1, 1)),
    (-10,),
)
assert line_shifted == (9, 48, 35, 6)
assert all(coefficient > 0 for coefficient in line_shifted)

# The actual line-base tensor has total source/target Gram ratio < 3/8.
base_ratio_left = scale(8, mul((2, 3), (1, 2)))
base_ratio_right = add(scale(3, mul((5, 4), (3, 4))), (-29, -40))
assert base_ratio_left == base_ratio_right

# Forced determinant order at the two-cluster point, in indeterminate p.
p = (0, 1)
normal_order_numerator = mul(p, (-1, 1), (-2, 5))
normal_order_denominator = mul((-1, 3), (-2, 3))
normal_order_difference = add(
    scale(3, normal_order_numerator), scale(-2, normal_order_denominator)
)
assert normal_order_difference == (-4, 24, -39, 15)
normal_order_shifted = add(
    scale(15, mul((2, 1), (2, 1), (2, 1))),
    scale(-39, mul((2, 1), (2, 1))),
    scale(24, (2, 1)),
    (-4,),
)
assert normal_order_shifted == (8, 48, 51, 15)
assert all(coefficient > 0 for coefficient in normal_order_shifted)

report = {
    "scope": "symbolic polynomial identities in indeterminates k=2s, s, and p",
    "finite_exterior_instance_count": 0,
    "numerical_rank_computation_count": 0,
    "euler_difference_identity": {
        "passed": True,
        "cross_multiplied_coefficients_ascending": list(euler_left),
    },
    "negative_slope_identity": {
        "passed": True,
        "cross_multiplied_coefficients_ascending": list(slope_left),
    },
    "slope_cubic_at_k_equal_u_plus_one": {
        "passed": True,
        "coefficients_ascending": list(shifted_cubic),
        "positive_for_all_u_nonnegative": True,
    },
    "line_pencil_dimension_margin": {
        "passed": True,
        "cross_multiplied_coefficients_ascending": list(line_left),
        "numerator_at_s_equal_u_plus_one": list(line_shifted),
        "positive_for_all_u_nonnegative": True,
    },
    "line_base_target_ratio": {
        "passed": True,
        "cross_multiplied_coefficients_ascending": list(base_ratio_left),
        "strictly_less_than_three_eighths_for_s_nonnegative": True,
    },
    "two_cluster_normal_order": {
        "passed": True,
        "cross_multiplied_difference_coefficients_ascending": list(
            normal_order_difference
        ),
        "numerator_at_p_equal_u_plus_two": list(normal_order_shifted),
        "strictly_greater_than_two_thirds_for_p_at_least_two": True,
    },
    "limitation": (
        "These arithmetic checks do not certify the inherited top injection, "
        "levelness, bundle stability, projected-power determinant, or RC."
    ),
}
result = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
Path(__file__).with_suffix(".json").write_text(result)
print(result, end="")

