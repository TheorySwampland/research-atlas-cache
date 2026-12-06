"""Exact folded-current checks against two reflected four-site Ising squares."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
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


def folded_table(seam=SEAM, sites=frozenset(range(4))):
    tab = defaultdict(list)
    for states in product(range(3), repeat=len(HALF)):
        if any(s and (i not in sites or j not in sites) for s, (i, j) in zip(states, HALF)):
            continue
        # With exp(2 beta)=2, the sums of weights for n=0, positive even,
        # and odd at coupling 2 beta are 1, cosh(2 beta)-1, sinh(2 beta).
        weight = prod((1, Q(1, 4), Q(3, 4))[s] for s in states)
        boundary = parity(i for s, ends in zip(states, HALF) if s == 2 for i in ends)
        groups = [g for g in components(states) if g[0] in sites]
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
    for groups, _, w in folded_table((Q(1),) * 4, sites)[0]:
        root = next(frozenset(g) for g in groups if u in g)
        law[root] += w
    total = sum(law.values())
    return {k: Q(w, total) for k, w in law.items()}


@cache
def double_spin_rows(sites, seam):
    labels = sorted(sites) + [i + 4 for i in sorted(sites)]
    rows = []
    for signs in product((-1, 1), repeat=len(labels)):
        s = dict(zip(labels, signs))
        aligned = sum(s[i + k] == s[j + k] for k in (0, 4)
                      for i, j in HALF if i in sites and j in sites)
        weight = 2**aligned * prod(1 / seam[i] for i in sites if s[i] == s[i + 4])
        rows.append((s, weight))
    return rows


@cache
def cross_pair(sites, a, b):
    if a not in sites or b not in sites:
        return Q(0)
    rows = double_spin_rows(sites, SEAM)
    return Q(sum(w * s[a] * s[b+4] for s, w in rows), sum(w for _, w in rows))


@cache
def single_pair(sites, a, b):
    if a not in sites or b not in sites:
        return Q(0)
    numerator = denominator = 0
    for signs in product((-1, 1), repeat=len(sites)):
        s = dict(zip(sorted(sites), signs))
        weight = 2**sum(s[i] == s[j] for i, j in HALF if i in sites and j in sites)
        denominator += weight
        numerator += weight * s[a] * s[b]
    return Q(numerator, denominator)


def check_surviving_root(table):
    full = frozenset(range(4))
    law = remaining_law(table)
    native = {sites: folded_table((Q(1),) * 4, sites) for sites in law}
    residual = {}
    pairs = {}
    strict_external = False
    for a, b in combinations_with_replacement(sorted(full), 2):
        joint = defaultdict(Counter)
        for sites, probability in law.items():
            if a not in sites or b not in sites:
                continue
            colors = native[sites]
            vacuum_mass = sum(w for _, _, w in colors[0])
            for groups, _, weight in colors[parity((a, b))]:
                root = next(frozenset(g) for g in groups if a in g)
                assert b in root
                joint[root][sites - root] += probability * weight / vacuum_mass
        roots = {root: sum(row.values()) for root, row in joint.items()}
        pairs[a, b] = roots
        for root, row in joint.items():
            if root not in residual:
                residual[root] = remaining_law(folded_table(SEAM, full - root))
            assert {u: w / roots[root] for u, w in row.items()} == residual[root]
        # Left side from independent single-copy spin sums in each surviving set.
        mean = Q(0)
        mixed = Counter()
        for sites, probability in law.items():
            if a not in sites or b not in sites:
                continue
            mass = probability * single_pair(sites, a, b)
            mean += mass
            for x in full - sites:
                mixed[x] += mass
        assert mean == sum(roots.values())
        for x in full:
            p = cross_pair(full, x, x)
            loss = Q(0)
            for root, mass in roots.items():
                delta = p - cross_pair(full - root, x, x)
                assert delta >= 0
                strict_external |= (x not in root and a != b and delta > 0)
                loss += mass * delta
            assert mean * p - mixed[x] == loss
    assert strict_external
    return pairs


def check_reflected_cumulant(table, pairs):
    full = frozenset(range(4))
    law = remaining_law(table)
    rows = double_spin_rows(full, SEAM)
    z = sum(w for _, w in rows)
    profiles = ((2, 0, 0, 0), (0, 1, 0, 2), (1, 2, 3, 1), (0, 0, 1, 0))
    for f, g in product(profiles, repeat=2):
        fourth = d2 = lr = dl = dr = Q(0)
        for spin, weight in rows:
            d = sum(f[i] * (spin[i] - spin[i+4]) for i in full)
            left = sum(g[i] * spin[i] for i in full)
            right = sum(g[i] * spin[i+4] for i in full)
            fourth += weight * d*d * left * right / z
            d2 += weight * d*d / z
            lr += weight * left * right / z
            dl += weight * d * left / z
            dr += weight * d * right / z
        loss = Q(0)
        for (a, b), records in pairs.items():
            factor = f[a] * f[b] * (1 if a == b else 2)
            for root, mass in records.items():
                residual_cross = sum(g[i] * g[j] * cross_pair(full - root, i, j)
                                     for i in full for j in full)
                loss += factor * mass * (lr - residual_cross)
        v = {sites: sum(f[i] * g[j] * single_pair(sites, i, j) for i in full for j in full)
             for sites in law}
        mean = sum(p * v[sites] for sites, p in law.items())
        variance = sum(p * (v[sites] - mean)**2 for sites, p in law.items())
        assert loss > 0 and variance > 0
        assert -(fourth - d2 * lr - 2 * dl * dr) / 2 == loss + variance


def check_symmetric_field(pairs):
    full = frozenset(range(4))
    rows = double_spin_rows(full, SEAM)
    z = sum(w for _, w in rows)
    for f in ((1, 0, 0, 0), (1, 0, 2, 0), (1, 2, 3, 1)):
        observed = Counter()
        for spin, weight in rows:
            symmetric = tuple(spin[i] + spin[i+4] for i in range(4))
            difference = sum(f[i] * (spin[i] - spin[i+4]) for i in full)
            observed[symmetric] += weight * difference**2 / (2*z)
        predicted = Counter()
        for (a, b), records in pairs.items():
            factor = f[a] * f[b] * (1 if a == b else 2)
            for root, mass in records.items():
                residual = double_spin_rows(full - root, SEAM)
                zi = sum(w for _, w in residual)
                for spin, weight in residual:
                    symmetric = tuple(spin.get(i, 0) + spin.get(i+4, 0) for i in range(4))
                    predicted[symmetric] += factor * mass * weight / zi
        assert predicted == observed


def check_successive_roots():
    full = frozenset(range(4))
    scale = half_moment(full, 2)
    neutral = (Q(1),) * 4
    base = folded_table(neutral, full)
    vacuum = sum(w for _, _, w in base[0])

    @cache
    def weighted_roots(sites):
        tab = folded_table(neutral, sites)
        denominator = sum(w for _, _, w in tab[0])
        result = Counter()
        for a, b in product(sorted(sites.intersection(WINDOW)), repeat=2):
            for groups, _, weight in tab[parity((a, b))]:
                root = next(frozenset(group) for group in groups if a in group)
                result[root] += weight / denominator
        v = half_moment(sites, 2)
        assert sum(result.values()) == v
        assert 3*v*v - half_moment(sites, 4) == 2*sum(
            w * (v - half_moment(sites - root, 2)) for root, w in result.items())
        return result

    reports = {(): Q(1)}
    for k in (1, 2, 3):
        updated = {}
        for prefix, mass in reports.items():
            sites = full.difference(*prefix)
            for root, weight in weighted_roots(sites).items():
                updated[prefix + (root,)] = mass * weight / scale
        reports = updated
        for prefix, mass in reports.items():
            assert reports[prefix[::-1]] == mass
        paired = Q(0)
        for marks in product(WINDOW, repeat=2*k):
            for groups, _, weight in base[parity(marks)]:
                chosen = [next(g for g in groups if a in g) for a in marks[::2]]
                if len(set(chosen)) == k and all(b in g for b, g in zip(marks[1::2], chosen)):
                    paired += weight
        assert paired / (vacuum * scale**k) == sum(reports.values())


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


def seam_strength(steps):
    seam = [Q(1)] * 4
    for u, decay in steps:
        seam[u] *= decay
    return tuple(seam)


@cache
def physical_budget(sites, seam):
    z = variance = cross = Q(0)
    for s, weight in double_spin_rows(sites, seam):
        left = sum(s[i] for i in WINDOW if i in sites)
        right = sum(s[i + 4] for i in WINDOW if i in sites)
        z += weight
        variance += weight * left**2
        cross += weight * left * right
    return variance / z, cross / z


def check_reveal(steps):
    # Compare every conditional mean with a separate spin enumeration.
    full = frozenset(range(4))
    current = Counter({full: Q(1)})
    flag_variance = shape_variance = Q(0)
    for i, (u, decay) in enumerate(steps):
        future = seam_strength(steps[i + 1:])
        before = seam_strength(steps[i:])
        t = (1 - decay) / (1 + decay)
        after = Counter()
        for sites, probability in current.items():
            if u not in sites:
                after[sites] += probability
                continue
            vacuum = folded_table(future, sites)[0]
            mass = sum(w for _, _, w in vacuum)
            p = Q(0)
            roots = Counter()
            for groups, factors, weight in vacuum:
                group, a = next((g, a) for g, a in zip(groups, factors) if u in g)
                h = (1 - a) / (1 + a)
                p += weight * h / mass
                roots[frozenset(group)] += weight * (1 + h) / mass
            b0, b1 = (1 - t) / (1 + t*p), t * (1 + p) / (1 + t*p)
            assert b0 + b1 == 1 and sum(roots.values()) == 1 + p
            v0, c0 = physical_budget(sites, before)
            vc, cc = physical_budget(sites, future)
            assert vc <= v0 and cc <= c0
            closed = vc - cc
            after[sites] += probability * b0
            first = second = Q(0)
            for root, w in roots.items():
                chance = w / (1 + p)
                vo, co = physical_budget(sites - root, future)
                assert vo <= vc and co <= cc
                after[sites - root] += probability * b1 * chance
                first += chance * (vo - co)
                second += chance * (vo - co)**2
            assert v0 - c0 == b0 * closed + b1 * first and first <= closed
            flag_variance += probability * b0 * b1 * (closed - first)**2
            shape_variance += probability * b1 * (second - first**2)
        current = after
    expected = remaining_law(folded_table(seam_strength(steps)))
    assert current == expected
    mean = sum(p * half_moment(s, 2) for s, p in expected.items())
    total = sum(p * (half_moment(s, 2) - mean)**2 for s, p in expected.items())
    assert flag_variance > 0 and shape_variance > 0
    assert flag_variance + shape_variance == total


def single_current(sites):
    # Here beta = log(2), so all integrated weights are rational.
    table = defaultdict(list)
    for states in product(range(3), repeat=len(HALF)):
        if any(s and (x not in sites or y not in sites) for s, (x, y) in zip(states, HALF)):
            continue
        weight = prod((Q(1), Q(1, 4), Q(3, 4))[s] for s in states)
        mask = sum(1 << i for i, s in enumerate(states) if s)
        boundary = parity(x for s, ends in zip(states, HALF) if s == 2 for x in ends)
        table[boundary].append((mask, weight))
    return table


def check_magnetic_cut():
    # Sum both currents, before and after restricting the physical source graph.
    full = single_current(range(4))
    groups = {mask: components([(mask >> i) & 1 for i in range(4)]) for mask in range(16)}
    restored = False
    for site_mask in range(16):
        sites = {x for x in range(4) if site_mask & (1 << x)}
        edges = sum(1 << i for i, (x, y) in enumerate(HALF) if x in sites and y in sites)
        inside = single_current(sites)
        for a, b in combinations_with_replacement(sorted(sites), 2):
            source = parity((a, b))
            weight = Q(0)
            for outer, w in full[source]:
                restricted = outer & edges
                bare = any(a in g and b in g for g in groups[restricted])
                for vacuum, v in inside[0]:
                    if any(a in g and b in g for g in groups[restricted | vacuum]):
                        weight += w * v
                        restored |= not bare
            assert weight == sum(w for _, w in full[0]) * sum(w for _, w in inside[source])
    assert restored  # A genuine bypass occurs on this graph.


def main():
    table = folded_table()
    rows = spin_rows()
    for k in (1, 2, 3):
        check_moments(table, rows, k)
    check_fixed_source(table)
    check_ghost(table, rows)
    pairs = check_surviving_root(table)
    check_reflected_cumulant(table, pairs)
    check_symmetric_field(pairs)
    check_successive_roots()
    check_one_step(table)
    steps = ((1, Q(1, 2)), (0, Q(1, 2)), (1, Q(2, 3)), (2, Q(1, 2)))
    check_reveal(steps)
    check_reveal(steps[::-1])
    check_magnetic_cut()
    print("Verified moments through order six, all 40 paired-root covariance identities and conditional laws,"
          " 16 smoothed reflected cumulants, three complete tilted symmetric-field laws,"
          " three successive pairing masses, two terminal reveal orders, and magnetic survival in every subdomain.")


if __name__ == "__main__":
    main()
