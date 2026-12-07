"""Exact finite-graph checks for the heavy network and the one-face estimates."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import prod

from check_layer import included, independent_subsets, partition


T = Fraction(1, 4)
EXP_2BETA = (1 + T) / (1 - T)


def transmission(contacts):
    power = EXP_2BETA ** contacts
    return (power - 1) / (power + 1)


def parallel(first, second):
    return (first + second) / (1 + first * second)


def fk_pair(edges, size, start, end, read_mask, wiring=()):
    total = connected = Fraction(0)
    for mask in range(1 << len(edges)):
        native = partition(size, list(wiring) + included(edges, mask))
        weight = 2 ** len(set(native)) * prod(EXP_2BETA**n - 1
                                              for k, (_, _, n) in enumerate(edges) if mask & (1 << k))
        read = partition(size, included(edges, mask & read_mask))
        total += weight
        if read[start] == read[end]:
            connected += weight
    return connected / total


def check_network():
    # First five edges join only heavy vertices. Two paths share a 3-bond bundle.
    heavy = [(0, 1, 3), (1, 2, 2), (2, 4, 2), (1, 3, 1), (3, 4, 2)]
    all_edges = heavy + [(0, 5, 1), (5, 6, 1), (6, 4, 1)]
    read = (1 << len(heavy)) - 1
    free_heavy = fk_pair(heavy, 5, 0, 4, read)
    wired_native = fk_pair(all_edges, 7, 0, 4, read, wiring=[(2, 3)])
    first = transmission(2) ** 3
    second = transmission(1) ** 2 * transmission(2)
    # Splitting the common bundle and separating the interior vertices gives equality.
    split = [(0, 1, 2), (1, 2, 2), (2, 4, 2), (0, 5, 1), (5, 3, 1), (3, 4, 2)]
    assert parallel(first, second) == fk_pair(split, 6, 0, 4, (1 << len(split)) - 1)
    assert parallel(first, second) <= free_heavy <= wired_native
    best = transmission(3) * transmission(2)**2
    assert best <= free_heavy
    unit_path = T**3
    three_units = parallel(unit_path, parallel(unit_path, unit_path))
    assert three_units <= free_heavy


def side_laws(spins, masses):
    # Internal ES edge draws in a two-site half with arbitrary fixed positive site weights.
    p_open = 2 * T / (1 + T) if spins[0] == spins[1] else 0
    return [({(0,): masses[0], (1,): masses[1]}, 1 - p_open),
            ({(0, 1): sum(masses)}, p_open)]


def score_and_moments(left, right):
    score = first = second = Fraction(0)
    for sites, a in left.items():
        for others, b in right.items():
            n = len(set(sites).intersection(others))
            weight = a * b
            score += 2 * weight * transmission(n)
            first += weight * n
            second += weight * n**2
    return score, first, second


def collision_lower(first, second):
    c_beta = 2 / (EXP_2BETA - 1)
    return 2 * first**2 / (second + c_beta * first) if first else Fraction(0)


def half_profiles(midpoints, masses):
    traces = defaultdict(Fraction)
    normalization = Fraction(0)
    for spin in product((-1, 1), repeat=2):
        spin_weight = (1 + T * spin[0] * spin[1]) * prod(
            1 + Fraction(1, 2) * value * mark for value, mark in zip(spin, midpoints))
        normalization += spin_weight
        for trace, chance in side_laws(spin, masses):
            for sites, a in trace.items():
                traces[sites] += spin_weight * chance * a
    return {s: v / normalization for s, v in traces.items()}, normalization


def check_face():
    left_mass, right_mass = (2, 1), (1, 3)
    direct = direct_lower = denominator = Fraction(0)
    for spin in product((-1, 1), repeat=4):
        left, right = spin[:2], spin[2:]
        pairs = [(0, 1), (2, 3), (0, 2), (1, 3)]
        spin_weight = prod(1 + T * spin[x] * spin[y] for x, y in pairs)
        denominator += spin_weight
        for trace_l, chance_l in side_laws(left, left_mass):
            for trace_r, chance_r in side_laws(right, right_mass):
                weight = spin_weight * chance_l * chance_r
                score, w1, w2 = score_and_moments(trace_l, trace_r)
                assert collision_lower(w1, w2) <= score
                direct += weight * score
                direct_lower += weight * collision_lower(w1, w2)

    with_midpoints = conditional_lower = midpoint_weight = Fraction(0)
    for tau in product((-1, 1), repeat=2):
        nu_l, z_l = half_profiles(tau, left_mass)
        nu_r, z_r = half_profiles(tau, right_mass)
        weight = z_l * z_r
        exact, w1, w2 = score_and_moments(nu_l, nu_r)
        def profile(nu, queries):
            return sum(a for sites, a in nu.items() if all(x in sites for x in queries))
        for degree, value in [(1, w1), (2, w2)]:
            assert value == sum(profile(nu_l, q) * profile(nu_r, q)
                                for q in product(range(2), repeat=degree))
        with_midpoints += weight * exact
        conditional_lower += weight * collision_lower(w1, w2)
        midpoint_weight += weight
    assert midpoint_weight == 4 * denominator
    assert with_midpoints / midpoint_weight == direct / denominator
    assert 0 < conditional_lower / midpoint_weight < direct_lower / denominator < direct / denominator


def check_ball_packing():
    masses = [13, 2, 9, 1, 4]
    sites = range(len(masses))
    pairs = list(combinations(sites, 2))
    for mask in range(1 << len(pairs)):
        neighbors = [{v} for v in sites]
        for k, (u, v) in enumerate(pairs):
            if mask & (1 << k):
                neighbors[u].add(v)
                neighbors[v].add(u)
        remaining = set(sites)
        within = 0
        while remaining:
            ball = max((neighbors[v] & remaining for v in sorted(remaining)),
                       key=lambda b: sum(masses[u] for u in b))
            within += sum(2 * masses[u] * masses[v] for u, v in combinations(ball, 2))
            remaining.difference_update(ball)
        near = sum(2 * masses[u] * masses[v] for u, v in pairs if v in neighbors[u])
        twice_radius = sum(2 * masses[u] * masses[v] for u, v in pairs if neighbors[u] & neighbors[v])
        assert near <= 2 * within <= 2 * twice_radius


def check_bridge():
    masses = [13, 6, 7, 4, 11, 8, 3, 9]
    inner = [(0, 1, 3), (1, 2, 1), (2, 3, 3), (4, 5, 2), (5, 6, 1), (6, 7, 1)]
    outer = [(0, 4, 1), (1, 5, 2), (1, 6, 1), (2, 5, 3), (2, 7, 1), (3, 4, 2), (3, 7, 1)]
    hubs = [0, 0, 2, 2, 4, 4, 6, 6]
    path = [1, transmission(3), 1, transmission(3), 1, transmission(2), 1, transmission(1)]
    mean_mass = defaultdict(Fraction)
    for v, weight in enumerate(masses):
        mean_mass[hubs[v]] += weight * path[v]
    count = defaultdict(int)
    mean_contacts = defaultdict(Fraction)
    port_marginals = defaultdict(list)
    for u, v, n in outer:
        pair = hubs[u], hubs[v]
        count[pair] += n
        mean_contacts[pair] += n * path[u] * path[v]
        port_marginals[pair].extend([path[u] * path[v]] * n)
    frequency = Fraction(3, 4)
    bridge = frequency * sum(2 * mean_mass[i] * mean_mass[j] * transmission(n) * mean_contacts[i, j] / n
                             for (i, j), n in count.items())
    marginal_bridge = Fraction(0)
    for (i, j), pm in port_marginals.items():
        ordered = sorted(pm, reverse=True)
        sharp = sum(p * (transmission(k) - transmission(k - 1)) for k, p in enumerate(ordered, 1))
        # This nested law has the prescribed marginals and attains the lower bound exactly.
        nested = sum((p - q) * transmission(k)
                     for k, (p, q) in enumerate(zip(ordered, ordered[1:] + [0]), 1))
        assert sharp == nested and sharp >= transmission(len(pm)) * sum(pm) / len(pm)
        marginal_bridge += 2 * frequency * mean_mass[i] * mean_mass[j] * sharp
    direct_mean = Fraction(0)
    saw_coalesced_hubs = False
    for opened, chance in independent_subsets([(u, v, transmission(n)) for u, v, n in inner]):
        labels = partition(len(masses), opened)
        saw_coalesced_hubs |= labels[0] == labels[2] and labels[4] == labels[6]
        whole_mass = defaultdict(int)
        attached_mass = defaultdict(int)
        for u, a in enumerate(masses):
            whole_mass[labels[u]] += a
            if labels[u] == labels[hubs[u]]:
                attached_mass[hubs[u]] += a
        all_contacts = defaultdict(int)
        aligned = defaultdict(int)
        for u, v, n in outer:
            all_contacts[labels[u], labels[v]] += n
            if labels[u] == labels[hubs[u]] and labels[v] == labels[hubs[v]]:
                aligned[hubs[u], hubs[v]] += n
        scores = sorted((2 * whole_mass[u] * whole_mass[v] * transmission(n)
                         for (u, v), n in all_contacts.items()), reverse=True)
        portions = sum(2 * attached_mass[i] * attached_mass[j] * transmission(n)
                       for (i, j), n in aligned.items())
        kept = sum(scores[:(3 * len(scores) + 3) // 4])
        assert portions <= sum(scores) and kept >= frequency * sum(scores)
        direct_mean += chance * kept
    assert saw_coalesced_hubs and 0 < bridge <= marginal_bridge <= direct_mean


if __name__ == "__main__":
    check_network()
    check_face()
    check_ball_packing()
    check_bridge()
    print("Verified the wired FK comparison, shared-bundle path allocation, and unit-flow bound.")
    print("Verified the two halves, both contact moments, and both orders of averaging exactly.")
    print("Verified 1024 ball-packing graphs and the two-layer contact bound including coalesced hubs.")
