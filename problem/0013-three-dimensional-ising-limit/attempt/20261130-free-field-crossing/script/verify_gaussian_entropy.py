"""Check long and short scalar jet Grams and finite Gaussian rank counts."""

from collections import Counter
from fractions import Fraction
from math import comb
import json

import sympy as sp


def angular_eigenvalue(delta, ell, k):
    return (sp.rf(delta, ell+k)*sp.rf(delta-sp.Rational(1, 2), k)
            / (sp.rf(sp.Rational(3, 2), ell+k)*sp.factorial(k)))


def check_kernel():
    x = sp.symbols("x")
    checks = 0
    floors = 0
    for dimension in [sp.Rational(1, 2), sp.Rational(101, 200),
                      sp.Rational(3, 4), sp.Rational(5, 4), sp.Integer(2)]:
        for n in range(13):
            expansion = 0
            dimension_at_level = 0
            for k in range(n//2+1):
                ell = n-2*k
                coeff = angular_eigenvalue(dimension, ell, k)
                expansion += (2*ell+1)*coeff*sp.legendre(ell, x)
                if coeff > 0:
                    dimension_at_level += 2*ell+1
                if dimension > sp.Rational(1, 2):
                    level_cap = max(n, 1)
                    assert coeff >= min(1, dimension-sp.Rational(1, 2))/(
                        (2*level_cap+1)*level_cap)
                    floors += 1
            expected_dimension = 2*n+1 if dimension == sp.Rational(1, 2) else comb(n+2, 2)
            assert dimension_at_level == expected_dimension
            assert sp.expand(expansion-sp.gegenbauer(n, dimension, x)) == 0
            checks += 1
    return checks, floors


def check_branch():
    checks = 0
    for short in (False, True):
        old = Counter()
        for n in range(22):
            spins = [n] if short else range(n, -1, -2)
            weights = Counter(m for ell in spins for m in range(-ell, ell+1))
            for m in range(-n, n+1):
                expected = int(abs(m) == n) if short else int((n-abs(m)) % 2 == 0)
                assert weights[m]-old[m] == expected
                checks += 1
            old = weights
    return checks


def count_by_level(delta_numerator, denominator, energy, p):
    """Group the oscillators of equal energy and use stars and bars."""
    count = Counter({(0, 0): 1})
    for n in range((energy-delta_numerator)//denominator+1):
        unit = n*denominator + delta_numerator
        modes = comb(n+2, 2)
        done = Counter()
        for (e, k), size in count.items():
            for add in range(min((energy-e)//unit, p-k)+1):
                done[e+add*unit, k+add] += size*comb(modes+add-1, add)
        count = done
    return count


def count_by_mode(delta_numerator, denominator, energy, p):
    """Multiply one oscillator factor at a time, with two cutoffs."""
    table = [[0]*(energy+1) for _ in range(p+1)]
    table[0][0] = 1
    for n in range((energy-delta_numerator)//denominator+1):
        unit = n*denominator + delta_numerator
        for _ in range(comb(n+2, 2)):
            for k in range(1, p+1):
                for e in range(unit, energy+1):
                    table[k][e] += table[k-1][e-unit]
    return table


def state_count():
    samples = []
    for delta in [Fraction(3, 4), Fraction(5, 4), Fraction(2)]:
        energy = 14*delta.denominator
        particles = 3
        grouped = count_by_level(delta.numerator, delta.denominator,
                                 energy, particles)
        by_mode = count_by_mode(delta.numerator, delta.denominator,
                                energy, particles)
        assert all(grouped[e, p] == by_mode[p][e]
                   for e in range(energy+1) for p in range(particles+1))
        max_level = (energy//particles-delta.numerator)//delta.denominator
        modes = comb(max_level+3, 3)
        distinct = comb(modes, particles)
        exact_p = sum(grouped[e, particles] for e in range(energy+1))
        assert distinct <= exact_p
        samples.append({"delta": str(delta), "energy_cutoff": 14, "order": particles,
                        "distinct_mode_minor": distinct, "exact_order_rank": exact_p,
                        "rank_up_to_order": sum(grouped.values())})
    return samples


if __name__ == "__main__":
    kernel, floors = check_kernel()
    print(json.dumps({"status": "pass", "radial_polynomial_identities": kernel,
                      "positive_jet_floors": floors, "branching_coefficients": check_branch(),
                      "finite_rank": state_count()}, indent=2))
