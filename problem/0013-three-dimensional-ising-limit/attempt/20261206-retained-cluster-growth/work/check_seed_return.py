"""Exact checks of the pure-cluster return and terminal-conditioning formulas."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import prod

from check_protected_face import fk_table
from check_region_gluing import groups


def positive_sector(cores, masses):
    """Integrate arm choices twice: the colored cut formula and the merging kernel."""
    blocks = tuple(sorted((bits, mass) for bits, mass in masses.items()))
    leader, baseline = min(blocks, key=lambda block: (-block[1], block[0]))
    terminal_sets = tuple(bits for bits, _ in blocks)
    normalizer = rooted = Q(0)
    # Global color flip fixes the first exterior color.
    for signs in product((0, 1), repeat=len(blocks)-1):
        labels = dict(zip(terminal_sets, (0,) + signs))
        compatibility = Q(1)
        mass_paid = Q(0)
        missed = {bits: Q(1) for bits in terminal_sets if bits != leader}
        for _, w, raw in cores:
            shut = {bits: prod(raw[i] for i in range(3) if bits & (1 << i))
                    for bits in terminal_sets}
            ell = 1 / (1 + prod(shut.values()))
            opposite = prod(shut[b] for b in terminal_sets if labels[b] != labels[leader])
            others = prod(shut[b] for b in missed if labels[b] == labels[leader])
            g = ell * (opposite + others * shut[leader])
            compatibility *= g
            twice = ell * opposite * (1-shut[leader]) / g
            mass_paid += w * twice * (1-others)
            for b in missed:
                if labels[b] == labels[leader]:
                    missed[b] *= 1-twice*(1-shut[b])
        normalizer += compatibility
        rooted += compatibility * (baseline + mass_paid + sum(masses[b]*(1-q) for b, q in missed.items()))

    states = {blocks: Q(1)}
    for _, w, raw in cores:
        following = defaultdict(Q)
        for current, weight in states.items():
            shut = [prod(raw[i] for i in range(3) if bits & (1 << i)) for bits, _ in current]
            ell = 1/(1+prod(shut))
            following[current] += weight * (1-ell+ell*prod(shut))
            for mask in range(1, 1 << len(current)):
                absorbed, mass, kept, probability = 0, w, [], ell
                for i, (bits, m) in enumerate(current):
                    if mask >> i & 1:
                        absorbed |= bits
                        mass += m
                        probability *= 1-shut[i]
                    else:
                        kept.append((bits, m))
                        probability *= shut[i]
                after = tuple(sorted(kept + [(absorbed, mass)]))
                following[after] += weight * probability
        states = following
    assert sum(states.values()) == 1
    assert normalizer == sum(p*2**(len(state)-1) for state, p in states.items())
    maximum = sum(p*2**(len(state)-1)*max(m for _, m in state) for state, p in states.items())
    return normalizer, rooted, maximum


def check_seed_return():
    ports = range(3)
    gates = range(3, 6)
    weights = {3: 3, 4: 5, 5: 11}
    seeds = (7, 4, 6)
    passive = [(3, 4, Q(1, 3)), (4, 5, Q(1, 5))]
    arms = [(0, 3, Q(2, 5)), (0, 5, Q(1, 4)), (1, 5, Q(1, 2)), (2, 4, Q(1, 3))]
    k_edges = [(0, 1, Q(1, 5)), (1, 2, Q(1, 4))]
    h_edges = passive + arms
    all_edges = h_edges + k_edges
    wires = [(0, 1), (1, 2)]
    h_plus = fk_table(6, h_edges, wires)
    k_plus = fk_table(6, k_edges, wires)
    target = {mask: p for mask, _, p in fk_table(6, all_edges)}
    pairs = list(permutations(ports, 2))
    direct = {(x, i): Q(0) for x in gates for i in ports}
    separate = {pair: Q(0) for pair in pairs}
    positive_field_marginals = {(x, i): Q(0) for x in gates for i in ports}
    direct_sets = {}
    for mask, _, p in h_plus:
        roots = groups(6, passive, mask & ((1 << len(passive)) - 1))
        opened = [(i, z) for bit, (i, z, _) in enumerate(arms, len(passive)) if mask >> bit & 1]
        direct_sets[mask] = {x: {i for i, z in opened if roots[x] == roots[z]} for x in gates}
        for x in gates:
            odds = {i: Q(1) for i in ports}
            for i, z, t in arms:
                if roots[x] == roots[z]:
                    odds[i] *= (1 + t) / (1 - t)
            total_odds = odds[0] * odds[1] * odds[2]
            for i in ports:
                direct[x, i] += p * (i in direct_sets[mask][x])
                positive_field_marginals[x, i] += p * total_odds / (1 + total_odds) * (1 - 1 / odds[i])
    assert direct == positive_field_marginals

    k_data = {}
    for mask, _, p in k_plus:
        roots = groups(6, k_edges, mask)
        mass = {g: sum(seeds[i] for i in ports if roots[i] == g) for g in roots[:3]}
        leader = min(mass, key=lambda g: (-mass[g], g))
        k_data[mask] = roots, leader, mass[leader]
        for i, j in pairs:
            separate[i, j] += p * (roots[i] == leader and roots[j] != leader)

    reweighted = {}
    paid_positive = paid_target = true_rooted = true_maximum = Q(0)
    for h_mask, _, hp in h_plus:
        for k_mask, _, kp in k_plus:
            mask = h_mask | (k_mask << len(h_edges))
            actual = groups(6, all_edges, mask)
            distinct = len(set(actual[:3]))
            reweighted[mask] = hp * kp * 2**(distinct - 1)
            roots, leader, baseline = k_data[k_mask]
            paid = 0
            for x, touching in direct_sets[h_mask].items():
                outside = {roots[i] for i in touching}
                if leader in outside and len(outside) >= 2:
                    paid += weights[x]
            paid_positive += hp * kp * paid
            paid_target += target[mask] * paid
            true_max = max(sum(seeds[i] for i in ports if actual[i] == actual[a])
                           + sum(weights[x] for x in gates if actual[x] == actual[a])
                           for a in ports)
            assert true_max >= baseline + paid + (min(seeds) if paid else 0)
            reached = set()
            for x in gates:
                outside = {roots[i] for i in direct_sets[h_mask][x]}
                if leader in outside:
                    reached.update(outside - {leader})
            added = sum(seeds[i] for i in ports if roots[i] in reached)
            true_rooted += target[mask] * (baseline + paid + added)
            true_maximum += target[mask] * true_max

    z = sum(reweighted.values())
    assert all(p == reweighted[mask] / z for mask, p in target.items())
    proxy = sum(weights[x] * max(separate[i, j] * direct[x, i] * direct[x, j] for i, j in pairs)
                for x in gates)
    assert 0 < proxy <= paid_positive
    assert paid_positive**2 <= len(pairs)**2 * sum(weights.values()) * proxy
    assert proxy / z <= paid_target
    assert (paid_target*z)**2 <= 4**2 * len(pairs)**2 * sum(weights.values()) * proxy

    passive_marginal = defaultdict(Q)
    for mask, _, p in h_plus:
        passive_marginal[mask & ((1 << len(passive))-1)] += p
    totals = [Q(0), Q(0), Q(0)]
    for mask, p in passive_marginal.items():
        roots = groups(6, passive, mask)
        cores = []
        for r in sorted({roots[x] for x in gates}):
            w = sum(weights[x] for x in gates if roots[x] == r)
            shut = [prod((1-t)/(1+t) for i, x, t in arms if i == terminal and roots[x] == r)
                    for terminal in ports]
            cores.append((r, w, shut))
        for k_mask, _, kp in k_plus:
            k_roots, _, _ = k_data[k_mask]
            masses = {}
            for g in set(k_roots[:3]):
                ids = [i for i in ports if k_roots[i] == g]
                masses[sum(1 << i for i in ids)] = sum(seeds[i] for i in ids)
            for i, amount in enumerate(positive_sector(cores, masses)):
                totals[i] += p*kp*amount
    assert totals == [z, z*true_rooted, z*true_maximum]


def check_two_mergers():
    # All simple hypergraphs on four distinct external groups, including disjoint bridges.
    nodes = tuple(1 << i for i in range(4))
    possible = [mask for mask in range(1, 16) if mask.bit_count() >= 2]
    strict = 0
    for mask in range(1 << len(possible)):
        edges = [edge for i, edge in enumerate(possible) if mask >> i & 1]
        def score(s):
            # Every incident pure cluster pays its mass, also for unused merges.
            return 5*s.bit_count() + sum(edge.bit_count() for edge in edges if edge & s)
        one = set(nodes) | set(edges)
        two = one | {a | b for a, b in combinations(edges, 2) if a & b}
        full = set(nodes)
        for edge in edges:
            meeting = {s for s in full if edge & s}
            full -= meeting
            full.add(sum(meeting))  # These bit sets are pairwise disjoint.
        best_two = max(map(score, two))
        best_full = max(map(score, full))
        assert max(map(score, one)) <= best_two <= best_full
        if best_full > best_two:
            strict += 1
            maximal = [a for a in edges if all(a == b or a & b != a for b in edges)]
            assert any((a & b and b & c) for a, b, c in permutations(maximal, 3))
    assert strict > 0


if __name__ == "__main__":
    check_seed_return()
    check_two_mergers()
    print("Verified pinning, the cut sum, the full FK recursion, and the two-merger obstruction.")
