"""Two disjoint plaquettes. Exact retained-FK order and simultaneous cooling costs."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations


BONDS = ((0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (6, 7), (0, 4), (1, 5), (2, 6), (3, 7))
SQUARES = ((0, 3, 6, 7), (2, 5, 8, 9))
PAIRS = tuple(combinations(range(8), 2))
FULL = (1 << len(BONDS))-1
ODDS = Q(1)  # exp(2J)-1; tanh(J)=1/3
COLD_T = Q(1, 3)-Q(1, 1000)
COLD_ODDS = 2*COLD_T/(1-COLD_T)


def bitset(edges):
    return sum(1 << edge for edge in edges)


@cache
def partition(opened):
    labels = list(range(8))
    for i, (u, v) in enumerate(BONDS):
        if opened & (1 << i):
            a, b = labels[u], labels[v]
            if a != b:
                labels = [a if c == b else c for c in labels]
    return len(set(labels)), tuple(int(labels[a] == labels[b]) for a, b in PAIRS)


@cache
def law(allowed, cold=0):
    weights = {}
    mask = allowed
    while True:
        # The common unmodified FK odds are one on all physical edges of this ladder.
        weights[mask] = 2**partition(mask)[0]*COLD_ODDS**(mask & cold).bit_count()
        if mask == 0:
            break
        mask = (mask-1) & allowed
    total = sum(weights.values())
    return {s: w/total for s, w in weights.items()}


def marginal(weights, mask):
    result = defaultdict(Q)
    for opened, w in weights.items():
        result[opened & mask] += w
    return result


@cache
def values(allowed, cold=0):
    rows = law(allowed, cold)
    return tuple(sum(w for s, w in rows.items() if partition(s)[1][p]) for p in range(len(PAIRS)))


@cache
def mean_full_under_free_record(kept, recorded):
    full = law(FULL)
    base_records = marginal(law(kept), recorded)
    true_records = marginal(full, recorded)
    importance = {s: w/true_records[s] for s, w in base_records.items()}
    totals = [Q(0)]*len(PAIRS)
    for s, w in full.items():
        tilted_back = w*importance[s & recorded]
        for p, same in enumerate(partition(s)[1]):
            if same:
                totals[p] += tilted_back
    return totals


@cache
def sectors(boundary):
    masks = []
    for mask in range(FULL+1):
        src = 0
        for e, (u, v) in enumerate(BONDS):
            if mask & (1 << e):
                src ^= (1 << u) ^ (1 << v)
        if src == boundary:
            masks.append(mask)
    return masks


@cache
def two_current_support(a, b):
    # A single color has high-temperature parity weight (1/3)^|eta|.
    # A both-even bond in the pair has independent positive support with probability 1/9.
    count = defaultdict(int)
    for red in sectors((1 << a) ^ (1 << b)):
        for blue in sectors(0):
            forced = red | blue
            free = FULL ^ forced
            w = (3**(2*len(BONDS)-red.bit_count()-blue.bit_count())
                 * 9**forced.bit_count())
            extra = free
            while True:
                count[forced | extra] += w*8**(free.bit_count()-extra.bit_count())
                if not extra:
                    break
                extra = (extra-1) & free
    return count


@cache
def first_pivotal(gates, a, b):
    pair = PAIRS.index((a, b))
    count = two_current_support(a, b)
    twice = 0
    for opened, weight in count.items():
        present = pivotal = 0
        for e in gates:
            x = BONDS[e][0]
            if opened & (1 << e):
                if a == x or partition(opened)[1][PAIRS.index(tuple(sorted((a, x))))]:
                    present += 1
                if not partition(opened ^ (1 << e))[1][pair]:
                    pivotal += 1
        if present:
            twice += weight*(2*pivotal//present)
    return Q(twice, 2*sum(count.values()))


def check_case(removed, gates):
    kept = FULL ^ removed
    selected = bitset(gates)
    base = marginal(law(kept), selected)
    cool = marginal(law(FULL, selected), selected)
    true = marginal(law(FULL), selected)
    minima = []
    for e in gates:
        bit = 1 << e
        for other in (0, selected ^ bit):
            def probability(rows):
                return rows[other | bit]/(rows[other]+rows[other | bit])
            p0, pc, p1 = map(probability, (base, cool, true))
            assert p0 < pc < p1
            minima.append(pc-p0)
    # Conditional expectations after all retained observations, after the two gates,
    # and true magnetic means in the cooled/full hosts, for every spin pair.
    all_frozen = mean_full_under_free_record(kept, kept)
    gates_frozen = mean_full_under_free_record(kept, selected)
    cooled = values(FULL, selected)
    full = values(FULL)
    delta = 1-3*COLD_T
    delta0 = delta/(1+Q(1, 3)*(1-delta))
    thinning = [Q(0)]*len(PAIRS)
    for subset in (0, 1 << gates[0], 1 << gates[1], selected):
        w = delta0**subset.bit_count()*(1-delta0)**(2-subset.bit_count())
        for p, g in enumerate(values(FULL ^ subset)):
            thinning[p] += w*g
    assert all(c <= b <= h for c, b, h in zip(cooled, thinning, full))
    for k, (a, b) in enumerate(PAIRS):
        assert full[k]-cooled[k] >= delta0*full[k]*first_pivotal(gates, a, b)
    assert all(f <= g <= c <= h for f, g, c, h in zip(all_frozen, gates_frozen, cooled, full))
    assert any(f < c < h for f, c, h in zip(all_frozen, cooled, full))
    return min(minima)


if __name__ == "__main__":
    smallest = Q(1)
    cases = 0
    for left_removed, right_removed, extra in ((0, 5, ()), (7, 9, (1,)), (3, 8, (1, 4))):
        removed = bitset((left_removed, right_removed, *extra))
        for left_gate in SQUARES[0]:
            for right_gate in SQUARES[1]:
                if left_gate != left_removed and right_gate != right_removed:
                    smallest = min(smallest, check_case(removed, (left_gate, right_gate)))
                    cases += 1
    print(f"Verified {cases} simultaneous coolings on two disjoint squares, "
          f"{4*cases} conditional FK comparisons and {len(PAIRS)*cases} magnetic and first-pivot budgets. "
          f"Minimum verified conditional margin {float(smallest):.6g}.")
