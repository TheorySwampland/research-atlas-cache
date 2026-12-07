"""Enumerate all current support pairs and all spins of one free square using rational weights."""

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import prod
from random import Random

EDGE = ((0, 1), (1, 3), (3, 2), (2, 0))
SITE = range(4)
FULL = (1 << len(SITE)) - 1


def component(mask, start):
    reached = 1 << start
    while True:
        previous = reached
        for edge, (left, right) in enumerate(EDGE):
            ends = (1 << left) | (1 << right)
            if mask & (1 << edge) and reached & ends:
                reached |= ends
        if previous == reached:
            return reached


ROOT = [[component(mask, site) for site in SITE] for mask in range(16)]


def supports():
    # At exp(J)=5/4, the empty, positive-even, and odd integer sums have ratio 40:1:9.
    mass = defaultdict(lambda: defaultdict(int))
    for statuses in product(range(3), repeat=len(EDGE)):
        support = 0
        boundary = 0
        for edge, (status, (left, right)) in enumerate(zip(statuses, EDGE)):
            if status:
                support |= 1 << edge
            if status == 2:
                boundary ^= (1 << left) ^ (1 << right)
        mass[boundary][support] += prod((40, 1, 9)[status] for status in statuses)
    return mass


SUPPORTS = supports()
VACUUM_Z = sum(SUPPORTS[0].values())


@lru_cache(None)
def spin_weight(domain):
    sites = [site for site in SITE if domain & (1 << site)]
    edges = [(a, b) for a, b in EDGE if a in sites and b in sites]
    states = []
    for assignment in product((-1, 1), repeat=len(sites)):
        spin = dict(zip(sites, assignment))
        weight = prod(25 if spin[a] == spin[b] else 16 for a, b in edges)
        states.append((weight, spin))
    return states


@lru_cache(None)
def spin_moment(marks, domain=FULL):
    if any(not domain & (1 << site) for site in marks):
        return Fraction(0)
    states = spin_weight(domain)
    numerator = sum(weight * prod(spin[site] for site in marks) for weight, spin in states)
    return Fraction(numerator, sum(weight for weight, _ in states))


def pairings(a, b, c, d):
    return ((a, b, c, d), (a, c, b, d), (a, d, b, c))


@lru_cache(None)
def defect(a, b, c, d):
    wick = sum(spin_moment((i, j)) * spin_moment((k, l)) for i, j, k, l in pairings(a, b, c, d))
    return wick - spin_moment((a, b, c, d))


@lru_cache(None)
def root_law(a, p, q, r, vacuum):
    red_source = (1 << a) ^ (1 << p)
    blue_source = 0 if vacuum else (1 << q) ^ (1 << r)
    counts = defaultdict(int)
    for red, red_mass in SUPPORTS[red_source].items():
        for blue, blue_mass in SUPPORTS[blue_source].items():
            counts[ROOT[red | blue][a]] += red_mass * blue_mass
    return {mask: Fraction(weight, VACUUM_Z**2) for mask, weight in counts.items()}


def check_marked_site_identity():
    for a, b, c, d in product(SITE, repeat=4):
        connected_mass = []
        deficits = [Fraction(0) for _ in SITE]
        for _, p, q, r in pairings(a, b, c, d):
            augmented = root_law(a, p, q, r, True)
            physical = root_law(a, p, q, r, False)
            connected_mass.append([
                sum(mass for mask, mass in physical.items() if mask & (1 << q) and mask & (1 << x))
                for x in SITE
            ])
            total_deficit = Fraction(0)
            for mask, mass in augmented.items():
                loss = spin_moment((q, r)) - spin_moment((q, r), FULL ^ mask)
                total_deficit += mass * loss
                for x in SITE:
                    if mask & (1 << x):
                        deficits[x] += mass * loss
            assert 2 * total_deficit == defect(a, b, c, d)
        assert connected_mass[0] == connected_mass[1] == connected_mass[2]
        for x in SITE:
            assert deficits[x] == connected_mass[0][x] + spin_moment((a, x)) * defect(x, b, c, d)
    print("1024 local balance identities; deletion weights, all pairings, and repeated marks included")


def check_two_visits():
    for a, p, x, y in product(SITE, repeat=4):
        mass = sum(
            weight for mask, weight in root_law(a, p, 0, 0, True).items()
            if mask & (1 << x) and mask & (1 << y)
        )
        bound = spin_moment((x, y)) * (
            spin_moment((a, x)) * spin_moment((y, p))
            + spin_moment((a, y)) * spin_moment((x, p))
        )
        assert mass <= bound
    print("256 two-visit bounds for the same integer current plus vacuum")


def window_moment(left, right):
    return sum(left[a] * right[b] * spin_moment((a, b)) for a, b in product(SITE, repeat=2))


def window_defect(windows):
    return sum(
        prod(window[site] for window, site in zip(windows, marks)) * defect(*marks)
        for marks in product(SITE, repeat=4)
    )


def check_port_bound():
    unit = [tuple(int(i == x) for i in SITE) for x in SITE]
    windows = unit + [(1, 1, 2, 0), (0, 1, 3, 2), (2, 3, 1, 1)]
    rng = Random(18519)
    for _ in range(64):
        new, old, b, c, d = (rng.choice(windows) for i in range(5))
        charges = []
        for active, other1, other2 in ((b, c, d), (c, b, d), (d, b, c)):
            cost = sum(
                old[y] * window_moment(old, unit[y]) * window_moment(active, unit[y])
                / window_moment(new, unit[y]) for y in SITE
            )
            charges.append(cost * window_moment(other1, other2))
        source_defect = window_defect((old, b, c, d))
        target_defect = window_defect((new, b, c, d))
        # Lower bound each square root by a rational at 40 binary fractional bits.
        from math import isqrt
        scale = 1 << 40
        roots = [Fraction(isqrt((v.numerator * scale**2) // v.denominator), scale) for v in charges]
        assert target_defect * sum(roots)**2 >= source_defect**2
    print("64 mixed-window and single-site transfers verified with rational lower enclosures")

if __name__ == "__main__":
    check_marked_site_identity()
    check_two_visits()
    check_port_bound()
