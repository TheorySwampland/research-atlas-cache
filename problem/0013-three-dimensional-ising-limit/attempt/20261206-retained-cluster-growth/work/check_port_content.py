"""Exact finite checks of the source-response, shell comparison, and rank projections."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod

from check_protected_face import fk_table
from check_seam_price import partition


def spin_sum(edges, exp_fields, mark=None):
    total = Q(0)
    for spins in product((-1, 1), repeat=len(exp_fields)):
        weight = prod(1+t*spins[a]*spins[b] for a, b, t in edges)
        weight *= prod(Q(x)**s for x, s in zip(exp_fields, spins, strict=True))
        total += weight if mark is None else spins[mark]*weight
    return total


def tanh_exp(exp_field):
    odds = exp_field**2
    return (odds-1)/(odds+1)


def check_source():
    # Site 0 is the contracted seed, with physical contacts to sites 1 and 2.
    edges = [(0, 1, Q(3, 5)), (0, 2, Q(3, 5)), (1, 2, Q(1, 3))]
    rest = [(0, 1, Q(1, 3))]
    fields = [Q(1), Q(3, 2)]
    target = [Q(2), Q(2)]  # exp(J) of each still-live contact
    plus = [t*g for t, g in zip(target, fields)]
    minus = [t/g for t, g in zip(target, fields)]
    odds = spin_sum(rest, plus)/spin_sum(rest, minus)
    magnetization = (odds-1)/(odds+1)
    assert magnetization == spin_sum(edges, [1, *fields], 0)/spin_sum(edges, [1, *fields])
    free_response = sum(spin_sum(rest, fields, i)/spin_sum(rest, fields) for i in range(2))
    # exp(2 F) <= exp(2 log(2) sum_z m_z(g)), with integer powers on both sides.
    assert odds**free_response.denominator <= 2**(2*free_response.numerator)
    connects = sum(p for _, labels, p in fk_table(3, edges) if labels[0] == labels[2])
    assert connects * tanh_exp(fields[1]) <= magnetization


def check_shell():
    # A field at 0 acts on an exterior spin through a two-edge shell.
    inside = [(0, 1, Q(1, 3)), (1, 2, Q(1, 3))]
    half_source = Q(2)
    bound = spin_sum(inside, [half_source, 1, 1], 2)/spin_sum(inside, [half_source, 1, 1])
    assert bound == Q(1, 15)
    for background in product((Q(2, 3), Q(1), Q(3, 2)), repeat=3):
        likelihood = {}
        for outside in (-1, 1):
            fields = [*background]
            fields[2] *= Q(2)**outside  # crossing edge J = log 2
            plus = [*fields]
            plus[0] *= half_source**2
            likelihood[outside] = spin_sum(inside, plus)/spin_sum(inside, fields)
        odds = likelihood[1]/likelihood[-1]
        assert 1 <= odds and odds**bound.denominator <= 2**(4*bound.numerator)


def check_one_cluster_exploration():
    # Conditioning on the leaf component of 0 leaves only its unrevealed outward bonds.
    leaf = [(0, 1, Q(1, 3)), (1, 2, Q(1, 4)), (2, 0, Q(2, 5))]
    other = [(3, 4, Q(1, 5)), (4, 5, Q(1, 2))]
    arms = [(0, 3, Q(1, 3)), (1, 4, Q(2, 5)), (2, 5, Q(1, 4))]
    actual = defaultdict(lambda: defaultdict(Q))
    for mask, labels, chance in fk_table(6, leaf + other + arms):
        local = partition(6, leaf, mask)
        seed = tuple(i for i in range(3) if local[i] == local[0])
        gained = sum(labels[i] == labels[0] for i in (3, 4, 5))
        actual[seed][gained] += chance
    for seed, counts in actual.items():
        remaining = other + arms + [e for e in leaf if not (set(e[:2]) & set(seed))]
        conditional = defaultdict(Q)
        for _, labels, p in fk_table(6, remaining, [(0, i) for i in seed if i != 0]):
            conditional[sum(labels[i] == labels[0] for i in (3, 4, 5))] += p
        norm = sum(counts.values())
        assert conditional == {k: v/norm for k, v in counts.items()}


def check_mirror():
    t = Q(1, 3)
    # Both halves use the same numbering from the symmetry plane inward.
    left = [(i, j, t) for i, j in ((0, 1), (1, 3), (3, 2), (2, 0))]
    right = [(i+4, j+4, t) for i, j, t in left]
    seam = [(0, 4, t), (1, 5, t)]
    values = [Q(0) for _ in range(5)]
    for mask, labels, chance in fk_table(8, left + right + seam):
        local = partition(8, left + right, mask)
        counts = Counter(local)
        i = max(range(4), key=lambda x: counts[local[x]])
        j = max(range(4, 8), key=lambda x: counts[local[x]])
        u, v = Counter(labels[:4]), Counter(labels[4:])
        p = int(labels[i] == labels[j])
        c = sum(n*v[g] for g, n in u.items())
        variance = sum(n*n for n in u.values())
        inside, across = u[labels[i]], v[labels[i]]
        for k, value in enumerate((p, c, variance, inside, across)):
            values[k] += chance*value
    p, c, variance, inside, across = values
    assert p*c >= across**2
    assert (1-p)*(variance-c) >= (inside-across)**2
    assert 0 < p < 1


if __name__ == "__main__":
    check_source()
    check_shell()
    check_one_cluster_exploration()
    check_mirror()
    print("Verified single-cluster exploration, magnetic response, shell likelihoods, and native rank projections.")
