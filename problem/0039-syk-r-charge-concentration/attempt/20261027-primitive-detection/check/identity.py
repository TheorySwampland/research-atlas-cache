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

report = {
    "scope": "symbolic polynomial identities in an indeterminate k=2s",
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
    "limitation": (
        "These arithmetic checks do not certify the inherited top injection, "
        "levelness, bundle stability, projected-power determinant, or RC."
    ),
}
result = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
Path(__file__).with_suffix(".json").write_text(result)
print(result, end="")

