"""Exact six-point root and cumulant checks on an inhomogeneous free six-cycle."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import factorial, prod

N = 6
FULL = (1 << N) - 1
EDGES = tuple((i, (i + 1) % N) for i in range(N))


@cache
def spins(domain):
    sites = [i for i in range(N) if domain & (1 << i)]
    result = []
    for signs in product((-1, 1), repeat=len(sites)):
        sigma = dict(zip(sites, signs))
        weight = 1
        for n, (i, j) in enumerate(EDGES, start=1):
            if i in sigma and j in sigma:
                weight *= (n + 1)**2 if sigma[i] == sigma[j] else n**2
        result.append((sigma, weight))
    return result


@cache
def moment(domain, labels):
    if any(not (domain & (1 << i)) for i in labels):
        return Q(0)
    states = spins(domain)
    return Q(sum(w * prod(sigma[i] for i in labels) for sigma, w in states),
             sum(w for _, w in states))


@cache
def partitions(n):
    if n == 0:
        return ((),)
    result = []
    for p in partitions(n - 1):
        result.append(p + ((n - 1,),))
        for k, block in enumerate(p):
            result.append(p[:k] + (block + (n - 1,),) + p[k + 1:])
    return tuple(result)


@cache
def cumulant(domain, labels):
    answer = 0
    for p in partitions(len(labels)):
        if any(len(block) % 2 for block in p):
            continue
        coefficient = (-1)**(len(p) - 1) * factorial(len(p) - 1)
        answer += coefficient * prod(moment(domain, tuple(labels[i] for i in block))
                                     for block in p)
    return answer


def current_records():
    records = defaultdict(list)
    for states in product((0, 1, 2), repeat=N):
        boundary = support = 0
        weight = 1
        for n, ((i, j), state) in enumerate(zip(EDGES, states), start=1):
            # exp(J)=(n+1)/n: weights of zero, odd, positive even units.
            weight *= (2 * n * (n + 1), 2 * n + 1, 1)[state]
            if state:
                support |= 1 << (n - 1)
            if state == 1:
                boundary ^= (1 << i) ^ (1 << j)
        records[boundary].append((support, weight))
    return records


@cache
def component(support, start):
    root = 1 << start
    while True:
        old = root
        for k, (i, j) in enumerate(EDGES):
            if support & (1 << k):
                ends = (1 << i) | (1 << j)
                if root & ends:
                    root |= ends
        if root == old:
            return root


RECORDS = current_records()


@cache
def residual_law(a, b):
    weights = defaultdict(int)
    for first, w in RECORDS[(1 << a) ^ (1 << b)]:
        for second, u in RECORDS[0]:
            weights[FULL ^ component(first | second, a)] += w * u
    total = sum(weights.values())
    return {domain: Q(value, total) for domain, value in weights.items()}


def verify_six(a, b, blue):
    g = moment(FULL, (a, b))
    law = residual_law(a, b)
    lhs = cumulant(FULL, tuple(sorted((a, b) + blue)))
    rhs = 0
    for domain, probability in law.items():
        fourth_loss = cumulant(domain, blue) - cumulant(FULL, blue)
        assert fourth_loss >= 0
        inner = 2 * fourth_loss
        for j in (1, 2, 3):
            first = (blue[0], blue[j])
            other = tuple(blue[i] for i in (1, 2, 3) if i != j)
            inner += 4 * (moment(FULL, first) - moment(domain, first)) * (
                moment(FULL, other) - moment(domain, other))
        rhs += probability * inner
    assert lhs == g * rhs


def verify_pair_cancellation(labels, a, b):
    total = 0
    for p in partitions(len(labels)):
        coefficient = (-1)**(len(p) - 1) * factorial(len(p) - 1)
        term = coefficient
        for block in p:
            m = moment(FULL, tuple(labels[i] for i in block))
            if a in block and b in block:
                m -= (moment(FULL, (labels[a], labels[b])) *
                      moment(FULL, tuple(labels[i] for i in block if i not in (a, b))))
                upper = sum(moment(FULL, (labels[a], labels[c])) *
                            moment(FULL, tuple(labels[i] for i in block if i not in (a, c)))
                            for c in block if c not in (a, b))
                assert 0 <= m <= upper
            term *= m
            if not term:
                break
        total += term
    assert total == cumulant(FULL, labels)


@cache
def recursive_cumulant(labels):
    # Partition by the unique cumulant block containing the first marked slot.
    if len(labels) % 2:
        return Q(0)
    value = moment(FULL, labels)
    rest = labels[1:]
    for count in range(1, len(rest), 2):
        for chosen in combinations(range(len(rest)), count):
            block = (labels[0],) + tuple(rest[i] for i in chosen)
            outside = tuple(rest[i] for i in range(len(rest)) if i not in chosen)
            value -= recursive_cumulant(block) * moment(FULL, outside)
    return value


def verify_repeated_ports(a, b, c, d, k):
    law = residual_law(a, b)
    g = moment(FULL, (a, b))
    cd = moment(FULL, (c, d))
    losses = {domain: cd - moment(domain, (c, d)) for domain in law}
    u4 = -cumulant(FULL, tuple(sorted((a, b, c, d))))
    signed = (-1)**k * recursive_cumulant(tuple(sorted((a, b) + (c, d) * k)))
    root_bound = 2**k * factorial(k) * g * sum(
        w * losses[domain]**k for domain, w in law.items())
    assert signed >= root_bound >= factorial(k) * u4**k / g**(k - 1)


def main():
    cases = set()
    for a, b in combinations(range(N), 2):
        cases.add((a, b, tuple(i for i in range(N) if i not in (a, b))))
    for a, b in combinations_with_replacement(range(3), 2):
        for blue in combinations_with_replacement(range(3), 4):
            cases.add((a, b, blue))
    for a, b, blue in sorted(cases):
        verify_six(a, b, blue)
    repeated = 0
    for ports in ((0, 3, 1, 5), (0, 0, 2, 2), (0, 1, 0, 4)):
        for k in range(1, 6):
            verify_repeated_ports(*ports, k)
            repeated += 1
    count = 0
    for labels in ((0, 1, 2, 3), tuple(range(6)), (0, 0, 1, 1, 2, 2),
                   (0, 0, 1, 2, 3, 4, 5, 5)):
        for a, b in combinations(range(len(labels)), 2):
            verify_pair_cancellation(labels, a, b)
            count += 1
    print(f"Six-point deletion identities: {len(cases)} (15 fully separated red-pair choices)")
    print(f"Repeated-port bounds: {repeated} (through order 12)")
    print(f"Designated-pair cancellations and special-block bounds: {count} (orders 4, 6, 8)")
    print(f"Six distinct sites, kappa_6 = {cumulant(FULL, tuple(range(N)))}")


if __name__ == "__main__":
    main()
