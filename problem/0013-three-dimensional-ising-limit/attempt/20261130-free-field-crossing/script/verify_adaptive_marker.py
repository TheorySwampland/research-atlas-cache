"""Exact coefficient diagnostics for the moving two-mode rank test.

Run with uv run --no-project python script/verify_adaptive_marker.py.
The coefficient counts and cap identities use integer arithmetic.
"""

from itertools import accumulate
import json
from math import exp, log

ZETA3 = 1.2020569031595943


def coefficients(limit):
    """Euler recurrence for the scalar's odd-part generating function."""
    logarithmic_derivative = [0] * (limit + 1)
    for q in range(1, limit + 1, 2):
        for multiple in range(q, limit + 1, q):
            logarithmic_derivative[multiple] += q * q
    result = [1]
    for n in range(1, limit + 1):
        numerator = sum(logarithmic_derivative[j] * result[n - j]
                        for j in range(1, n + 1))
        coefficient, remainder = divmod(numerator, n)
        assert remainder == 0
        result.append(coefficient)
    return result


def capped_product(limit, mark, cutoff):
    """Independent finite product, truncating the marked oscillators."""
    result = [1] + [0] * limit
    for q in range(1, limit + 1, 2):
        marked = 2 if q == mark else 0
        for _ in range(q - marked):
            for j in range(q, limit + 1):
                result[j] += result[j - q]
        for _ in range(marked):
            old = result
            result = [sum(old[j - k * q] for k in range(min(j // q, cutoff) + 1))
                      for j in range(limit + 1)]
    return result


def cap_size(sequence, n, q, k):
    def count(index):
        return sequence[index] if index >= 0 else 0

    return count(n) - 2 * count(n - (k + 1) * q) + count(n - 2 * (k + 1) * q)


def main():
    indices = (128, 512, 2048, 4096)
    exact = coefficients(max(indices))
    cumulative = list(accumulate(exact))
    independent_checks = 0
    for q, cap in ((3, 0), (3, 2), (5, 1), (9, 3)):
        direct = capped_product(64, q, cap)
        direct_cumulative = list(accumulate(direct))
        for n in range(len(direct)):
            assert direct[n] == cap_size(exact, n, q, cap)
            assert direct_cumulative[n] == cap_size(cumulative, n, q, cap)
            independent_checks += 2

    rows = []
    for n in indices:
        beta = (ZETA3 / n)**(1 / 3)
        for c, k in ((log(3), 0), (0.6, 2)):
            q = max(3, 2 * round((c / beta - 1) / 2) + 1)
            ext = cap_size(exact, n - q, q, k)
            phys = cap_size(cumulative, n - q, q, k)
            assert 0 <= ext <= exact[n - q] <= exact[n]
            assert 0 <= phys <= cumulative[n - q] <= cumulative[n]
            x = exp(-c)
            rows.append({
                "doubled_energy": n, "marker_energy_doubled": q,
                "c": c, "occupation_cap": k,
                "exact_coefficient_ratio": exact[n - q] / exact[n],
                "cumulative_coefficient_ratio": cumulative[n - q] / cumulative[n],
                "finite_tilt_prediction": exp(-beta * q),
                "capped_shifted_fraction": (ext * phys) / (exact[n] * cumulative[n]),
                "limiting_shifted_fraction": x**2 * (1 - x**(k + 1))**4,
            })
    assert abs((1 / 3)**2 * (1 - 1 / 3)**4 - 16 / 729) < 1e-15
    print(json.dumps({"integer_cap_crosschecks": independent_checks,
                      "Euler_recurrence_exact_divisions": max(indices),
                      "balanced_shell": rows}, indent=2))


if __name__ == "__main__":
    main()
