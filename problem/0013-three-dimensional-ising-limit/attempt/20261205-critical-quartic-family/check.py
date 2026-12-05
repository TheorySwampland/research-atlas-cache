"""Check the bundle bubble term and the pinning bound by exact finite sums."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, prod


def check_bundle(block_count, n):
    sites = range(block_count)
    blocks = [list(range(x * n, (x + 1) * n)) for x in sites]
    count = block_count * n
    edges = []
    for x in sites:
        edges.extend((i, j, Q(x + 1, 7)) for i, j in combinations(blocks[x], 2))
    for x in range(block_count - 1):
        edges.extend((i, j, Q(1, 8 + x)) for i in blocks[x] for j in blocks[x + 1])

    # The factors 1+t*s_i*s_j are Gibbs weights with tanh(J)=t.
    table = []
    for spins in product((-1, 1), repeat=count):
        weight = prod(1 + t * spins[i] * spins[j] for i, j, t in edges)
        table.append((spins, weight))
    total = sum(weight for _, weight in table)
    g = [[sum(weight * s[i] * s[j] for s, weight in table) / total
          for j in range(count)] for i in range(count)]

    source = [Q(x + 1) for x in sites]
    aux = [Q(1, x + 1) for x in sites]
    scale = [Q(2, n + x) for x in sites]
    amplitude = [n * value for value in scale]
    block_g = [[scale[x] * scale[y] * sum(g[i][j] for i in blocks[x] for j in blocks[y])
                for y in sites] for x in sites]
    micro_source = [source[x] * scale[x] for x in sites for _ in blocks[x]]
    micro_aux = [aux[x] * amplitude[x] ** 2 / n for x in sites for _ in blocks[x]]
    micro_f = [sum(value * a for value, a in zip(row, micro_source)) for row in g]
    block_f = [sum(value * a for value, a in zip(row, source)) for row in block_g]
    numerator = sum(w * f ** 2 for w, f in zip(aux, block_f)) ** 2
    assert numerator == sum(w * f ** 2 for w, f in zip(micro_aux, micro_f)) ** 2

    denominator = sum(micro_aux[i] * micro_aux[j] * g[i][j] ** 2
                      for i in range(count) for j in range(count))
    bubble = sum(aux[x] * aux[y] * block_g[x][y] ** 2 for x in sites for y in sites)
    contact = sum(aux[x] ** 2 * (amplitude[x] ** 2 - block_g[x][x]) ** 2 / (n - 1)
                  for x in sites)
    assert denominator == bubble + contact

    variance = sum(a * f for a, f in zip(source, block_f))
    fourth = sum(weight * sum(a * z for a, z in zip(micro_source, s)) ** 4
                 for s, weight in table) / total
    deficit = 3 * variance ** 2 - fourth
    assert 9 * deficit * denominator >= numerator
    assert deficit * sum(micro_source) ** 2 >= 2 * variance ** 3


def check_path_compensation():
    # A two-atom amplitude law makes even the exponential bond weights rational.
    radii = ((1, Q(1, 4)), (2, Q(3, 4)))
    weights = {}
    for left, right in product((-1, 1), repeat=2):
        weights[left, right] = sum(
            p1 * p2 * p3 * Q(3, 2) ** (middle * (left * first + right * last))
            for (first, p1), (middle, p2), (last, p3) in product(radii, repeat=3)
        )
    high = weights[1, 1]
    mid = weights[1, -1]
    low = weights[-1, -1]
    assert mid == weights[-1, 1]
    edge_to_fourth = high / low
    endpoint_to_fourth = high * low / mid**2
    assert endpoint_to_fourth > 1
    compensated = {
        weight**4 / edge_to_fourth ** (left + right) / endpoint_to_fourth ** (left * right)
        for (left, right), weight in weights.items()
    }
    assert len(compensated) == 1


def check_gaussian_star():
    # Each product contains 0, 2 or 4 odd half-normal moments, so the only
    # irrational needed is 2/pi. Enclose pi using Machin's alternating series.
    def arctan_interval(t):
        lo = sum((-1)**i * t**(2*i + 1) / (2*i + 1) for i in range(16))
        return lo, lo + t**33 / 33

    a_lo, a_hi = arctan_interval(Q(1, 5))
    b_lo, b_hi = arctan_interval(Q(1, 239))
    pi_lo, pi_hi = 16*a_lo - 4*b_hi, 16*a_hi - 4*b_lo
    n_max = 36
    moments = [1, 1]  # Odd moment entries omit the common sqrt(2/pi).
    for n in range(n_max - 1):
        moments.append((n + 1) * moments[n])
    weights = []
    for k in range(4):
        signs = (1,) * k + (-1,) * (3-k)
        coefficients = [Q(0), Q(0), Q(0)]
        for n in range(n_max + 1):
            for i in range(n + 1):
                for j in range(n - i + 1):
                    third = n - i - j
                    powers = (i, j, third)
                    factor = prod(s**p * Q(moments[p], factorial(p))
                                  for s, p in zip(signs, powers))
                    degree = ((n % 2) + sum(p % 2 for p in powers)) // 2
                    coefficients[degree] += Q(moments[n], 6**n) * factor
        tail_bound = Q(20, 2**(n_max + 1))
        lo, hi = -tail_bound, tail_bound
        for d, coef in enumerate(coefficients):
            bounds = (coef * (2/pi_hi)**d, coef * (2/pi_lo)**d)
            lo += min(bounds)
            hi += max(bounds)
        assert lo > 0
        weights.append((lo, hi))
    low, high = zip(*weights)
    ratio_lo = low[3] * low[1]**3 / (high[2]**3 * high[0])
    ratio_hi = high[3] * high[1]**3 / (low[2]**3 * low[0])
    assert Q("1.0044679") < ratio_lo <= ratio_hi < Q("1.0044681")


def check_remote_response():
    # On the six-spin graph, integrate the two exterior signs at fixed star.
    coeff = Q(0)
    states = []
    for star in product((-1, 1), repeat=4):
        total, magnetic = Q(0), Q(0)
        for a, b in product((-1, 1), repeat=2):
            weight = (1 + Q(3, 4) * a * star[0]) * (1 + Q(1, 2) * b * star[0])
            weight *= prod(1 + Q(1, 3) * a * s for s in star[1:])
            total += weight
            magnetic += a*b*weight
        conditional_pair = magnetic / total
        coeff += prod(star) * conditional_pair / 16
        states.append((star, total, conditional_pair))
    assert coeff == Q(7, 1140)

    partition = sum(weight for _, weight, _ in states)
    before = [weight / partition for _, weight, _ in states]
    delta_q = min(before)
    after = [p + delta_q * prod(star) / 16
             for p, (star, _, _) in zip(before, states)]
    assert sum(after) == 1 and min(after) > 0
    changes = [new - old for new, old in zip(after, before)]
    for i, j in combinations(range(4), 2):
        assert sum(d * star[i] * star[j] for d, (star, _, _) in zip(changes, states)) == 0
    assert sum(d * prod(star) for d, (star, _, _) in zip(changes, states)) == delta_q
    pair_before, pair_after = [sum(p * pair for p, (_, _, pair) in zip(law, states))
                               for law in (before, after)]
    assert pair_after - pair_before == coeff * delta_q
    assert 3 - 2/(1 + pair_after) > 3 - 2/(1 + pair_before)


if __name__ == "__main__":
    for block_count, n in ((2, 2), (2, 4), (3, 3)):
        check_bundle(block_count, n)
        print(f"Exact checks passed on {block_count} bundles of {n} spins")
    check_path_compensation()
    check_gaussian_star()
    check_remote_response()
    print("Path compensation, Gaussian star interval and exterior response passed")
