"""Exact rational separated four-point gain on the periodic 4×2×2 tube."""

from fractions import Fraction
from itertools import combinations
from math import comb, prod


def pairing_sum(correlations: list[Fraction]) -> Fraction:
    """Pair order is 12, 13, 14, 23, 24, 34."""
    return sum(correlations[i] * correlations[5 - i] for i in range(3))


def main() -> None:
    vertices = range(16)
    probes = (0, 7, 8, 15)
    pivot, right, left = 11, 15, 7
    pairs = tuple(combinations(probes, 2))
    # Index (x, y, z) by 4x+2y+z. Each transverse pair occurs twice.
    bonds = [(i, j) for i in vertices for j in ((i + 4) % 16, i ^ 2, i ^ 1)]
    fugacity = Fraction(25, 16)  # e^(2 beta)
    weights = [25**s * 16 ** (len(bonds) - s) for s in range(len(bonds) + 1)]

    partition = 0
    four = 0
    four_d = 0
    mean_d = 0
    two = [0] * len(pairs)
    two_d_by_satisfied = [[0] * len(weights) for _ in pairs]
    for config in range(1 << 15):  # fix spin 15 by global inversion
        spins = [1 - 2 * ((config >> i) & 1) for i in vertices]
        satisfied = sum(spins[i] == spins[j] for i, j in bonds)
        weight = weights[satisfied]
        d = spins[pivot] * (spins[right] - spins[left])
        probe_product = prod(spins[i] for i in probes)
        partition += weight
        mean_d += weight * d
        four += weight * probe_product
        four_d += weight * probe_product * d
        for p, (i, j) in enumerate(pairs):
            two[p] += weight * spins[i] * spins[j]
            two_d_by_satisfied[p][satisfied] += spins[i] * spins[j] * d

    corr = [Fraction(value, partition) for value in two]
    response = [
        Fraction(sum(count * weight for count, weight in zip(row, weights)), partition)
        for row in two_d_by_satisfied
    ]
    assert mean_d == four_d == 0
    assert response[1] == response[4] == 0
    assert response[0] == -response[2] < 0
    assert response[3] == -response[5] < 0

    # At arbitrary beta the numerator weights are t^s, t=e^(2 beta), and
    # the common denominator is positive. Expand (1+u)^s for u=t-1>0.
    for pair in (0, 3):
        row = two_d_by_satisfied[pair]
        coefficients = [
            sum(comb(s, k) * row[s] for s in range(k, len(row))) for k in range(len(row))
        ]
        assert max(coefficients) == 0 and min(coefficients) < 0
        nonzero_degrees = [k for k, coefficient in enumerate(coefficients) if coefficient]
        i, j = (probes.index(site) + 1 for site in pairs[pair])
        print(f"d{i}{j}_sign_certificate degrees={nonzero_degrees[0]}..{nonzero_degrees[-1]}"
              f" negative_coefficients={len(nonzero_degrees)} positive_coefficients=0")

    # The log factor changes only the two arms and the fill between their ends.
    # At this lambda the weakened arm is exactly zero and the fill is positive.
    magnitude = (fugacity**2 - 1) / (2 * (fugacity**2 + 1))
    assert (1 - 2 * magnitude) / (1 + 2 * magnitude) == 1 / fugacity**2
    fill_factor = (1 + 2 * magnitude) * (1 - 2 * magnitude)
    assert 0 < fill_factor < 1  # exp(-4 J_fill)

    original_k = pairing_sum(corr) - Fraction(four, partition)
    branch_k = [
        pairing_sum([value + sign * magnitude * d for value, d in zip(corr, response)])
        - Fraction(four, partition)
        for sign in (1, -1)
    ]
    gain = -magnitude**2 * pairing_sum(response)
    assert original_k == sum(branch_k) / 2 + gain and min(branch_k) > 0 and gain > 0
    print("tube=4x2x2 fugacity=25/16 probes=(0,0,0);(1,1,1);(2,0,0);(3,1,1)")
    print("arms=(2,1,1)--(3,1,1);(2,1,1)--(1,1,1)")
    for name, value in (
        ("d12", response[0]),
        ("d23", response[3]),
        ("lambda_plus", magnitude),
        ("K_native", original_k),
        ("K_plus", branch_k[0]),
        ("K_minus", branch_k[1]),
        ("gain", gain),
    ):
        print(f"{name}={value} ~ {float(value):.12g}")


if __name__ == "__main__":
    main()
