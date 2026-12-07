"""Exact online erasure and completed-path weights on a six-site ladder."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import prod


EDGES = ((0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5))
EXP_J = (Q(3, 2), Q(2), Q(4, 3), Q(3, 2), Q(2), Q(3, 2), Q(2))
T = tuple((e*e - 1)/(e*e + 1) for e in EXP_J)
FULL = (1 << len(EDGES)) - 1
NEIGHBORS = {v: tuple((i, y if x == v else x) for i, (x, y) in enumerate(EDGES)
                      if v in (x, y)) for v in range(6)}


def source(a, b):
    return (1 << a) ^ (1 << b)


def boundary(mask):
    result = 0
    for i, (u, v) in enumerate(EDGES):
        if mask & (1 << i):
            result ^= source(u, v)
    return result


PARITIES = defaultdict(dict)
for support in range(FULL + 1):
    PARITIES[boundary(support)][support] = prod(
        (t for i, t in enumerate(T) if support & (1 << i)), start=Q(1))


@cache
def ht(allowed, sources=0):
    return sum((w for s, w in PARITIES[sources].items() if not s & ~allowed), start=Q(0))


@cache
def leg(allowed, a, b):
    return ht(allowed, source(a, b)) / ht(allowed)


@cache
def root_support(mask, a):
    reached = {a}
    for _ in range(6):
        for i, (u, v) in enumerate(EDGES):
            if mask & (1 << i) and (u in reached or v in reached):
                reached.update((u, v))
    return sum(1 << i for i, (u, _) in enumerate(EDGES) if mask & (1 << i) and u in reached)


def check_root_distance():
    weights = defaultdict(Counter)
    for state in product(range(3), repeat=len(EDGES)):
        mask = sum(1 << i for i, count in enumerate(state) if count)
        odd = sum(1 << i for i, count in enumerate(state) if count == 2)
        w = prod((1, (e + 1/e)/2 - 1, (e - 1/e)/2)[count] for e, count in zip(EXP_J, state))
        weights[boundary(odd)][mask] += w
    tested = 0
    for a, b in combinations_with_replacement(range(6), 2):
        candidates = weights[source(a, b)]
        original = Counter()
        for mask, w in candidates.items():
            original[root_support(mask, a)] += w
        mass = sum(original.values())
        for allowed in range(FULL + 1):
            updated = Counter()
            for mask, w in candidates.items():
                if not mask & ~allowed:
                    updated[root_support(mask, a)] += w
            kept = sum(updated.values())
            hit = sum((w for root, w in original.items() if root & ~allowed), start=Q(0)) / mass
            if kept:
                agreement = sum(min(w/kept, original[root]/mass) for root, w in updated.items())
                assert agreement + hit == 1
                r = leg(allowed, a, b)/leg(FULL, a, b)
                assert all(r*w/kept >= original[root]/mass for root, w in updated.items())
            else:
                assert hit == 1
            tested += 1
    return tested


def step_plan(paths, ends, policy):
    active = [i for i, path in enumerate(paths) if path[-1] != ends[i]]
    if not active:
        return None
    i = active[0] if policy == 0 else min(active, key=lambda j: (len(paths[j]), -j))
    edges = NEIGHBORS[paths[i][-1]]
    if policy:
        visited = {v for j, path in enumerate(paths) if j != i for v in path}
        edges = sorted(edges, key=lambda item: (item[1] not in visited, -item[0]))
    return i, edges


def crosses(paths, i, y):
    return any(y in path for j, path in enumerate(paths) if i != j)


def independent_reports(ends, starts, policy):
    clear = Counter()
    possibilities = [PARITIES[source(a, b)] for a, b in zip(starts, ends)]
    norm = prod(sum(options.values()) for options in possibilities)
    for samples in product(*(options.items() for options in possibilities)):
        paths = [(a,) for a in starts]
        checked = [0] * len(starts)
        while (plan := step_plan(paths, ends, policy)) is not None:
            i, edges = plan
            for e, y in edges:
                if checked[i] & (1 << e):
                    continue
                checked[i] |= 1 << e
                if samples[i][0] & (1 << e):
                    break
            else:
                raise AssertionError("missing odd exit")
            if crosses(paths, i, y):
                break
            paths[i] += (y,)
        else:
            clear[tuple(paths)] += prod(w for _, w in samples) / norm
    return clear


def common_reports(ends, starts, policy):
    weighted, bare, theta = {}, {}, {}

    def advance(paths, checked, allowed, chance, live):
        plan = step_plan(paths, ends, policy)
        if plan is None:
            key = tuple(paths)
            bare[key], weighted[key] = chance, live
            theta[key] = ht(allowed)*ht(FULL)**(len(paths)-1) / prod(ht(FULL & ~q) for q in checked)
            return
        i, edges = plan
        x = paths[i][-1]
        new_checks = checked[i]
        rest = allowed
        total = Q(0)
        for e, y in edges:
            mask = 1 << e
            if new_checks & mask:
                continue
            new_checks |= mask
            if not rest & mask:  # The visible canonical report includes this virtual even answer.
                continue
            rest ^= mask
            prob = T[e]*ht(rest, source(y, ends[i])) / ht(allowed, source(x, ends[i]))
            total += prob
            if not prob or crosses(paths, i, y):
                continue
            ratio = prod(leg(rest, path[-1], ends[j])/leg(allowed, path[-1], ends[j])
                         for j, path in enumerate(paths) if j != i and path[-1] != ends[j])
            if not ratio:
                continue
            tails, reports = list(paths), list(checked)
            tails[i] += (y,)
            reports[i] = new_checks
            advance(tails, reports, rest, chance*prob, live*prob*ratio)
        assert total == 1

    advance([(a,) for a in starts], [0]*len(starts), FULL, Q(1), Q(1))
    return bare, weighted, theta


def pairings(sites):
    if not sites:
        yield ()
        return
    for i in range(1, len(sites)):
        for rest in pairings(sites[1:i] + sites[i+1:]):
            yield ((sites[0], sites[i]),) + rest


@cache
def ordinary_paths(a, b, policy):
    records = Counter()
    for odd, w in PARITIES[source(a, b)].items():
        path = [a]
        asked = 0
        while path[-1] != b:
            neighbors = NEIGHBORS[path[-1]]
            if policy == 1 and len(path) % 3:
                neighbors = reversed(neighbors)
            for e, y in neighbors:
                bit = 1 << e
                if asked & bit:
                    continue
                asked |= bit
                if odd & bit:
                    path.append(y)
                    break
            else:
                raise AssertionError("missing exit in a source sector")
        records[tuple(path), asked] += w/ht(FULL)
    return records


def check_first_partner():
    # The second route can use a different ordering. Each weight already includes G(a,b).
    for marks in product(range(6), repeat=4):
        a, *others = marks
        wick = successful = collision = Q(0)
        for i, b in enumerate(others):
            c, d = others[:i] + others[i+1:]
            wick += leg(FULL, a, b)*leg(FULL, c, d)
            for (path, asked), w in ordinary_paths(a, b, 0).items():
                if c not in path[:-1] and d not in path[:-1]:
                    tie = 1 + int(c == b) + int(d == b)
                    successful += w*leg(FULL & ~asked, c, d)/tie
                for (other, _), mass in ordinary_paths(c, d, 1).items():
                    if set(path).intersection(other):
                        collision += w*mass
        actual = ht(FULL, source(marks[0], marks[1]) ^ source(marks[2], marks[3]))/ht(FULL)
        assert successful == actual
        assert wick - actual <= collision <= Q(3, 2)*(wick - actual)

    spin_rows = []
    for signs in product((-1, 1), repeat=6):
        w = prod(j**(signs[x]*signs[y]) for j, (x, y) in zip(EXP_J, EDGES))
        spin_rows.append((signs, w))
    z = sum(w for _, w in spin_rows)
    for f in ((1, 0, 0, 0, 0, 0), (1, 0, 2, 3, 0, 0), (1, 1, 2, 1, 3, 1)):
        def moment(order):
            return sum(w*sum(f[i]*s[i] for i in range(6))**order for s, w in spin_rows)/z
        v, fourth = moment(2), moment(4)
        for policy in (0, 1):
            reading = vertex_loss = Q(0)
            for a, b in product(range(6), repeat=2):
                for (path, asked), w in ordinary_paths(a, b, policy).items():
                    if not f[a]*f[b]:
                        continue
                    cut = FULL & ~asked
                    survivors = [i for i in range(6) if i not in path]
                    kept = sum(1 << j for j, (x, y) in enumerate(EDGES) if x in survivors and y in survivors)
                    punctured = sum(f[i]*f[j]*leg(kept, i, j) for i in survivors for j in survivors)
                    g = [wgt if i not in path[:-1] else 0 for i, wgt in enumerate(f)]
                    local = sum(g[i]*g[j]*leg(cut, i, j) for i in range(6) for j in range(6))
                    local -= f[b]*sum(g[i]*leg(cut, i, b) for i in range(6))
                    local += Q(f[b]**2, 3)
                    reading += f[a]*f[b]*w*local
                    vertex_loss += f[a]*f[b]*w*(v - punctured)
            deficit = 3*v*v - fourth
            assert 3*reading == fourth and deficit/3 <= vertex_loss <= deficit/2


@cache
def wick(allowed, sites):
    if not sites:
        return Q(1)
    return sum(leg(allowed, sites[0], sites[j])*wick(allowed, sites[1:j] + sites[j+1:])
               for j in range(1, len(sites)))


@cache
def wick_slope(allowed, sites, e):
    if not sites:
        return Q(0)
    u, v = EDGES[e]
    result = Q(0)
    for j in range(1, len(sites)):
        a, b = sites[0], sites[j]
        other = sites[1:j] + sites[j+1:]
        four = ht(allowed, source(a, b) ^ source(u, v))/ht(allowed)
        slope = four - leg(allowed, a, b)*leg(allowed, u, v)
        result += slope*wick(allowed, other) + leg(allowed, a, b)*wick_slope(allowed, other, e)
    return result


def check_unpaired(policy):
    charged_moves = terminal_meetings = 0

    @cache
    def survival(allowed, sites):
        nonlocal charged_moves, terminal_meetings
        if not sites:
            return Q(1)
        w = wick(allowed, sites)
        if not w:
            return Q(0)
        duplicates = [i for i in range(len(sites)-1) if sites[i] == sites[i+1]]
        eligible = [(i, e, y) for i, x in enumerate(sites) for e, y in NEIGHBORS[x]
                    if allowed & (1 << e)] if policy == 2 else []
        if eligible:
            # This policy queries even at a co-located pair before annihilating it.
            i, e, y = max(eligible, key=lambda row: (sites.count(sites[row[0]]), row[1], row[0]))
            rest = allowed ^ (1 << e)
            after = tuple(sorted(sites[:i] + sites[i+1:] + (y,)))
            scale = ht(rest)/(ht(allowed)*w)
            even, odd = scale*wick(rest, sites), scale*T[e]*wick(rest, after)
            assert 0 <= even + odd <= 1
            if len(sites) == 4:
                x = sites[i]
                charge = Q(0)
                for j, b in enumerate(sites):
                    if i == j:
                        continue
                    u, v = (value for index, value in enumerate(sites) if index not in (i, j))
                    charge += leg(allowed, x, b)*(leg(allowed, u, v) - leg(rest, u, v))
                assert 1 - even - odd == charge/w
            thermal = Q(0)
            for j, b in enumerate(sites):
                if i != j:
                    other = tuple(v for l, v in enumerate(sites) if l not in (i, j))
                    thermal += leg(allowed, sites[i], b)*wick_slope(allowed, other, e)
            assert thermal >= 0
            assert wick_slope(allowed, sites, e) + leg(allowed, sites[i], y)*w == wick(allowed, after) + thermal
            result = even*survival(rest, sites) + odd*survival(rest, after)
            charged_moves += 0 < even + odd < 1
        elif duplicates:
            i = duplicates[0] if policy == 0 else duplicates[-1]
            after = sites[:i] + sites[i+2:]
            probability = wick(allowed, after)/w
            assert 0 <= probability <= 1
            terminal_meetings += 0 < probability < 1
            result = probability*survival(allowed, after)
        else:
            i = 0 if policy == 0 else max(range(len(sites)),
                    key=lambda j: (sum(bool(allowed & (1 << e)) for e, _ in NEIGHBORS[sites[j]]), j))
            edges = NEIGHBORS[sites[i]]
            if policy:
                edges = sorted(edges, key=lambda item: (item[1] not in sites, -item[0]))
            result = total = Q(0)
            rest = allowed
            for e, y in edges:
                if not rest & (1 << e):
                    continue
                rest ^= 1 << e
                after = tuple(sorted(sites[:i] + sites[i+1:] + (y,)))
                probability = T[e]*ht(rest)*wick(rest, after)/(ht(allowed)*w)
                total += probability
                if probability:
                    result += probability*survival(rest, after)
            assert 0 <= total <= 1
            charged_moves += 0 < total < 1
        mask = 0
        for v in sites:
            mask ^= 1 << v
        assert result == ht(allowed, mask)/(ht(allowed)*w)
        return result

    for n in (2, 4, 6):
        for sites in combinations_with_replacement(range(6), n):
            survival(FULL, sites)
            if n <= 4:
                for z in range(6):
                    extra = Q(0)
                    for i, j in combinations(range(n), 2):
                        other = tuple(v for l, v in enumerate(sites) if l not in (i, j))
                        extra += 2*leg(FULL, sites[i], z)*leg(FULL, z, sites[j])*wick(FULL, other)
                    assert wick(FULL, tuple(sorted(sites + (z, z)))) == wick(FULL, sites) + extra
    assert charged_moves and terminal_meetings
    return survival.cache_info().misses


if __name__ == "__main__":
    roots = check_root_distance()
    tests = 0
    strict_tilt = strict_loss = False
    endpoint_pairs = (pairs for size in (4, 6) for sites in combinations(range(6), size)
                      for pairs in pairings(sites))
    for pairs in endpoint_pairs:
        starts, ends = zip(*pairs)
        for policy in (0, 1):
            original = independent_reports(ends, starts, policy)
            bare, weighted, theta = common_reports(ends, starts, policy)
            assert original.keys() == weighted.keys()
            for path, w in original.items():
                assert theta[path] >= 1
                assert 0 < weighted[path] <= bare[path]
                assert weighted[path] == w*theta[path]
                strict_tilt |= theta[path] > 1
                strict_loss |= weighted[path] < bare[path]
            tests += len(original)
    assert strict_tilt and strict_loss
    check_first_partner()
    states = sum(check_unpaired(policy) for policy in (0, 1, 2))
    print(f"Verified {roots} root/cut laws, {tests} individual noncolliding reports under two online schedules,"
          f" 1296 labeled four-point decompositions, six window/order erasure formulas and {states} Wick recursion states.")
