"""Exact folded-current checks against two reflected four-site Ising squares."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb, factorial, prod


HALF = ((0, 1), (1, 2), (2, 3), (3, 0))
WINDOW = (0, 1, 3)
# exp(-2 j) at each site. The fourth site has no seam.
SEAM = (Q(1, 2), Q(1, 3), Q(1, 2), Q(1))


def components(states):
    labels = list(range(4))
    for state, (i, j) in zip(states, HALF):
        if state:
            old, new = labels[j], labels[i]
            labels = [new if x == old else x for x in labels]
    return [tuple(i for i in range(4) if labels[i] == tag) for tag in set(labels)]


def parity(sites):
    mask = 0
    for site in sites:
        mask ^= 1 << site
    return mask


def folded_table(seam=SEAM):
    tab = defaultdict(list)
    for states in product(range(3), repeat=len(HALF)):
        # With exp(2 beta)=2, the sums of weights for n=0, positive even,
        # and odd at coupling 2 beta are 1, cosh(2 beta)-1, sinh(2 beta).
        weight = prod((1, Q(1, 4), Q(3, 4))[s] for s in states)
        boundary = parity(i for s, ends in zip(states, HALF) if s == 2 for i in ends)
        groups = components(states)
        attenuations = [prod(seam[i] for i in group) for group in groups]
        uncharged = weight * prod(1 + a for a in attenuations)
        tab[boundary].append((groups, attenuations, uncharged))
    return tab


def spin_rows():
    rows = []
    for spin in product((-1, 1), repeat=8):
        aligned = sum(spin[i + off] == spin[j + off] for i, j in HALF for off in (0, 4))
        weight = 2**aligned * prod(1 / SEAM[u] for u in range(4) if spin[u] == spin[u + 4])
        left = sum(spin[i] for i in WINDOW)
        right = sum(spin[i + 4] for i in WINDOW)
        rows.append((left, right, weight))
    return rows


def check_moments(table, rows, k):
    order = 2 * k
    weights = [Q(0) for _ in range(order + 1)]
    negative = [Q(0) for _ in range(k + 1)]
    marked_weight = Q(0)
    for marks in combinations_with_replacement(WINDOW, order):
        multiplicity = factorial(order) // prod(factorial(m) for m in Counter(marks).values())
        for groups, attenuations, uncharged in table[parity(marks)]:
            w = multiplicity * uncharged
            marked_weight += w
            marked_groups = [(sum(x in group for x in marks), a)
                             for group, a in zip(groups, attenuations) if any(x in group for x in marks)]
            for n, _ in marked_groups:
                assert n % 2 == 0
            for signs in product((1, -1), repeat=len(marked_groups)):
                probability = prod((1 if sign == 1 else a) / (1 + a)
                                   for sign, (_, a) in zip(signs, marked_groups))
                minus = sum(n for sign, (n, _) in zip(signs, marked_groups) if sign == -1)
                negative[minus // 2] += w * probability
                for right in range(order + 1):
                    # The labels sent to the right are a uniform subset, including repeats as labels.
                    signed_count = sum((-1)**j * comb(minus, j) * comb(order - minus, right - j)
                                       for j in range(max(0, right - order + minus), min(minus, right) + 1))
                    weights[right] += w * probability * signed_count / comb(order, right)
    reference = sum(w * l**order for l, _, w in rows)
    for right, total in enumerate(weights):
        physical = sum(w * l**(order - right) * r**right for l, r, w in rows)
        assert total / marked_weight == physical / reference
    for i, total in enumerate(negative):
        physical = sum(w * (l + r)**(order - 2*i) * (l - r)**(2*i) for l, r, w in rows)
        assert total / marked_weight == comb(order, 2*i) * physical / (2**order * reference)


def half_moment(exterior, order):
    sites = sorted(exterior)
    numerator = denominator = 0
    for spins in product((-1, 1), repeat=len(sites)):
        s = dict(zip(sites, spins))
        w = 2**sum(s[i] == s[j] for i, j in HALF if i in s and j in s)
        numerator += w * sum(s[i] for i in WINDOW if i in s)**order
        denominator += w
    return Q(numerator, denominator)


def check_fixed_source(table):
    for a in ((), (0, 2), (0, 1, 2, 3)):
        moments = []
        for order in (0, 2, 4):
            total = 0
            for spins in product((-1, 1), repeat=4):
                w = 2**sum(spins[i] == spins[j] for i, j in HALF)
                total += w * prod(spins[i] for i in a) * sum(spins[i] for i in WINDOW)**order
            moments.append(total)
        mass = one = cross = Q(0)
        for marks in product(WINDOW, repeat=4):
            for groups, factors, weight in table[parity(marks)]:
                red = (*a, *marks[:2])
                if any(sum(i in g for i in red) % 2 for g in groups):
                    continue
                w = weight * prod(2 / (1 + v) for v in factors)
                mass += w
                marked = [g for g in groups if any(i in g for i in marks)]
                if len(marked) == 1:
                    one += w
                elif all(sum(i in g for i in marks[:2]) == 1 for g in marked):
                    cross += w
        h, b, c = moments
        assert 1 - Q(c * h, 3 * b**2) == (Q(2, 3) * one + cross) / mass


def remaining_law(table):
    vacuum = table[0]
    mass = sum(w for _, _, w in vacuum)
    domain_law = Counter()
    for groups, factors, weight in vacuum:
        for wired in product((False, True), repeat=len(groups)):
            probability = prod((1 - a if on else 2*a) / (1 + a)
                               for on, a in zip(wired, factors))
            if probability:
                exterior = frozenset(i for on, g in zip(wired, groups) if not on for i in g)
                domain_law[exterior] += probability * weight / mass
    assert sum(domain_law.values()) == 1
    return domain_law


def check_ghost(table, rows):
    domain_law = remaining_law(table)
    z = sum(w for _, _, w in rows)
    for n in (2, 4, 6):
        predicted = sum(p * sum(comb(n, j) * (-1)**j * half_moment(sites, j)
                                * half_moment(sites, n - j) for j in range(n + 1))
                        for sites, p in domain_law.items())
        actual = sum(w * (l - r)**n for l, r, w in rows) / z
        assert predicted == actual
    v = {sites: half_moment(sites, 2) for sites in domain_law}
    mean = sum(p * v[sites] for sites, p in domain_law.items())
    variance = sum(p * (v[sites] - mean)**2 for sites, p in domain_law.items())
    second = sum(w * (l + r)**2 for l, r, w in rows) / z
    fourth = sum(w * (l + r)**4 for l, r, w in rows) / z
    assert 0 < 6 * variance <= 3 * second**2 - fourth


def free_root_law(sites, u):
    law = Counter()
    for states in product(range(3), repeat=len(HALF)):
        if any(s and (i not in sites or j not in sites) for s, (i, j) in zip(states, HALF)):
            continue
        if parity(i for s, ends in zip(states, HALF) if s == 2 for i in ends):
            continue
        groups = [g for g in components(states) if g[0] in sites]
        root = next(frozenset(g) for g in groups if u in g)
        law[root] += 2**len(groups) * prod((1, Q(1, 4), Q(3, 4))[s] for s in states)
    total = sum(law.values())
    return {k: Q(w, total) for k, w in law.items()}


def check_one_step(table):
    old = remaining_law(table)
    u = 1
    decay = Q(2, 5)  # exp(-2 delta)
    t = (1 - decay) / (1 + decay)
    p = sum(probability for sites, probability in old.items() if u not in sites)
    predicted = Counter()
    for sites, probability in old.items():
        weight = probability / (1 + t*p)
        if u not in sites:
            predicted[sites] += weight * (1 + t)
        else:
            predicted[sites] += weight * (1 - t)
            for root, chance in free_root_law(sites, u).items():
                predicted[sites - root] += weight * t * chance
    new = list(SEAM)
    new[u] *= decay
    assert predicted == remaining_law(folded_table(new))


def main():
    table = folded_table()
    rows = spin_rows()
    for k in (1, 2, 3):
        check_moments(table, rows, k)
    check_fixed_source(table)
    check_ghost(table, rows)
    check_one_step(table)
    print("Verified source allocations, sign counts and domain moments through order six, and the one-bond domain law.")


if __name__ == "__main__":
    main()
