"""Exact first-contact transport on a 12-bond cube with tanh(beta)=1/3."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache

from check_ordered_bubble import component_mask, edges, full, g, pair, paths, roots, subsets, vertices
from check_prefix_escape import D, F, deleted_law, field, noise


@lru_cache(None)
def blue_roots(z):
    mass = defaultdict(Fraction)
    for a, fa in F.items():
        for b, fb in F.items():
            weight = fa * fb * g(full, z, a) * g(full, z, b)
            for mask, prob in roots(pair(z, a), pair(z, b), full, z):
                mass[mask] += weight * prob
    scale = field(full, z) ** 2
    assert sum(mass.values()) == scale
    return tuple((mask, weight / scale) for mask, weight in mass.items())


@lru_cache(None)
def survival(z, taboo):
    return sum(prob * field(domain, z, deleted)
               for (domain, deleted), prob in deleted_law(taboo)) / field(full, z)


@lru_cache(None)
def joint_visit(z, taboo, x):
    return sum(prob for mask, prob in blue_roots(z) if not mask & taboo and mask & (1 << x))


@lru_cache(None)
def blue_support(domain, z, c, d):
    # Both labelled source currents now live on the same, possibly deleted, graph.
    mandatory = defaultdict(Fraction)
    for first, p in subsets[pair(z, c)]:
        if first & ~domain:
            continue
        for second, q in subsets[pair(z, d)]:
            if not second & ~domain:
                mandatory[first | second] += p * q
    total = sum(mandatory.values())
    support = defaultdict(Fraction)
    for occupied, mass in mandatory.items():
        free = domain ^ occupied
        extra = free
        while True:
            count = free.bit_count()
            coin = Fraction(8 ** (count - extra.bit_count()), 9 ** count)
            support[occupied | extra] += mass * coin / total
            if extra == 0:
                break
            extra = (extra - 1) & free
    assert not total or sum(support.values()) == 1
    return tuple(support.items())


def exposed(graph, taboo):
    deleted = 0
    for vertex in vertices:
        if taboo & (1 << vertex) and not deleted & (1 << vertex):
            deleted |= component_mask(graph, vertex)
    incident = sum(1 << i for i, (a, b) in enumerate(edges)
                   if deleted & ((1 << a) | (1 << b)))
    return deleted, incident, graph & incident


def check_conditional_cavity():
    checked = 0
    for z, c, d, taboo in [(2, 1, 7, 1 << 0), (5, 0, 6, (1 << 7) | (1 << 3))]:
        # The report distinguishes occupied bonds inside every exposed component.
        direct = defaultdict(Fraction)
        for graph, prob in blue_support(full, z, c, d):
            report = exposed(graph, taboo)
            if report[0] & (1 << z):
                continue
            root = component_mask(graph, z)
            for x in D:
                if root & (1 << x):
                    direct[report, x] += prob
        report_law = defaultdict(Fraction)
        for graph, prob in noise.items():
            report_law[exposed(graph, taboo)] += prob
        for report, prob in report_law.items():
            deleted, incident, _ = report
            if deleted & ((1 << z) | (1 << c) | (1 << d)):
                scale = 0
                cavity = ()
            else:
                domain = full ^ incident
                scale = g(domain, z, c) * g(domain, z, d) / (g(full, z, c) * g(full, z, d))
                cavity = blue_support(domain, z, c, d)
            for x in D:
                q = sum(w for mask, w in cavity if component_mask(mask, z) & (1 << x))
                assert direct[report, x] == prob * scale * q
                checked += 1
    print("verified_visible_endpoints_and_full_cavity_reports", checked, sep="\t")


def runs():
    donor = defaultdict(Fraction)
    receiver = defaultdict(Fraction)
    majorant = defaultdict(Fraction)
    tests = set()
    for x in D:
        potential = field(full, x)
        for a, fa in F.items():
            for (trail, _), prob in paths(full, a, x):
                for mask, qb in blue_roots(x):
                    z = next(v for v in trail if mask & (1 << v))
                    donor[x, z] += fa * prob * potential ** 3 * qb

    for z in vertices:
        potential = field(full, z)
        for a, fa in F.items():
            for (trail, rest), prob in paths(full, a, z):
                taboo = sum(1 << v for v in set(trail[:-1]))
                q1 = survival(z, taboo)
                weight = fa * prob * potential ** 3
                for x in D:
                    red = g(rest, z, x) * field(full, x) / potential
                    blue = joint_visit(z, taboo, x)
                    bound = 2 * g(full, z, x) * field(full, x) / potential * q1
                    assert blue <= bound
                    tests.add((z, taboo, x))
                    receiver[x, z] += weight * red * blue
                    majorant[x, z] += weight * red * bound

    plant = sum(field(full, x) ** 4 for x in D)
    assert sum(donor.values()) == plant
    assert donor == receiver
    assert set(donor) == {(x, z) for x in D for z in vertices}
    assert all(receiver[key] <= majorant[key] for key in receiver)
    print("verified_donor_receiver_pairs", len(receiver), sep="\t")
    print("verified_marked_cavity_bounds", len(tests), sep="\t")
    check_conditional_cavity()
    print("hamming_distance", "probability", "upper_bound", "probability_decimal", sep="\t")
    for distance in range(4):
        keys = [k for k in receiver if (k[0] ^ k[1]).bit_count() == distance]
        obs = sum(receiver[k] for k in keys) / plant
        cap = sum(majorant[k] for k in keys) / plant
        print(distance, obs, cap, f"{float(obs):.12f}", sep="\t")
    outside = sum(v for (x, z), v in receiver.items() if z not in D) / plant
    print("new_root_outside_donor_domain", outside, f"{float(outside):.12f}", sep="\t")


if __name__ == "__main__":
    runs()
