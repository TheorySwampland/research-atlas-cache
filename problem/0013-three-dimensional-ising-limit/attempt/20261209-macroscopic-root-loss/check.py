"""Exact spin and current checks for the variance-weighted radius and (16)."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import prod


# Each edge stores its endpoints and the numerator and denominator of exp(J).
SITES = ((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (2, 0, 0))
EDGES = ((0, 1, 3, 2), (1, 2, 4, 3), (2, 3, 5, 4),
         (3, 0, 3, 2), (1, 4, 7, 5))
WINDOW = (0, 1, 2, 3)
FULL = (1 << len(SITES)) - 1


@cache
def spin_moment(domain, first, second):
    """A missing endpoint gives zero, including two equal missing endpoints."""
    if not (domain & (1 << first) and domain & (1 << second)):
        return Fraction(0)
    partition = numerator = 0
    for spins in product((-1, 1), repeat=len(SITES)):
        weight = prod(p * p if spins[i] == spins[j] else q * q
                      for i, j, p, q in EDGES
                      if domain & (1 << i) and domain & (1 << j))
        partition += weight
        numerator += spins[first] * spins[second] * weight
    return Fraction(numerator, partition)


@cache
def variance(domain):
    return sum(spin_moment(domain, a, b) for a in WINDOW for b in WINDOW)


@cache
def current_table(domain=FULL):
    """Sum exact current weights by source parity and occupied edge set."""
    table = defaultdict(lambda: defaultdict(int))
    edge_states = [range(3) if domain & (1 << i) and domain & (1 << j) else (0,)
                   for i, j, _, _ in EDGES]
    for states in product(*edge_states):
        sources = occupied = 0
        weight = 1
        for index, (state, (i, j, p, q)) in enumerate(zip(states, EDGES)):
            # Common denominator 2pq for 1, cosh(J)-1 and sinh(J).
            weight *= (2 * p * q, (p - q) ** 2, p * p - q * q)[state]
            if state:
                occupied |= 1 << index
            if state == 2:
                sources ^= (1 << i) ^ (1 << j)
        table[sources][occupied] += weight
    return table


@cache
def component(occupied, start, domain=FULL):
    reached = domain & (1 << start)
    while True:
        previous = reached
        for index, (i, j, _, _) in enumerate(EDGES):
            ends = (1 << i) | (1 << j)
            if occupied & (1 << index) and domain & ends == ends and reached & ends:
                reached |= ends
        if reached == previous:
            return reached


def shell(root, radius):
    selected = 0
    for z, point in enumerate(SITES):
        distance = max(abs(a - b) for a, b in zip(point, SITES[root]))
        if radius <= distance < 2 * radius:
            selected |= 1 << z
    return selected


@cache
def empty_partition(domain):
    # Common denominator across domains, including the zero state of cut bonds.
    return sum(current_table(domain)[0].values())


def erased_reports(domain, pins):
    vacuum = current_table(domain)[0]
    reports = defaultdict(int)
    for first, first_weight in vacuum.items():
        for second, second_weight in vacuum.items():
            erased = 0
            for z in range(len(SITES)):
                if pins & (1 << z):
                    erased |= component(first | second, z, domain)
            reports[erased] += first_weight * second_weight
    return reports


def check_two_holes():
    comparisons = strict = 0
    for fixed_hole in range(1, FULL + 1):
        domain = FULL ^ fixed_hole
        for pins in range(FULL + 1):
            if pins & fixed_hole:
                continue
            coefficients = {}
            for erased, weight in erased_reports(domain, pins).items():
                survival = Fraction(weight, empty_partition(domain) ** 2)
                interaction = Fraction(empty_partition(FULL ^ erased) * empty_partition(domain),
                                       empty_partition(FULL) * empty_partition(domain ^ erased))
                assert 0 < interaction <= 1
                coefficients[erased] = survival * interaction
            for a in range(len(SITES)):
                for b in range(a, len(SITES)):
                    before = spin_moment(FULL, a, b) - spin_moment(domain, a, b)
                    after = sum(coefficient * (spin_moment(FULL ^ erased, a, b)
                                                - spin_moment(domain ^ erased, a, b))
                                for erased, coefficient in coefficients.items())
                    assert before >= after
                    strict += before > after
                    comparisons += 1
    assert strict > 0
    print(f"two-hole comparison: {comparisons} exact checks, {strict} strict")


def main():
    table = current_table()
    vacuum = table[0]
    partition = sum(vacuum.values())
    full_variance = variance(FULL)
    leg = {x: sum(spin_moment(FULL, x, a) for a in WINDOW) for x in WINDOW}
    assert sum(leg.values()) == full_variance

    for a in range(len(SITES)):
        for b in range(len(SITES)):
            sources = (1 << a) ^ (1 << b)
            assert Fraction(sum(table[sources].values()), partition) == spin_moment(FULL, a, b)

    @cache
    def cut_weight(first_flow, cluster):
        # The factor G(a,b) cancels the normalizing source partition.
        residual = FULL ^ cluster
        total = 0
        for a in WINDOW:
            for b in WINDOW:
                for third_flow, weight in table[(1 << a) ^ (1 << b)].items():
                    reachable = component(first_flow | third_flow, a, residual)
                    if not reachable & (1 << b):
                        total += weight
        return total

    joint = [Fraction(0), Fraction(0)]
    for x in WINDOW:
        vacuum_root = defaultdict(int)
        for first, first_weight in vacuum.items():
            for second, second_weight in vacuum.items():
                vacuum_root[component(first | second, x)] += first_weight * second_weight
        losses = {c: full_variance - variance(FULL ^ c) for c in vacuum_root}
        assert sum(weight * losses[c] for c, weight in vacuum_root.items()) == partition**2 * leg[x]**2

        for radius in (1, 2):
            target = shell(x, radius)
            direct = sum((weight * losses[c] for c, weight in vacuum_root.items()
                          if c & target), Fraction(0)) / partition**2
            cut = Fraction(0)
            for z in range(len(SITES)):
                if not target & (1 << z):
                    continue
                tagged = table[(1 << x) ^ (1 << z)]
                for first, first_weight in tagged.items():
                    for second, second_weight in tagged.items():
                        c = component(first | second, x)
                        visits = (c & target).bit_count()
                        cut += Fraction(first_weight * second_weight * cut_weight(first, c), visits)
            assert cut / partition**3 == direct
            joint[radius - 1] += direct / (leg[x] * full_variance)
    assert 0 < joint[1] < joint[0] < 1
    for radius, probability in enumerate(joint, 1):
        print(f"radius >= {radius}: {float(probability):.10f} (two exact fractions agree)")
    check_two_holes()


if __name__ == "__main__":
    main()
