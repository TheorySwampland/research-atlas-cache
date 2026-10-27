"""Exact checks for cache batch 005: frozen-input energy selection.

Run with uv run --offline python script/check-energy-selection.py.
The finite diagonal example tests only the operator algebra and certificate.
It is not a BFSS eigenvalue, resolvent computation, or validation of inherited PDE input.
"""

from fractions import Fraction as F
import json
from pathlib import Path


def main() -> None:
    pi_upper = F(22, 7)
    base_charge = 192 * pi_upper / 2**18
    assert base_charge == F(33, 14336)
    assert base_charge + F(1, 2**120) < F(1, 384)
    assert F(1, 384) + F(1, 192) == F(1, 128)
    assert F(3, 8) > F(1, 4)  # sqrt(1/2)+sqrt(3/4)>3/2
    assert 20 - 6 - 4835 == -4821  # interval stays in [M/2,M]
    assert -19500 + 4841 + 14672 == 13
    ratio = F(2**13, 2**20)
    assert ratio == F(1, 128)
    average_joint = 2 * pi_upper * ratio
    good_fraction = 1 - 10 * average_joint
    assert good_fraction == F(57, 112) > F(1, 2)
    assert good_fraction - F(1, 2) == F(1, 112)
    assert F(1, 10) / F(1, 5) == F(1, 2)
    assert 15 + 18 * 2 - 1 == 50
    assert F(2, 5) < F(7, 10)**2
    assert F(9, 20)**2 > F(1, 5)
    weak = F(8, 7) * (F(9, 20) + F(1, 256))
    central = F(4, 3) * (F(9, 20) + F(1, 256) + F(1, 512))
    assert weak == F(83, 160) and weak**2 < F(1, 2)
    assert central == F(389, 640) and central**2 < F(1, 2)
    assert -23628 + 7336 == -16292 < -9
    stable_comparison = F(13, 20) + F(1, 32)
    assert F(13, 20)**2 > F(2, 5)
    assert stable_comparison == F(109, 160) < F(7, 10)
    stable_weak = F(8, 7) * (F(9, 20) + F(1, 64) + F(1, 256))
    stable_central = F(4, 3) * (F(9, 20) + F(1, 64) + F(1, 256) + F(1, 512))
    assert stable_weak == F(601, 1120) and stable_weak**2 < F(1, 2)
    assert stable_central == F(1207, 1920) and stable_central**2 < F(1, 2)
    assert -19500 - 7336 - 6 == -26842
    assert ratio / 64 == F(1, 8192) < F(1, 4)

    # Synthetic finite diagonal response; all operations below are rational.
    h = list(map(F, [F(1, 50), F(1, 4), F(1, 2), 1, 2, 3, 4, 5]))
    k = list(map(F, [F(1, 3), F(1, 5), F(2, 3), F(4, 3), F(5, 3), F(7, 3), 3, 4]))
    zeta, kappa = F(1, 1000), F(1, 100)
    multiplier = lambda t: zeta**2 / (t*t + zeta**2)
    exact = [multiplier(a) + multiplier(b) for a, b in zip(h, k)]
    d = len(exact)
    assert sum(exact) <= kappa*d/10
    selected = [j for j, value in enumerate(exact) if value <= kappa/5]
    assert len(selected) >= d//2
    assert multiplier(F(0)) == 1  # a spectral atom is never removed

    # Approximate global resolvent columns have real perturbation epsilon.
    epsilon, eta, size_bound = F(1, 10**9), F(1, 10**7), F(2)
    def approximate_squared(t: F) -> F:
        denominator = t*t + zeta**2
        return (zeta*(t/denominator + epsilon))**2 + (zeta*zeta/denominator)**2
    approximate = [approximate_squared(a) + approximate_squared(b) for a, b in zip(h, k)]
    residual_squared = [epsilon**2*(a*a + b*b + 2*zeta*zeta) for a, b in zip(h, k)]
    assert max(residual_squared) <= eta**2
    assert max(approximate) <= size_bound**2
    gram_error = 2*size_bound*eta + eta**2
    assert all(abs(a-b) <= gram_error for a, b in zip(exact, approximate))
    certified = [j for j, value in enumerate(approximate) if value + gram_error <= kappa/5]
    assert len(certified) >= d//2
    assert all(exact[j] <= kappa/5 for j in certified)

    result = {
        "status": "all exact rational checks passed",
        "fixed_charge_coefficient_upper": str(base_charge),
        "fixed_charge_margin_before_correction": str(F(1,384)-base_charge),
        "zeta_over_window_times_kappa_upper": str(ratio),
        "good_energy_fraction_lower": str(good_fraction),
        "retained_coefficient_fraction": "at least 1/2",
        "guaranteed_dimension": "at least 2^50",
        "comparison_squared_bound": "2/5 times kappa_* on selected input",
        "normalized_weak_source_norm_coefficient": str(weak),
        "normalized_central_source_norm_coefficient": str(central),
        "stable_interval_half_width": "2^-26842 sqrt(M) p^-7",
        "stable_comparison_norm_coefficient": str(stable_comparison),
        "stable_normalized_weak_coefficient": str(stable_weak),
        "stable_normalized_central_coefficient": str(stable_central),
        "finite_diagonal_test_dimension": d,
        "finite_diagonal_selected_dimension": len(selected),
        "finite_residual_certified_dimension": len(certified),
        "scope": "Constant and synthetic operator-algebra checks only. No BFSS good energy, selected basis, physical resolvent, core amplitude, or eigenvalue was numerically computed."
    }
    path = Path(__file__).resolve().parents[1] / "output" / "energy-selection-certificate.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
