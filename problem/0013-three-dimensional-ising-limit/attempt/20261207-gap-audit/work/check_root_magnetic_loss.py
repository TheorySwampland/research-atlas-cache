"""Exact verification on a free triangle with unequal bonds and window weights."""

from fractions import Fraction as Q
from itertools import product
from math import factorial

VERTICES = range(3)
EDGES = ((0, 1), (1, 2), (2, 0))
EXP_J = (Q(2), Q(3, 2), Q(4, 3))
WINDOW = (1, 2, 3)
FULL = frozenset(VERTICES)
ORDER = 5


def spin_moments(domain):
    partition = 0
    totals = [0] * (ORDER + 2)
    for signs in product((-1, 1), repeat=len(domain)):
        spin = dict(zip(sorted(domain), signs))
        weight = Q(1)
        for (u, v), exp_j in zip(EDGES, EXP_J):
            if u in domain and v in domain:
                weight *= exp_j ** (spin[u] * spin[v])
        field = sum(WINDOW[u] * s for u, s in spin.items())
        partition += weight
        for k in range(len(totals)):
            totals[k] += weight * field ** (2 * k)
    return [total / partition for total in totals]


def current_records(domain):
    # 0 = no edge units, 1 = odd, 2 = positive even
    classes = [(Q(1), (t - 1 / t) / 2, (t + 1 / t) / 2 - 1) for t in EXP_J]
    active = [(edge, weights) for edge, weights in zip(EDGES, classes) if set(edge) <= domain]
    result = []
    for states in product(range(3), repeat=len(active)):
        boundary = set()
        support = set()
        weight = Q(1)
        for (edge, weights), state in zip(active, states):
            weight *= weights[state]
            if state:
                support.add(edge)
            if state == 1:
                boundary.symmetric_difference_update(edge)
        result.append((frozenset(boundary), support, weight))
    return result


def component(start, edges):
    seen = {start}
    stack = [start]
    while stack:
        site = stack.pop()
        for u, v in edges:
            other = v if u == site else u if v == site else None
            if other is not None and other not in seen:
                seen.add(other)
                stack.append(other)
    return frozenset(seen)


def root_law(domain):
    records = current_records(domain)
    vacuum = [(support, weight) for boundary, support, weight in records if not boundary]
    mass = {}
    for a, b in product(domain, repeat=2):
        for boundary, first, w_first in records:
            if boundary != ({a} ^ {b}):
                continue
            for second, w_second in vacuum:
                root = component(a, first | second)
                assert b in root
                mass[root] = mass.get(root, 0) + WINDOW[a] * WINDOW[b] * w_first * w_second
    total = sum(mass.values())
    return {root: value / total for root, value in mass.items()}


def convolve(left, right, degree):
    return sum(left[i] * right[degree - i] for i in range(degree + 1))


def main():
    law = root_law(FULL)
    host = spin_moments(FULL)
    variance = host[1]

    def mgf(samples):
        return [m / (factorial(2 * i) * variance**i) for i, m in enumerate(samples)]

    moments = {root: spin_moments(FULL - root) for root in law}
    loss = {root: 1 - values[1] / variance for root, values in moments.items()}
    host_mgf = mgf(host)
    host_sq = [convolve(host_mgf, host_mgf, j) for j in range(ORDER + 1)]
    complement = {root: mgf(values) for root, values in moments.items()}
    first = [2 * (i + 1) * host_mgf[i + 1] for i in range(ORDER + 1)]
    second = [(2 * i + 1) * value for i, value in enumerate(first)]
    chi = []

    def mean(f):
        return sum(weight * f(root) for root, weight in law.items())

    for k in range(ORDER + 1):
        lhs = convolve(host_mgf, second, k)
        if k:
            lhs -= convolve(first, first, k - 1)
        rhs = mean(lambda root: convolve(complement[root], complement[root], k))
        assert lhs == rhs
        chi.append(lhs - sum(host_sq[i] * chi[k - i] for i in range(1, k + 1)))
        assert mean(lambda root: loss[root]**k) <= factorial(k) * (-1)**k * chi[k]

    gap = (3 * variance**2 - host[2]) / variance**2
    gap_remaining = mean(lambda root: (3 * moments[root][1]**2 - moments[root][2]) / variance**2)
    sixth = (host[3] - 15 * host[2] * variance + 30 * variance**3) / variance**3
    second_loss = mean(lambda root: loss[root]**2)
    assert mean(lambda root: loss[root]) == gap / 2
    assert second_loss + (gap - gap_remaining) / 6 == sixth / 12
    # Re-evaluate both one-step identities at every nonempty residual domain.
    domains = {FULL} | {FULL - root for root in law}
    raw = {domain: spin_moments(domain) for domain in domains}
    v = {domain: values[1] / variance for domain, values in raw.items()}
    u = {domain: (3 * values[1]**2 - values[2]) / variance**2 for domain, values in raw.items()}
    for domain in domains - {frozenset()}:
        residual = root_law(domain)
        moments_d = raw[domain]
        sixth_d = (moments_d[3] - 15 * moments_d[2] * moments_d[1] + 30 * moments_d[1]**3) / variance**3
        weight = v[domain]
        drift = 0
        balance = 0
        for root, probability in residual.items():
            child = domain - root
            decrement = v[domain] - v[child]
            drift += weight * probability * decrement
            balance += weight * probability * (decrement**2 + (u[domain] - u[child]) / 6)
        assert drift == u[domain] / 2 and balance == sixth_d / 12
    print("Triangle: exp(J) = 2, 3/2, 4/3; window = 1, 2, 3")
    print(f"Distinct root sets: {len(law)}")
    print(f"Field identity: exact through t^{2 * ORDER}")
    print(f"Root loss moment upper bounds: m = 1,...,{ORDER}")
    print(f"Successive-root identities: {len(domains)-1} nonempty induced domains")
    print(f"d = {gap}")
    print(f"E[Delta^2] = {second_loss}")
    print(f"(d-E[d_D])/6 = {(gap - gap_remaining) / 6}")
    print(f"kappa_6/12 = {sixth / 12}")


if __name__ == "__main__":
    main()
