"""Exact covariance comparisons for all sitewise signs and all subdomains of a free square."""

from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement, product
from math import prod


SITES = range(4)
# Boltzmann factors exp(2J) for an aligned bond, and exp(2|u|) for a positive spin.
BONDS = ((0, 1, 2), (1, 2, 3), (2, 3, 4), (3, 0, 5))
FIELD_ODDS = (2, 3, 4, 5)
FULL = (1 << len(SITES)) - 1
PAIRS = tuple(combinations_with_replacement(SITES, 2))


@cache
def moments(domain, signs):
    sites = [i for i in SITES if domain & (1 << i)]
    total = 0
    first = [0] * len(SITES)
    second = [0] * len(PAIRS)
    for values in product((-1, 1), repeat=len(sites)):
        spin = dict(zip(sites, values))
        weight = prod(q for i, j, q in BONDS if i in spin and j in spin and spin[i] == spin[j])
        weight *= prod(FIELD_ODDS[i] for i in sites if spin[i] == signs[i])
        total += weight
        for i in sites:
            first[i] += weight * spin[i]
        for k, (i, j) in enumerate(PAIRS):
            second[k] += weight * spin.get(i, 0) * spin.get(j, 0)
    covariance = [
        Fraction(total * second[k] - first[i] * first[j], total**2)
        for k, (i, j) in enumerate(PAIRS)
    ]
    return total, covariance


def main():
    zeros = (0,) * len(SITES)
    _, g0 = moments(FULL, zeros)
    _, g_aligned_full = moments(FULL, (1,) * len(SITES))
    count = 0
    for signs in product((-1, 0, 1), repeat=len(SITES)):
        aligned = tuple(abs(x) for x in signs)
        z_signed, g_signed = moments(FULL, signs)
        z_aligned, g_aligned = moments(FULL, aligned)
        for lo, mid, hi, zero in zip(g_aligned_full, g_aligned, g_signed, g0):
            assert lo <= mid <= hi <= zero
            count += 1
        for domain in range(FULL + 1):
            # The spin-independent factors in Z are equal for the two sign maps.
            zd_signed, _ = moments(domain, signs)
            zd_aligned, _ = moments(domain, aligned)
            assert zd_aligned * z_signed <= zd_signed * z_aligned
    print(f"{count} covariance comparisons and {3**len(SITES) * (FULL + 1)} partition comparisons passed.")


if __name__ == "__main__":
    main()
