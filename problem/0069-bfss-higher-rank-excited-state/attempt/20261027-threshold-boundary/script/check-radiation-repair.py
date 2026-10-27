"""Exact finite checks for the longitudinal radiation repair, batch 002."""

from fractions import Fraction as F
import json
from pathlib import Path


def main():
    pi_upper = F(22, 7)
    charge_square_upper = F(576**2, 2) * pi_upper**2
    assert charge_square_upper < 2**22
    assert 8**2 + 17 == 81
    assert F(1024, 9) * pi_upper < 2**9
    assert 5 * 2**9 < 2**12
    assert 6 * 2**12 < 2**15
    # pi*sqrt(2) < 5, certified without floating-point arithmetic.
    assert 2 * pi_upper**2 < 25
    # Original absolute parameter exponents are not evaluated in floats.
    assert 15 - 9750 - 3 * 4824 == -24207
    assert -24207 + 2 == -24205
    assert -24205 + 14672 == -9533
    assert -9533 < -9500
    assert F(3, 8) + F(1, 2**9500) < F(25, 64)
    budget = F(5, 8) + F(1, 16) + F(1, 256)
    assert budget == F(177, 256)
    assert budget**2 < F(1, 2)
    assert F(9, 8) * F(1, 2**200) + F(15, 128) < F(1, 8)
    dimension_minimum_exponent = 15 + 17 * 2
    assert dimension_minimum_exponent == 49
    output = {
        "status": "all exact finite checks passed",
        "charge_square_upper": str(charge_square_upper),
        "charge_square_budget": 2**22,
        "radiation_squared_upper_coarse": "25/64 times kappa_*",
        "comparison_norm_sufficient": "1/16 times sqrt(kappa_*)",
        "total_norm_coefficient": str(budget),
        "total_squared_margin": str(F(1, 2) - budget**2),
        "relative_fourier_tail_exponent": -9533,
        "minimum_dimension": f"2^{dimension_minimum_exponent}",
        "scope": "Arithmetic certificate for an analytic coefficient-space theorem; the physical comparison and complementary source remain open.",
    }
    path = Path(__file__).resolve().parents[1] / "output" / "radiation-repair-certificate.json"
    path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
