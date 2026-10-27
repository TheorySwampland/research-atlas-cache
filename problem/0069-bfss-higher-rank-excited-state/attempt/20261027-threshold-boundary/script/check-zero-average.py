"""Exact arithmetic for the zero-average radiation theorem (cache batch 004).

Run from the attempt directory:
    UV_CACHE_DIR=/tmp/bfss-0069-uv-cache uv run --offline python script/check-zero-average.py
This checks constants and exponent bookkeeping, not a BFSS eigenvalue or PDE proof.
"""
from fractions import Fraction as F
import json
from pathlib import Path


def main() -> None:
    pi_upper = F(22, 7)
    assert pi_upper**2 < 10
    assert 2 * pi_upper**2 < 25
    # Near-carrier identity: |q-v|^2 <= (4u^2 + t^2)/v^2,
    # where u=(q^2+t-v^2)/2, t=|xi'|^2, q+v >= 3v/2.
    assert F(8) / F(9, 4) <= 4
    assert F(2) / F(9, 4) <= 1
    assert (F(3, 2)**2 - F(1, 2)**2) / 2 == 1
    # Exact mean-zero moment integral on [-b/2,b/2] is b^3/12.
    assert (F(1, 2)**3 - F(-1, 2)**3) / 3 == F(1, 12)
    # Longitudinal Fourier tail and all six Weyl cross terms.
    assert F(1024, 9) * pi_upper < 2**9
    assert 5 * 2**9 < 2**12
    assert 6 * 2**12 < 2**15
    # log(2p) <= 2 sqrt(p), p>=2, and sqrt(p)>=4/3 give
    # s <= 2^40 sqrt(p), hence N^2 <= 16 sqrt(p).
    assert F(4, 3)**2 < 2
    assert 3 * 2**38 + 16 < 2**40
    assert 1 + 17 * 10 * 16 < 2**12
    assert 12 < 2**4
    assert F(2 * 4828, 3) >= 3218
    curvature_exponent = 4 + 12 - 3218
    assert curvature_exponent == -3202
    # First contribution: 6 zeta^2 b^3 / v, divided by kappa_*.
    off_shell_exponent = 3 - 39000 + 3 * 4829 + 14672
    assert off_shell_exponent == -9838
    # Longitudinal Fourier tail: N^3 <= 64 p^(3/4), M>=p/2.
    tail_exponent = 15 - 9750 - 3 * 4829 + 2 + 6 + 14672
    assert tail_exponent == -9542
    exponents = [off_shell_exponent, curvature_exponent, tail_exponent]
    relative_total = sum(F(1, 2**(-a - 3200)) for a in exponents)
    assert relative_total < 1
    assert 15 + 1 + 17 * 2 == 50
    # Radiation norm < 2^-1600 sqrt(kappa_*) <= sqrt(kappa_*)/1024.
    assert 1600 > 10
    norm_budget = F(7, 10) + F(1, 1024) + F(1, 256)
    assert norm_budget == F(3609, 5120)
    norm_margin = F(1, 2) - norm_budget**2
    assert norm_margin == F(82319, 26214400) > 0
    # The alternative two-channel spectral-window criterion.
    spectral_bound = F(1, 4) + F(4, 25)
    assert spectral_bound == F(41, 100) < F(49, 100)
    # Rational three-coordinate check of the exact orthogonal Gram identity.
    # H=diag(2,3,1), W embeds the first two coordinates, E=1, zeta=1/10,
    # T=(1,0), U=(3/5,0,4/5). This is algebra only, not BFSS data.
    m_free = F(1, 101)
    direct = F(4, 25) * m_free + F(16, 25)
    in_channel = F(4, 25) * m_free
    leakage = F(16, 25)
    assert direct == in_channel + leakage
    result = {
        "status": "all exact arithmetic checks passed",
        "guaranteed_dimension": "at least 2^50",
        "relative_power_of_two_bound": "2^-3200 times kappa_* times p^-1/2",
        "relative_component_exponent": {
            "off_shell": off_shell_exponent,
            "curvature_and_transverse_tail": curvature_exponent,
            "longitudinal_tail": tail_exponent,
        },
        "sufficient_physical_comparison_norm": "7/10 times sqrt(kappa_*)",
        "total_norm_coefficient": str(norm_budget),
        "squared_target_margin": str(norm_margin),
        "spectral_window_squared_bound": str(spectral_bound),
        "orthogonal_gram_test": "passed with exact rational spectral multipliers",
        "scope": "Constant and algebra checks only; no physical comparison, core nonzero margin, or BFSS eigenvalue certified.",
    }
    destination = Path(__file__).resolve().parents[1] / "output" / "zero-average-certificate.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
