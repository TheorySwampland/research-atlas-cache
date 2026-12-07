"""Exact exhausted magnetic routes, FK splitting, local response and bridge repair on a ladder."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement, product
from math import comb, prod

from check_common_exploration import EDGES, EXP_J, FULL, NEIGHBORS, PARITIES, T, ht, leg, source
from check_partner import component
from check_shore import components, joint, spins


def subs(mask):
    part = mask
    while True:
        yield part
        if part == 0:
            break
        part = (part - 1) & mask


def sites(mask):
    return tuple(v for v in range(6) if mask & (1 << v))


@cache
def parts(opened):
    return tuple(components(opened))


@cache
def mass(f, part):
    return sum(f[v] for v in sites(part))


@cache
def fk(allowed):
    weights = {s: 2**len(parts(s)) * prod(
        (j*j-1 for i, j in enumerate(EXP_J) if s & (1 << i)), start=Q(1))
        for s in subs(allowed)}
    z = sum(weights.values())
    return {s: w/z for s, w in weights.items()}


def next_query(allowed, x, policy):
    edges = NEIGHBORS[x]
    if policy and allowed.bit_count() % 3:
        edges = reversed(edges)
    return next(((e, y) for e, y in edges if allowed & (1 << e)), None)


@cache
def trace(allowed, x, odd, policy):
    history = []
    while (move := next_query(allowed, x, policy)) is not None:
        e, y = move
        history.append((allowed, x, e))
        allowed ^= 1 << e
        if odd & (1 << e):
            x = y
    return tuple(history), allowed, x


@cache
def sector(omega, a, b):
    return tuple(eta for eta in PARITIES[source(a, b)] if not eta & ~omega)


@cache
def moment(allowed, f, n):
    return sum(w*sum(k*s for k, s in zip(f, signs))**n for signs, w in spins(allowed).items())


@cache
def star_moment(allowed, b, f, n):
    rest = tuple(k if i != b else 0 for i, k in enumerate(f))
    assert not any(allowed & (1 << e) for e, _ in NEIGHBORS[b])
    return sum(comb(n, i)*moment(allowed, rest, n-i)*Q(f[b]**i, i+1)
               for i in range(0, n+1, 2))


@cache
def single(allowed, e, f):
    u, v = EDGES[e]
    rest = allowed ^ (1 << e)
    alpha = 1/(1+T[e]*leg(rest, u, v))
    mean_y = mean_i = mean_yi = detached = Q(0)
    patch = (1 << e) | sum(1 << i for i, _ in NEIGHBORS[u] if i != e)
    exterior = defaultdict(lambda: [Q(0)]*4)
    for opened, w in fk(rest).items():
        a, b = component(opened, u), component(opened, v)
        y = sum(mass(f, k)**2 for k in parts(opened))
        i = int(a == b)
        mean_y += w*y
        mean_i += w*i
        mean_yi += w*y*i
        if not i:
            detached += 2*w*mass(f, a)*mass(f, b)
        row = exterior[opened & ~patch]
        for j, number in enumerate((1, y, i, y*i)):
            row[j] += w*number
    direct = alpha*T[e]*detached
    thermal = alpha*T[e]*(mean_yi-mean_y*mean_i)
    local = Q(0)
    for w, yw, iw, yiw in exterior.values():
        assert yiw >= yw*iw/w
        local += yiw-yw*iw/w
    local *= alpha*T[e]
    epsilon = min((*T, *(1/(j*j) for j in EXP_J)))
    assert 0 <= local <= thermal
    assert local*epsilon**(rest & patch).bit_count() <= direct
    assert direct + thermal == moment(allowed, f, 2) - moment(rest, f, 2)
    red_bridge_weight = Q(0)
    for opened, w in fk(allowed).items():
        if opened & (1 << e):
            without = opened ^ (1 << e)
            a, b = component(without, u), component(without, v)
            if a != b:
                red_bridge_weight += 2*w*mass(f, a)*mass(f, b)
    assert direct == red_bridge_weight
    return direct, thermal


def check_route(f, policy):
    v, fourth, sixth = (moment(FULL, f, n) for n in (2, 4, 6))
    deficit = 3*v*v - fourth
    k6 = sixth - 15*fourth*v + 30*v**3
    mean_star = Counter()
    observed_loss = terminal_cost = size_lost = sum_sixth = Q(0)
    for a, b in product(range(6), repeat=2):
        if not f[a]*f[b]:
            continue
        for odd, w in PARITIES[source(a, b)].items():
            p = f[a]*f[b]*w/(ht(FULL)*v)
            steps, kept, terminal = trace(FULL, a, odd, policy)
            assert terminal == b
            for n in (2, 4, 6):
                mean_star[n] += p*star_moment(kept, b, f, n)
            observed_loss += p*(v-moment(kept, f, 2))
            terminal_cost += p*f[b]**2
            vstar = star_moment(kept, b, f, 2)
            kstar = 3*vstar**2-star_moment(kept, b, f, 4)
            sum_sixth += p*(15*v*(v-vstar)**2 + 5*v*(deficit-kstar))
            for allowed, x, e in steps:
                g = sum(f[u]*leg(allowed, u, x) for u in range(6))
                direct, _ = single(allowed, e, f)
                size_lost += p*direct/g
            size_lost += p*f[b]
    for n in mean_star:
        assert (n+1)*v*mean_star[n] == moment(FULL, f, n+2)
    assert observed_loss == deficit/(3*v)-2*terminal_cost/3 and sum_sixth == k6
    third = sum(w*sum(mass(f, k)**3 for k in parts(s)) for s, w in fk(FULL).items())
    assert size_lost == third/v
    return observed_loss/v


def tree_family(omega, allowed, x, policy):
    move = next_query(allowed, x, policy)
    if move is None:
        yield {x: allowed}, Q(1)
        return
    e, y = move
    bit = 1 << e
    rest = allowed ^ bit
    if not omega & bit:
        yield from tree_family(omega, rest, x, policy)
    elif component(omega & rest, x) == component(omega & rest, y):
        for tip in (x, y):
            for family, w in tree_family(omega, rest, tip, policy):
                yield family, w/2
    else:
        for left, p in tree_family(omega, rest, x, policy):
            for right, q in tree_family(omega, rest, y, policy):
                assert left.keys().isdisjoint(right)
                yield left | right, p*q


def check_trees():
    families = 0
    hosts = (FULL, FULL ^ (1 << 4), FULL ^ (1 << 5), 0b1001111, 0b0110101, 0)
    for omega, a, policy in product(hosts, range(6), (0, 1)):
        cluster = component(omega, a)
        vertices = sites(cluster)
        marginals = {b: Counter() for b in vertices}
        for family, weight in tree_family(omega, FULL, a, policy):
            assert set(family) == set(vertices)
            for b, kept in family.items():
                marginals[b][kept] += weight
            for triple in combinations_with_replacement(vertices, 3):
                split = 0
                for i, b in enumerate(triple):
                    c, d = triple[:i] + triple[i+1:]
                    split += component(omega & family[b], c) != component(omega & family[b], d)
                assert split == 2*int(len(set(triple)) > 1)
            families += 1
        # Test predecessor-set flow of independently colored residual components.
        balance = Counter()
        for b in vertices:
            observed = Counter()
            etas = sector(omega, a, b)
            for odd in etas:
                _, kept, terminal = trace(FULL, a, odd, policy)
                assert terminal == b
                p = Q(1, len(etas))
                observed[kept] += p
                detached = [k for k in parts(omega & kept) if k & cluster and k != (1 << b)]
                for flags in product((0, 1), repeat=len(detached)):
                    before = sum(k for k, yes in zip(detached, flags) if yes)
                    edge_mass = p/2**len(detached)
                    balance[before] += edge_mass
                    balance[before | (1 << b)] -= edge_mass
            assert observed == marginals[b]
        assert all(balance[s] == int(s == 0)-int(s == cluster) for s in subs(cluster))
    return families


@cache
def quotient_distance(opened, retired, one, other):
    layer = {one}
    reached = {one}
    distance = 0
    while other not in layer:
        nxt = set()
        for i, (x, y) in enumerate(EDGES):
            if retired & (1 << i):
                a, b = component(opened, x), component(opened, y)
                if a in layer:
                    nxt.add(b)
                if b in layer:
                    nxt.add(a)
        layer = nxt - reached
        assert layer
        reached.update(layer)
        distance += 1
    return distance


def check_batch(f, policy, loss):
    v = moment(FULL, f, 2)
    count = triple = different = paid = Q(0)
    t = min(T)
    for omega, w in fk(FULL).items():
        for cluster in parts(omega):
            m = mass(f, cluster)
            count += w*m**4
            triple += w*m*sum(f[x]**3 for x in sites(cluster))
            for a, b in product(sites(cluster), repeat=2):
                if not f[a]*f[b]:
                    continue
                etas = sector(omega, a, b)
                p = w*f[a]*f[b]/len(etas)
                for odd in etas:
                    _, kept, _ = trace(FULL, a, odd, policy)
                    net = kept & omega
                    pieces = [k for k in parts(net) if k & cluster and mass(f, k)]
                    for i, one in enumerate(pieces):
                        for other in pieces[i+1:]:
                            pair = 2*mass(f, one)*mass(f, other)*p
                            d = quotient_distance(net, FULL ^ kept, one, other)
                            different += pair
                            paid += pair*t**d
    assert different == 2*(count-triple)/3
    assert paid/v**2 <= loss


def bernoulli(mask, p):
    for s in subs(mask):
        yield s, prod((k if s & (1 << i) else 1-k
                       for i, k in enumerate(p) if mask & (1 << i)), start=Q(1))


@cache
def shell_response(allowed, edge, c, d):
    x, y = EDGES[edge]
    bit = 1 << edge
    rest = allowed ^ bit
    rows = []
    direct = Q(0)
    for mask, w in fk(rest).items():
        marks = component(mask, c) == component(mask, d)
        tied = component(mask, x) == component(mask, y)
        rows.append((mask, w, int(marks), int(tied)))
        if not marks and component(mask | bit, c) == component(mask | bit, d):
            direct += w
    # Reveal the far bonds, then the near ones, on the very same FK sample.
    close = sum(1 << i for i, ends in enumerate(EDGES) if x in ends or y in ends)
    cumulative = []
    for revealed in (0, rest & ~close, rest):
        groups = defaultdict(lambda: [Q(0)]*3)
        for mask, w, marks, tied in rows:
            g = groups[mask & revealed]
            g[0] += w
            g[1] += w*marks
            g[2] += w*tied
        cumulative.append(sum(m*i/w for w, m, i in groups.values()))
    assert cumulative[0] <= cumulative[1] <= cumulative[2]
    factor = T[edge]/(1+T[edge]*leg(rest, x, y))
    total = factor*(direct + cumulative[2]-cumulative[0])
    assert total == leg(allowed, c, d)-leg(rest, c, d)
    return total


@cache
def quotient_leg(opened, retired, c, d):
    total = connected = Q(0)
    for extra in subs(retired):
        combined = opened | extra
        w = 2**len(parts(combined))*prod(
            (j*j-1 for i, j in enumerate(EXP_J) if extra & (1 << i)), start=Q(1))
        total += w
        if component(combined, c) == component(combined, d):
            connected += w
    return connected/total


@cache
def contact_reading(kept, trace_sites, c, d):
    retired = FULL ^ kept

    def included(part):
        if part & trace_sites:
            return Q(1)
        miss = Q(1)
        for i, (u, v) in enumerate(EDGES):
            if retired & (1 << i) and (((1 << u) & part and (1 << v) & trace_sites)
                                      or ((1 << v) & part and (1 << u) & trace_sites)):
                miss *= 1-T[i]
        return 1-miss

    both = restored = Q(0)
    for opened, w in fk(kept).items():
        a, b = component(opened, c), component(opened, d)
        if a != b:
            p = w*included(a)*included(b)
            both += p
            if p:
                restored += p*quotient_leg(opened, retired, c, d)
    return both, restored


@cache
def split_reading(allowed, tip, e, target, c, d):
    x, y = EDGES[e]
    rest = allowed ^ (1 << e)
    total = Q(0)
    for opened, w in fk(rest).items():
        left, right = component(opened, x), component(opened, y)
        if left != right and (left | right) & (1 << target):
            if {component(opened, c), component(opened, d)} == {left, right}:
                total += w
    return total*T[e]/((1+T[e]*leg(rest, x, y))*leg(allowed, tip, target))


def check_four_windows():
    tests = 0
    for a, b, c, d in product(range(6), repeat=4):
        if len({a, b, c, d}) != 4:
            continue
        tail = (b, c, d)
        wick = sum(leg(FULL, a, q)*leg(FULL, *tail[:i], *tail[i+1:]) for i, q in enumerate(tail))
        fourth = ht(FULL, source(a, b) ^ source(c, d))/ht(FULL)
        all_together = sum(w for net, w in fk(FULL).items()
                           if all(component(net, a) == component(net, x) for x in tail))
        for policy in (0, 1):
            value = supplied = transmitted = split = Q(0)
            for i, q in enumerate(tail):
                u, v = sorted(tail[:i]+tail[i+1:])
                for eta, w in PARITIES[source(a, q)].items():
                    steps, kept, terminal = trace(FULL, a, eta, policy)
                    value += w*sum(shell_response(h, e, u, v) for h, _, e in steps)/ht(FULL)
                    split += w*sum(split_reading(h, x, e, q, u, v) for h, x, e in steps)/ht(FULL)
                    trace_sites = (1 << terminal) | sum(1 << x for x in {x for _, x, _ in steps})
                    both, restored = contact_reading(kept, trace_sites, u, v)
                    supplied += w*both/ht(FULL)
                    transmitted += w*restored/ht(FULL)
            assert value == wick-fourth
            assert supplied == split == 2*all_together and transmitted <= value
            tests += 1
    return tests


def transfer_block(labels, odds, a, b, b_sign):
    kinds = sorted(set(labels) - {a, b})
    matrix = [[Q(0), Q(0)], [Q(0), Q(0)]]
    for values in product((0, 1), repeat=len(kinds)):
        signs = dict(zip(kinds, values))
        signs[a], signs[b] = 1, b_sign
        w = prod((v for s, t, v in zip(labels, labels[1:], odds) if signs[s] == signs[t]), start=Q(1))
        matrix[signs[labels[0]]][signs[labels[-1]]] += w
    return matrix


def transfer_leg(labels, odds, a, b, block_length):
    partitions = []
    for b_sign in (1, 0):
        vector = [Q(1), Q(1)]
        for start in range(0, len(odds), block_length):
            end = min(len(odds), start+block_length)
            table = transfer_block(labels[start:end+1], odds[start:end], a, b, b_sign)
            vector = [sum(vector[i]*table[i][j] for i in (0, 1)) for j in (0, 1)]
        partitions.append(sum(vector))
    return (partitions[0]-partitions[1])/sum(partitions)


def check_unfolding():
    cases = 0
    strict = False
    for start, target, policy in ((0, 4, 0), (2, 3, 1), (4, 4, 0), (5, 0, 1)):
        for eta in sector(FULL, start, target):
            steps, kept, _ = trace(FULL, start, eta, policy)
            walk = [start]
            odds = []
            for _, x, e in steps:
                assert x == walk[-1]
                u, v = EDGES[e]
                y = v if u == x else u
                walk.append(y)
                if eta & (1 << e):
                    odds.append(EXP_J[e]**2)
                else:
                    walk.append(x)
                    odds.extend((EXP_J[e], EXP_J[e]))
            for opened in sorted(set((0, kept, kept & 0b1010101))):
                labels = [component(opened, x) for x in walk]
                for a, b in combinations_with_replacement(sorted(set(labels)), 2):
                    if a == b:
                        continue
                    marked = [i for i, k in enumerate(labels) if k in (a, b)]
                    base = Q(0)
                    for i, j in zip(marked, marked[1:]):
                        if labels[i] != labels[j]:
                            u = prod((v-1)/(v+1) for v in odds[i:j])
                            base = (base+u)/(1+base*u)
                    size = 1
                    value = base
                    while size < 2*len(odds):
                        nxt = transfer_leg(labels, odds, a, b, size)
                        assert nxt >= value
                        value = nxt
                        size *= 2
                    original = quotient_leg(opened, FULL ^ kept, sites(a)[0], sites(b)[0])
                    assert value == original
                    strict |= value > base
                    cases += 1
    assert strict
    return cases


def partial_gluing(opened, left, right, shared, a, b):
    names = {}
    tied = {component(opened, s) for s in shared}

    def label(side, v):
        part = component(opened, v)
        key = (None if part in tied else side, part)
        if key not in names:
            names[key] = len(names)
        return names[key]

    ends = label(0, a), label(1, b)
    bonds = []
    for side, subgraph in enumerate((left, right)):
        for e, (x, y) in enumerate(EDGES):
            if subgraph & (1 << e):
                j = EXP_J[e]
                bonds.append((label(side, x), label(side, y), j.numerator**2, j.denominator**2))
    total = moment_sum = 0
    for spins in product((-1, 1), repeat=len(names)):
        w = prod(same if spins[x] == spins[y] else other for x, y, same, other in bonds)
        total += w
        moment_sum += w*spins[ends[0]]*spins[ends[1]]
    return Q(moment_sum, total)


def check_spatial_merges():
    tests = 0
    strict = False
    for opened in (0, 1 << 5, (1 << 3) | (1 << 5)):
        groups = tuple(sites(p)[0] for p in parts(opened))
        for initial in (0b0010101, 0b0110101, 0b1011010, 0b1110000):
            left = initial & ~opened
            right = FULL & ~(left | opened)
            for a, b, c, d in combinations_with_replacement(groups, 4):
                if len({a, b, c, d}) < 4:
                    continue
                h, k = (quotient_leg(opened, net, a, b) for net in (left, right))
                x, y = (quotient_leg(opened, left, end, c) for end in (a, b))
                u, v = (quotient_leg(opened, right, end, c) for end in (a, b))
                level = (h+k)/(1+h*k)
                added = (h+k+x*v+y*u)/(1+h*k+x*u+y*v)
                assert level == partial_gluing(opened, left, right, (a, b), a, b)
                assert added == partial_gluing(opened, left, right, (a, b, c), a, b)
                full = quotient_leg(opened, left | right, a, b)
                assert level <= added <= full
                p = quotient_leg(opened, left, a, d)
                q = quotient_leg(opened, right, b, d)
                rho = quotient_leg(opened, left, c, d)*quotient_leg(opened, right, c, d)
                relays = (x*v+p*q)/(1+rho)
                assert relays == partial_gluing(opened, left, right, (c, d), a, b)
                assert relays <= full
                strict |= level < added
                tests += 1
    assert strict
    return tests


def check_coupled_support(allowed, c, d):
    # First construct (L, red FK) by its parity kernel and conditional repair coins.
    pair = Counter()
    pr = tuple(t/(1+t) for t in T)
    for red in sector(allowed, c, d):
        for blue in sector(allowed, c, c):
            w = PARITIES[source(c, d)][red]*PARITIES[0][blue]/(ht(allowed, source(c, d))*ht(allowed))
            same_even = allowed & ~(red | blue)
            for both, v in bernoulli(same_even, tuple(t*t for t in T)):
                support = both | red | blue
                for colored, u in bernoulli(blue & ~red, T):
                    red_inside = red | both | colored
                    for outside, q in bernoulli(allowed & ~support, pr):
                        pair[support, red_inside | outside] += w*v*u*q
    support_law = Counter()
    for (s, _), w in pair.items():
        support_law[s] += w
    currents = joint(allowed, allowed, source(c, d), 0)
    norm = sum(currents.values())
    assert support_law == {s: Q(w, norm) for s, w in currents.items()}

    # Independently draw ordinary FK graphs, then uniform binary flows inside them.
    direct = Counter()
    g = leg(allowed, c, d)
    for red_fk, wr in fk(allowed).items():
        eta_r = sector(red_fk, c, d)
        if not eta_r:
            continue
        for blue_fk, wb in fk(allowed).items():
            eta_b = sector(blue_fk, c, c)
            w = wr*wb/(g*len(eta_r)*len(eta_b))
            for r, b in product(eta_r, eta_b):
                direct[r | b | (red_fk & blue_fk), red_fk] += w
    assert pair == direct
    repairs = 0
    for (s, red_fk), w in pair.items():
        for e, (x, y) in enumerate(EDGES):
            bit = 1 << e
            if not s & bit or component(s ^ bit, c) == component(s ^ bit, d):
                continue
            assert red_fk & bit
            if component(red_fk ^ bit, c) == component(red_fk ^ bit, d):
                etas = sector(red_fk, c, d)
                assert 2*sum(not r & bit for r in etas) == len(etas)
                repairs += 1
    return len(pair), repairs


if __name__ == "__main__":
    windows = ((1, 0, 0, 0, 0, 0), (1, 0, 2, 3, 0, 0), (1, 1, 2, 1, 3, 1))
    for f, policy in product(windows, (0, 1)):
        loss = check_route(f, policy)
        check_batch(f, policy, loss)
    families = check_trees()
    four_windows = check_four_windows()
    unfolded = check_unfolding()
    merges = check_spatial_merges()
    square = sum(1 << i for i in (0, 2, 4, 5))
    pairs = [check_coupled_support(h, c, d) for h, c, d in
             ((square, 0, 4), (square | (1 << 1), 2, 3), (square, 1, 1))]
    assert sum(n for _, n in pairs) > 0
    print(f"Verified six window/order laws through the eighth moment, {single.cache_info().misses} single-bond"
          f" decompositions, {families} simultaneous target trees, six batch-distance bounds and"
          f" {sum(n for n, _ in pairs)} joint current-support/FK outcomes, and {four_windows} ordered"
          f" four-window shell, contact and restoration checks, {unfolded} transfer hierarchies and"
          f" {merges} spatial merge and two-relay identities.")
