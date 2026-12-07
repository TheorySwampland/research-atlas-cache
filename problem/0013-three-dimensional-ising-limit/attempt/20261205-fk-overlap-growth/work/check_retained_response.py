"""Exact FK retained-bond drift and positive generation expansion on the six-site ladder."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product

from check_common_exploration import EDGES, EXP_J, FULL, PARITIES, T, ht, leg, source
from check_exhausted_route import fk, quotient_leg, subs, trace
from check_partner import component
from check_shore import joint


PAIRS = tuple(combinations(range(6), 2))
INDEX = {pair: i for i, pair in enumerate(PAIRS)}


@cache
def correlations(opened, enabled):
    return tuple(quotient_leg(opened, enabled, x, y) for x, y in PAIRS)


def subtract(a, b):
    return tuple(x-y for x, y in zip(a, b))


def choose_bond(opened, remaining, order):
    options = [e for e in range(len(EDGES)) if remaining & (1 << e)]
    if order == 0:
        return options[0]
    return max(options, key=lambda e: (component(opened, EDGES[e][0]).bit_count(), e))


def check_generations(kept, order):
    retired = FULL ^ kept
    levels = 4
    strict = [False]*3

    @cache
    def visit(opened, remaining):
        true_difference = subtract(correlations(opened, remaining | retired),
                                   correlations(opened, remaining))
        if not remaining:
            return (true_difference,)*levels
        e = choose_bond(opened, remaining, order)
        bit = 1 << e
        rest = remaining ^ bit
        idx = INDEX[tuple(sorted(EDGES[e]))]
        cold = correlations(opened, rest)
        hot = correlations(opened, rest | retired)
        jump = subtract(correlations(opened | bit, rest | retired), hot)
        assert min(jump) >= 0
        q0, q1 = cold[idx], hot[idx]
        t = T[e]
        p0 = t*(1+q0)/(1+t*q0)
        p1 = t*(1+q1)/(1+t*q1)
        assert p0 <= p1 and p1-p0 == (1-p0)*t*(q1-q0)/(1+t*q1)
        child_open = visit(opened | bit, rest)
        child_closed = visit(opened, rest)
        output = []
        for lev in range(levels):
            # Last level uses all generations. The first three keep at most 0, 1 or 2 births.
            next_level = lev if lev == levels-1 else lev-1
            rhs = tuple(p0*yes + (1-p0)*(no + (t*delta/(1+t*q1)*child_closed[next_level][idx]
                                                if lev else 0))
                        for yes, no, delta in zip(child_open[lev], child_closed[lev], jump))
            output.append(rhs)
        assert output[-1] == true_difference
        for i in range(3):
            assert all(x <= y for x, y in zip(output[i], output[i+1]))
            strict[i] |= output[i] != output[i+1]
        return tuple(output)

    result = visit(0, kept)
    frozen = tuple(sum(w*subtract(correlations(omega, retired), correlations(omega, 0))[i]
                       for omega, w in fk(kept).items()) for i in range(len(PAIRS)))
    assert result[0] == frozen
    return strict, visit.cache_info().misses


def check_partial(kept):
    retired = FULL ^ kept
    base = fk(kept)
    values = {}
    epsilon = min((*T, *(1/(j*j) for j in EXP_J)))
    for refreshed in sorted(subs(kept)):
        exterior = defaultdict(Q)
        for omega, w in base.items():
            exterior[omega & ~refreshed] += w
        values[refreshed] = tuple(sum(w*(correlations(o, refreshed | retired)[i] -
                                         correlations(o, refreshed)[i]) for o, w in exterior.items())
                                  for i in range(len(PAIRS)))
        for bit in (1 << i for i in range(len(EDGES)) if refreshed & (1 << i)):
            assert all(x <= y for x, y in zip(values[refreshed ^ bit], values[refreshed]))
        factor = ((1+max(T))/epsilon)**refreshed.bit_count()
        assert all(0 <= x <= factor*y for x, y in zip(values[refreshed], values[0]))
    assert values[kept] == subtract(correlations(0, FULL), correlations(0, kept))
    return len(values)*len(PAIRS)


def check_one_sample_update(kept, order):
    # Evolve coefficients along each actual FK outcome, independently of the backwards verifier.
    retired = FULL ^ kept
    x0 = (1, 0, 2, 0, 1, 0)
    x1 = (0, 2, 0, 3, 0, 1)
    initial = tuple(Q(x0[x]*x1[y]+x0[y]*x1[x]) for x, y in PAIRS)
    recovered = Q(0)
    for omega, prob in fk(kept).items():
        weights = list(initial)
        remaining, opened = kept, 0
        while remaining:
            e = choose_bond(opened, remaining, order)
            bit = 1 << e
            remaining ^= bit
            if omega & bit:
                opened |= bit
                continue
            idx = INDEX[tuple(sorted(EDGES[e]))]
            hot = correlations(opened, remaining | retired)
            jump = subtract(correlations(opened | bit, remaining | retired), hot)
            amount = T[e]*sum(w*q for w, q in zip(weights, jump))/(1+T[e]*hot[idx])
            assert amount >= 0
            weights[idx] += amount
        reads = subtract(correlations(opened, retired), correlations(opened, 0))
        recovered += prob*sum(w*q for w, q in zip(weights, reads))
    assert recovered == sum(w*(leg(FULL, *pair)-leg(kept, *pair)) for w, pair in zip(initial, PAIRS))


def check_ladder_depth():
    # Width two, last rung retired, earlier rungs queried from left to right.
    # s_i is the product of the two spins of column i; summing the top spins
    # turns each pair of rails into a factor cosh(2J) when s_i=s_(i+1).
    exp_j = Q(2)
    t = (exp_j**2-1)/(exp_j**2+1)
    equal_rail_factor = (exp_j**2+exp_j**-2)/2
    for n in range(1, 7):
        lineage = Q(1)
        sectors = list(product((-1, 1), repeat=n+1))
        for j in range(n):
            rows = [(s, exp_j**sum(s[j+1:])*equal_rail_factor**sum(
                left == right for left, right in zip(s, s[1:]))) for s in sectors]
            z = sum(w for _, w in rows)
            old = max(0, j-1)
            previous = sum(w*s[old] for s, w in rows)/z
            pivot = sum(w*s[j] for s, w in rows)/z
            both = sum(w*s[old]*s[j] for s, w in rows)/z
            added = t*(both-previous*pivot)/((1+t*pivot)*(1+pivot))
            assert added > 0
            lineage *= added
        assert lineage*t > 0


def check_edge_balance():
    checked = 0
    for a, b in product(range(6), repeat=2):
        magnetic = PARITIES[source(a, b)]
        source_z = ht(FULL, source(a, b))
        support = joint(FULL, FULL, source(a, b), 0)
        norm = sum(support.values())
        for e, (u, v) in enumerate(EDGES):
            bit = 1 << e
            pivot = Q(sum(w for net, w in support.items()
                          if bit & net and component(net ^ bit, a) != component(net ^ bit, b)), norm)
            t = T[e]
            for order in (0, 1):
                retired = walked = change = Q(0)
                for eta, w in magnetic.items():
                    _, kept, _ = trace(FULL, a, eta, order)
                    prob = w/source_z
                    if kept & bit:
                        change += prob*t/(1+t)*(leg(FULL, u, v)-leg(kept, u, v))
                    else:
                        retired += prob
                        walked += prob*bool(eta & bit)
                assert change + t/(1+t)*(leg(FULL, u, v)-t)*retired == (1-t)*(walked-pivot)
                checked += 1
    return checked


def check_square_changes():
    squares = (sum(1 << i for i in (0, 2, 4, 5)), sum(1 << i for i in (1, 3, 5, 6)))
    epsilon = min((*T, *(1/(j*j) for j in EXP_J)))
    checked = 0
    for kept in range(FULL+1):
        for e, (u, v) in enumerate(EDGES):
            if not (kept & (1 << e) and any(s & (1 << e) and s & ~kept for s in squares)):
                continue
            original_within = sum(w for net, w in fk(FULL).items()
                                  if component(net & kept, u) == component(net & kept, v))
            gap = original_within-leg(kept, u, v)
            assert gap >= epsilon**len(EDGES)*T[e]*(1-T[e])*min(T)**3/(1+T[e])
            checked += 1
    return checked


if __name__ == "__main__":
    hosts = (0, 1, FULL ^ 1, 0b1001111, 0b0110110, 0b1010101, FULL)
    partials = sum(check_partial(k) for k in hosts)
    states = 0
    needed = [False]*3
    for kept, order in product(hosts, (0, 1)):
        strict, count = check_generations(kept, order)
        needed = [a or b for a, b in zip(needed, strict)]
        states += count
        check_one_sample_update(kept, order)
    assert needed == [True, True, False]  # The base ladder has cycle rank two.
    check_ladder_depth()
    balances = check_edge_balance()
    squares = check_square_changes()
    print(f"Verified {partials} partial refresh readings, {states} reveal states, "
          f"{2*len(hosts)} samplewise coefficient averages, rank-two termination, six sharp ladder depths, "
          f"{balances} retained-edge balances and {squares} genuine square-neighbor mergers.")
