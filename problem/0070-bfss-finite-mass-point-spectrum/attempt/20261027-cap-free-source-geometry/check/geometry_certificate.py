"""Exact constants and rank-power identities for the geometry continuation.

Run from this attempt: uv run --no-project check/geometry_certificate.py
All proof decisions below use Fraction arithmetic. Decimals only report margins.
"""

from fractions import Fraction as F
from math import factorial
import json


def log_interval(x: F, terms: int = 80) -> tuple[F, F]:
    """Enclose log(x), x>=1, by power-of-two reduction and the atanh series.

    For 1<=z<=2, y=(z-1)/(z+1)<=1/3 and
    log(z)=2 sum_{j>=0} y^(2j+1)/(2j+1).
    The omitted positive tail is bounded by a geometric series.
    """
    assert x >= 1

    def small(z: F) -> tuple[F, F]:
        assert 1 <= z <= 2
        y = (z - 1) / (z + 1)
        lower = 2 * sum((y ** (2*j+1) / (2*j+1) for j in range(terms)), F(0))
        tail = 2 * y ** (2*terms+1) / ((2*terms+1) * (1-y*y))
        return lower, lower + tail

    power = 0
    while x >= 2:
        x /= 2
        power += 1
    lo, hi = small(x)
    lo2, hi2 = small(F(2))
    return power*lo2 + lo, power*hi2 + hi


def exp_lower(x: F, degree: int) -> F:
    assert x >= 0
    return sum((x**j/factorial(j) for j in range(degree+1)), F(0))


def main() -> None:
    # pi<22/7 bounds the sole increasing pi-dependent logarithm from above.
    # log(2 C_op/sqrt(3)) = log(2)+log(1+32pi)+9log(9/8)+9/2-log(3)/2.
    lower_beta = F(3,4) * (
        8*log_interval(F(32))[0]
        - log_interval(F(2))[1]
        - log_interval(1+32*F(22,7))[1]
        - 9*log_interval(F(9,8))[1]
        - F(9,2)
        + log_interval(F(3))[0]/2
    )
    margins = {
        "block_beta_gt_521_over_40": lower_beta - F(521,40),
        "log_2_lt_7_over_10": F(7,10)-log_interval(F(2))[1],
        "log_8_over_3_lt_983_over_1000": exp_lower(F(983,1000),5)-F(8,3),
        "sqrt_2_lt_17_over_12": F(17,12)**2-2,
        "volume_observation_cost_lt_103_over_8": F(103,8)-(9*F(983,1000)+F(193,48)),
        # kappa>13 gives (81/4)exp(8/9)-16sqrt(2)>25.
        "fixed_block_gap_gt_25": F(81,4)*exp_lower(F(8,9),4)-24-25,
    }
    for name, margin in margins.items():
        assert margin > 0, name

    # For every real N, the remaining quadratic is positive; this certifies
    # all ranks, rather than sampling a finite range.
    assert F(14)**2/F(40)+F(81,10) == 13
    assert -2*F(14)/40 == -F(7,10)
    assert F(81,10) > 0

    a, p = F(1), F(55,16)
    theta = 27*a/(16*p)
    xi = 2-p+3*a/2
    nu = p+F(7,6)+a/2
    gamma = 2*p-nu
    identities = {
        "theta_limit": (theta, F(27,55)),
        "one_minus_twice_theta": (1-2*theta, F(1,55)),
        "observation_power": (xi, F(1,16)),
        "IMS_power": (-4-2*a+2*p, F(7,8)),
        "relative_IMS_power": (-4-3*a+2*p, F(-1,8)),
        "compressed_gap_power": (2*a-4*p-1, F(-51,4)),
        "current_mass_power": (nu, F(245,48)),
        "current_gradient_power": (gamma, F(85,48)),
        "current_source_power": (nu+F(3,2), F(317,48)),
        "current_after_original_floor": (nu+F(3,2)-2*F(33,8), F(-79,48)),
        "fixed_block_observation_power": (F(13)-F(103,8), F(1,8)),
        "wide_polynomial_observation_power": (F(31,2)-F(103,8), F(21,8)),
    }
    for name, (actual, expected) in identities.items():
        assert actual == expected, name
    assert 17*xi > 1

    print(json.dumps({
        "exact_rational_check": "passed",
        "beta_certified_lower_decimal": float(lower_beta),
        "positive_margin_decimal": {k:float(v) for k,v in margins.items()},
        "exact_identity": {k:str(v[0]) for k,v in identities.items()},
        "all_rank_quadratic_minimum": "81/10",
        "scope": "Exact constant and exponent checks; not a numerical eigenvalue computation or a full formal proof.",
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
