"""Exact three-gate current parities and all linear observations, checked against spin sums."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

from check_bridge_string import EDGES, RATIOS, source


# Each gate is split into a common interaction and an extra positive interaction.
GATES = (EDGES.index((1, 3)), EDGES.index((2, 6)), EDGES.index((4, 5)))
EXTRA = (Q(1, 9), Q(1, 8), Q(1, 7))
BASE = tuple(Q(n, d) for n, d in RATIOS)
TERMINALS = source((0, 7))


def sign(spins, mask):
    return -1 if (spins & mask).bit_count() % 2 else 1


def syndrome(subset, rows):
    return sum(((subset & row).bit_count() % 2) << j for j, row in enumerate(rows))


def bases():
    found = {}
    for k in range(4):
        for rows in combinations(range(1, 8), k):
            span = frozenset(reduce_xor(chosen) for m in range(k + 1) for chosen in combinations(rows, m))
            if len(span) == 1 << k:
                found.setdefault(span, rows)
    return found


def reduce_xor(rows):
    result = 0
    for row in rows:
        result ^= row
    return result


def masses():
    # First compute the complete excess-parity laws via the finite spin expansion.
    # Independently, freeze every auxiliary sign and compute the physical spin weight.
    vacuum = [Q(0) for _ in range(8)]
    magnetic = vacuum.copy()
    z_sign = vacuum.copy()
    w_sign = vacuum.copy()
    for spins in range(1 << 8):
        bonds = [sign(spins, source(edge)) for edge in EDGES]
        base = prod(1 + t*b for t, b in zip(BASE, bonds))
        mark = sign(spins, TERMINALS)
        extras = [t*bonds[e] for t, e in zip(EXTRA, GATES)]
        for mask in range(8):
            parity = base * prod(x for j, x in enumerate(extras) if mask & (1 << j))
            vacuum[mask] += parity
            magnetic[mask] += mark * parity
            twisted = base * prod(1 + (-x if mask & (1 << j) else x) for j, x in enumerate(extras))
            z_sign[mask] += twisted
            w_sign[mask] += mark * twisted
    assert all(x > 0 for x in vacuum + magnetic)
    return vacuum, magnetic, z_sign, w_sign


def posterior_ratios(vacuum, magnetic, answers):
    pure, sourced = sum(vacuum), sum(magnetic)
    return {y: (sum(m for m, a in zip(magnetic, answers) if a == y) * pure
                / (sum(v for v, a in zip(vacuum, answers) if a == y) * sourced))
            for y in set(answers)}


def check():
    assert all(0 < t < BASE[e] for e, t in zip(GATES, EXTRA))
    vacuum, magnetic, z_sign, w_sign = masses()
    full = sum(magnetic) / sum(vacuum)
    assert full == w_sign[0] / z_sign[0]
    spaces = bases()
    priced = {}
    answers_seen = 0
    for span, rows in spaces.items():
        answers = [syndrome(s, rows) for s in range(8)]
        ratios = posterior_ratios(vacuum, magnetic, answers)
        projected = sum(w_sign[s] for s in span) / sum(z_sign[s] for s in span)
        assert ratios[0] == min(ratios.values()) == projected/full
        priced[span] = 1 - projected/full
        answers_seen += len(ratios)
    assert all(priced[small] <= priced[large] for small in spaces for large in spaces if small <= large)
    assert priced[frozenset(range(8))] == 1 - (magnetic[0]/vacuum[0])/full
    worst_two = max(d for span, d in priced.items() if len(span) <= 4)
    for first, left, right in product(range(1, 8), repeat=3):
        answers = []
        for s in range(8):
            bit = syndrome(s, (first,))
            second = right if bit else left
            answers.append((bit, syndrome(s, (second,))))
        ratios = posterior_ratios(vacuum, magnetic, answers)
        assert 1 - min(ratios.values()) <= worst_two
    print(f"Verified {len(spaces)} binary check spaces, {answers_seen} individual likelihood ratios, "
          "all nested comparisons, and all 343 two-query adaptive rules.")


if __name__ == "__main__":
    check()
