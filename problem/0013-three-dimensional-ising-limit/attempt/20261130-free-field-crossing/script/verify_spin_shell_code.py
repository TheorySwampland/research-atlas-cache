"""Finite spin and padding checks. Run with uv run --no-project python."""

from collections import Counter
from itertools import combinations_with_replacement
import json
import math


def spin_multiplicity(magnetic):
    return {j: magnetic[j]-magnetic[j+1] for j in range(max(magnetic, default=0)+1)
            if magnetic[j] > magnetic[j+1]}


def magnetic_shells(max_weight, first_level=0):
    """Independent Euler product, retaining each oscillator's J_z."""
    shells = [Counter() for _ in range(max_weight+1)]
    shells[0][0] = 1
    for ell in range(first_level, (max_weight+1)//2):
        w = 2*ell+1
        for m in range(-ell, ell+1):
            for energy in range(w, max_weight+1):
                for n, count in shells[energy-w].items():
                    shells[energy][n+m] += count
    return [spin_multiplicity(s) for s in shells]


def coupled_shells(max_weight, first_level=0):
    """Construct each symmetric power at one level and tensor its irreps."""
    shells = [Counter() for _ in range(max_weight+1)]
    shells[0][0] = 1
    for ell in range(first_level, (max_weight+1)//2):
        w = 2*ell+1
        powers = []
        for n in range(max_weight//w+1):
            states = combinations_with_replacement(range(-ell, ell+1), n)
            powers.append(spin_multiplicity(Counter(map(sum, states))))
        out = [Counter() for _ in range(max_weight+1)]
        for energy, prior in enumerate(shells):
            for n, current in enumerate(powers[:(max_weight-energy)//w+1]):
                for j, old_count in prior.items():
                    for s, new_count in current.items():
                        for target in range(abs(j-s), j+s+1):
                            out[energy+n*w][target] += old_count*new_count
        shells = out
    return shells


def main():
    cutoff = 31
    full = coupled_shells(cutoff)
    bulk = coupled_shells(cutoff, first_level=2)
    assert full == magnetic_shells(cutoff)
    assert bulk == magnetic_shells(cutoff, first_level=2)

    injections = 0
    for e, spins in enumerate(bulk):
        for source, count in spins.items():
            for target in range(cutoff//2+1):
                cost = 3*abs(target-source)
                for total in range(e+cost, cutoff+1):
                    assert full[total][target] >= count
                    injections += 1

    b = math.log2(10)/2 - 1
    alpha = (2**(2/3)-1)/b
    checked = 0
    for ie in range(101):
        x = ie/100
        for ij in range(ie+1):
            z = ij/100
            y = max(0.0, x*x-z*z)**(1/3)
            cost = max(alpha, y) + b*min(alpha, y)
            assert cost <= ((1+x)**2-z*z)**(1/3)+1e-12
            checked += 1

    record = [{"doubled_energy": e, "dimension": sum((2*j+1)*n for j, n in full[e].items()),
               "scalar_multiplicity": full[e][0], "largest_spin": max(full[e])}
              for e in (10, 20, 30)]
    print(json.dumps({"status": "pass", "doubled_energy_cutoff": cutoff,
                      "independent_character_comparisons": 2*(cutoff+1),
                      "padding_injections_checked": injections,
                      "entropy_inequality_grid_checks": checked,
                      "finite_shell": record}, indent=2))


if __name__ == "__main__":
    main()
