"""Exact one-low-parameter cancellation used in high_pair.md."""

import sys
from collections import defaultdict
from fractions import Fraction

sys.dont_write_bytecode = True
from check_contour import alltrees, normalize, cleared


OFFSETS = {"s": (0,), "F": (1, -1), "P": (1, 0)}


def level_terms():
    # Only fully resonant trees can survive with one low leg.
    for kind, counts, lines, pref, heights, edges, coeff in alltrees():
        if not coeff:
            continue
        origin = tuple(x+j for x, letter in zip(heights, kind) for j in OFFSETS[letter])
        assert len(origin) == 4 and sum(counts) == 4
        assert sum(origin) == 2+pref+sum(i*j for i, j in zip(counts, heights))
        assert len(edges)+1 == len(counts)
        lo = (6-sum(origin))//4
        hi = -min(origin)
        for step in range(lo, hi+1):
            values = tuple(sorted(x+step for x in origin))
            assert sum(values) >= 3 and values[0] <= 0
            if values[1] <= 0:
                continue
            positions = tuple(x+step for x in heights)
            ranks = tuple(c-100*m for m, c in zip(positions, lines))
            tags = tuple(sum(m+j > 0 for j in OFFSETS[t]) for m, t in zip(positions, kind))
            assert sum(tags) == 3
            sign = (-1)**(sum(i*j for i, j in zip(counts, positions)) % 2)
            yield values, ranks, tags, edges, Fraction(coeff)*sign


def check():
    cases = set()
    groups = defaultdict(lambda: defaultdict(Fraction))
    for values, heights, tags, edges, coeff in level_terms():
        cases.add(values)
        for signs, bits, tree, f in normalize(heights, tags, edges, coeff):
            assert sum(bits) == 3
            unoriented = tuple(sorted(tuple(sorted(edge)) for edge in tree))
            parity = (-1)**sum(i > j for i, j in tree)
            groups[values, signs, bits][unoriented] += parity*f
    assert cases == {(0, 1, 1, 2), (0, 1, 2, 2), (0, 1, 2, 3)}
    for (values, signs, bits), terms in groups.items():
        assert not cleared(terms, len(signs)), (values, signs, bits)
    print("Exact one-low-parameter cancellation:", len(cases), "level sets,", len(groups), "groups.")


if __name__ == "__main__":
    check()
