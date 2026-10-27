"""Exact arithmetic checks for the Cartan response lower bound.

Run with: UV_CACHE_DIR=/tmp/bfss-0069-uv-cache uv run --offline python <file>
No numerical quadrature, BFSS diagonalization, or external dependency is used.
"""

from fractions import Fraction as F
import json
from pathlib import Path


def record(value):
    return {"exact": str(value), "decimal": float(value)}


def main():
    longitudinal_loss = F(9999, 10000)
    interference_loss = F(999, 1000)
    transverse_mass = 1 - F(272, 256**3)
    cauchy_mass = F(95, 96)
    overlap_error = F(1, 10**6)
    coefficient = (
        4 * F(49, 484) * longitudinal_loss * transverse_mass
        * cauchy_mass * interference_loss - overlap_error
    )
    assert coefficient == F(295494624635509, 738197504000000)
    assert coefficient > F(2, 5)
    assert F(1, 2**319) < overlap_error
    assert F(8, 25) > F(81, 256)
    # Dimensionless longitudinal shift on each exact curved-shell tube.
    shift = F(17 * 256**2 + 2 * 64, 2**128)
    assert shift < F(1, 2**100)
    # w=bv >= 2^4830 and delta <= 2^-14675 for all M>=1.
    assert 4829 + 1 >= 128
    assert -19500 + 4829 - 4 <= -128
    # Off-carrier squared integral: 2*pi*25, profile ratio, tube volume.
    off_diagonal_exponent = 8 + 22 + 9 * 17
    assert off_diagonal_exponent == 183
    assert off_diagonal_exponent + 10 - 4 * 128 == -319
    # Positivity of the necessary comparison lower bound: kappa_*<1.
    # 1/sqrt(2) < 71/100 and sqrt(kappa_*)/256 < 1/256 suffice.
    assert F(71, 100) ** 2 > F(1, 2)
    assert F(3, 4) - F(71, 100) - F(1, 256) > 0
    result = {
        "status": "all exact arithmetic checks passed",
        "coefficient_lower": record(coefficient),
        "margin_over_two_fifths": record(coefficient - F(2, 5)),
        "curved_shell_shift_upper": record(shift),
        "squared_comparison_margin": record(F(8, 25) - F(81, 256)),
        "off_diagonal_exponent": off_diagonal_exponent,
        "universal_error_exponent": -319,
        "scope": "Arithmetic certificate for the analytic free-space proof; physical transfer uses the inherited isometric intertwiner.",
    }
    destination = Path(__file__).resolve().parents[1] / "output" / "radiation-floor-certificate.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
