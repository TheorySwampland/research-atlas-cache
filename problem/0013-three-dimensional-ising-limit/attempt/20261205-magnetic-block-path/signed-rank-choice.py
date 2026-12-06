"""Exact one-step magnetic training on the two-corner four-colour fixture."""

from fractions import Fraction
from itertools import product


def check():
    t = Fraction(1, 5)
    population = []
    for edges in product((False, True), repeat=4):
        n = sum(edges)
        mass = t**n * (1 - t) ** (4 - n)
        witness = int(all(edges[:2]) or all(edges[2:]))
        repeated = int(all(edges))
        population.append((mass, witness, repeated))

    x = sum(mass * witness for mass, witness, _ in population)
    p = sum(mass * event for mass, _, event in population)
    px = sum(mass * witness * event for mass, witness, event in population) / x
    assert (x, p, px) == (Fraction(49, 625), Fraction(1, 625), Fraction(1, 49))

    def endpoint(boost):
        tilted = [
            (mass * (1 + event if boost else 2 - event), witness)
            for mass, witness, event in population
        ]
        return sum(mass * witness for mass, witness in tilted) / sum(mass for mass, _ in tilted)

    up, down = endpoint(True), endpoint(False)
    expected = x * (1 + (px - p) ** 2 / ((1 + p) * (2 - p)))
    source_calibrated = sum(
        mass * witness / x * ((1 + event) * up + (2 - event) * down) / 3
        for mass, witness, event in population
    )
    assert source_calibrated == expected > x

    # B=1. A successful unweighted proposal has the exact source-biased law.
    # On failure the indicator is supplied by a fresh unweighted proposal.
    with_fallback = Fraction()
    for source_mass, witness, source_event in population:
        for backup_mass, _, backup_event in population:
            event = source_event if witness else backup_event
            with_fallback += source_mass * backup_mass * (
                (1 + event) * up + (2 - event) * down
            ) / 3
    assert with_fallback == x + x * (expected - x)
    print(f"source training gain {expected / x - 1}")
    print(f"one proposal gain {with_fallback / x - 1}")


if __name__ == "__main__":
    check()
