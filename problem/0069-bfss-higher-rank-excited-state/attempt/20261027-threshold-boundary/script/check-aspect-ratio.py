"""Exact arithmetic for the batch-003 admitted longitudinal rectangle.

This certifies constants in the analytic proof, not a BFSS eigenvalue.
Run: python script/check-aspect-ratio.py
"""
import json
from fractions import Fraction as Q
from pathlib import Path


def main():
    q = 55
    pi_upper = Q(22, 7)
    charge_square_upper = Q(64**2, 2) * pi_upper**2 * (17 + Q(q**2, 16))
    assert charge_square_upper == Q(29179392, 7)
    assert charge_square_upper < 2042**2 < 2048**2
    assert Q(2042) + Q(1, 2**100) < 2048
    tail_multiplier = Q(q, 32)**3
    assert tail_multiplier < 8
    leading_radiation = Q(12, q)
    coarse_radiation = Q(9, 40)
    assert leading_radiation + Q(1, 2**9530) < coarse_radiation
    assert Q(19, 40)**2 > coarse_radiation
    total_norm = Q(19, 40) + Q(1, 5) + Q(1, 256)
    assert total_norm == Q(869, 1280)
    assert total_norm**2 < Q(1, 2)
    assert 15 + 17 * 2 == 49
    result = {
        "status": "all exact rational checks passed",
        "longitudinal_divisor": q,
        "guaranteed_dimension": "at least 2^49",
        "charge_square_upper": str(charge_square_upper),
        "original_charge_budget_square": 2048**2,
        "charge_square_margin": str(Q(2048**2) - charge_square_upper),
        "tail_multiplier_from_batch002": str(tail_multiplier),
        "leading_radiation_coefficient": str(leading_radiation),
        "coarse_radiation_squared_bound": "9/40 times kappa_*",
        "sufficient_comparison_norm": "1/5 times sqrt(kappa_*)",
        "total_norm_coefficient": str(total_norm),
        "squared_target_margin": str(Q(1, 2) - total_norm**2),
        "scope": "Coefficient-space arithmetic only; physical comparison and complementary source remain open.",
    }
    path = Path(__file__).resolve().parents[1] / "output" / "aspect-ratio-certificate.json"
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
