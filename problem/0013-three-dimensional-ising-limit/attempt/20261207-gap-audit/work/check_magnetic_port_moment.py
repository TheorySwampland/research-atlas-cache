"""Check the all-order visit bound on every observed subset of the free square."""

from fractions import Fraction
from math import comb

from check_four_point_port import FULL, SITE, root_law, spin_moment


def single_spin_cumulants(order):
    values = [0, 1]
    for half_order in range(2, order + 1):
        other_slots = 2 * half_order - 2
        values.append(sum(
            comb(other_slots, n) * values[(n + 1) // 2] * values[(other_slots - n + 1) // 2]
            for n in range(1, other_slots, 2)
        ))
    return values


def main():
    order = 8
    k = single_spin_cumulants(order + 1)
    cases = 0
    for endpoint in SITE:
        initial = [spin_moment((s, endpoint)) for s in SITE]
        laws = [root_law(a, endpoint, 0, 0, True) for a in SITE]
        for observed in range(1, FULL + 1):
            sites = [z for z in SITE if observed & (1 << z)]
            chain = initial
            for n in range(1, order + 1):
                chain = [sum(spin_moment((a, z)) * chain[z] for z in sites) for a in SITE]
                for a, law in enumerate(laws):
                    moment = sum(
                        weight * (component & observed).bit_count() ** n
                        for component, weight in law.items()
                    )
                    bound = Fraction(k[n + 1], 2**n) * chain[a]
                    assert moment <= bound
                    if n == 1:
                        assert moment == bound
                    cases += 1
    print(f"{cases} exact visit bounds through order {order}; all first moments agree.")


if __name__ == "__main__":
    main()
