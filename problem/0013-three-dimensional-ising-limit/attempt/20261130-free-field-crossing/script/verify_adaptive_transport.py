"""Check the finite group tiling and its high-energy rank constants."""

from fractions import Fraction
from math import log2
import json

from verify_ordered_transport import rank_counts, subspaces


def floor_term(M, N, j):
    return 2**(M-N-j) * 3**(N-j) * 5**j


def choose_layout(M, N, D):
    for j in range(M-N+1):
        if 6*floor_term(M, N, j) <= D:
            rhs = Fraction(6 * 2**(M+N) * 7**j, D * 4**j)
            K = 0
            while 2**K < rhs:
                K += 1
            if K <= N+j:
                return j, K
            return None
    return None


means = 0
codes = 0
for M, N in [(3, 2), (4, 2), (4, 3)]:
    for j in range(M-N+1):
        alphabet = (2,)*(N-j) + (4,)*j
        groups = 2**(M-N-j)
        V = 2**(M+N)
        spaces = subspaces(N+j)
        codes += len(spaces)
        for K in range(N+j+1):
            sample = [rank_counts(alphabet, C) for C in spaces if len(C) == 2**K]
            mean_a, mean_z = [
                groups*Fraction(sum(ranks[i] for ranks in sample), len(sample))
                for i in (0, 1)
            ]
            upper_a = floor_term(M,N,j) + Fraction(V, 2**K)*Fraction(7,4)**j
            upper_z = Fraction(V*2**K, 2**(N+j))*Fraction(5,4)**(N-j)*Fraction(17,8)**j
            assert mean_a <= upper_a and mean_z <= upper_z
            assert any(groups*a <= 3*upper_a and groups*z <= 3*upper_z
                       for a, z in sample)
            means += 1

M, N = 36, 28
layouts = []
for j in [0, 3, 7, 8]:
    D = 6*floor_term(M,N,j)
    chosen, K = choose_layout(M,N,D)
    assert chosen == j
    assert 3*(floor_term(M,N,j)+Fraction(2**(M+N),2**K)*Fraction(7,4)**j) <= D
    layouts.append({"M": M, "N": N, "capacity": D, "four_symbol_sites": j,
                    "code_dimension": K})
assert choose_layout(M,N,6*floor_term(M,N,8)-1) is None

g1 = 2**(2/3)
slope1 = 2**(-1/3)
a, b = log2(3)-1, log2(6/5)
rank_slope_min = 1+log2(5/4)-slope1+log2(119/80)/b*(a-slope1)
norm_slope_min = 2-slope1+log2(7/6)/b*(a-slope1)
endpoint = 4-g1-log2(8/5)
assert rank_slope_min > 0.07 and norm_slope_min > 1
assert g1 > log2(3) and 1.73452 < endpoint < 1.73453

print(json.dumps({"status": "pass", "small_codes_enumerated": codes,
                  "fixed_layout_and_rate_mean_checks": means, "finite_layouts": layouts,
                  "corrected_rank_slope_lower_bound": rank_slope_min,
                  "corrected_norm_slope_lower_bound": norm_slope_min,
                  "crossed_rank_exponent_upper_bound": endpoint,
                  "crossed_norm_exponent_upper_bound": 3-g1}, indent=2))
