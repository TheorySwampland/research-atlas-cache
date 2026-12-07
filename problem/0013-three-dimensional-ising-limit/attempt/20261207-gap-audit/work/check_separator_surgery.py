"""Verify the two-colour local modification on a family with redundant contacts."""

from collections import defaultdict
from fractions import Fraction
from itertools import product

# Both colours open the centre. Each of the distinct outside source branches
# can reach either of the centre's two sites. The other colour's ports stay shut.
centre = (0, 1)
sources = ((2, 3), (4, 5))
p = Fraction(1, 3)
v = p / (1 - p)


def connected(opened, x, y):
    seen = {x}
    for _ in range(6):
        for a, b in opened:
            if a in seen or b in seen:
                seen.update((a, b))
    return y in seen


def fk_weight(opened):
    component_count = sum(not any(connected(opened, x, y) for y in range(x))
                          for x in range(6))
    return 2**component_count * v**len(opened)


def check():
    preimage_weight = defaultdict(Fraction)
    reduced_weight = {}
    for masks in product((1, 2, 3), repeat=4):
        pair, reduced, marked = [], [], []
        for i, (x, y) in enumerate(sources):
            branches = []
            for j, site in enumerate((x, y)):
                branches.append({(u, site) for u in centre if masks[2 * i + j] & (1 << u)})
            opened = {centre} | branches[0] | branches[1]
            chosen = min(branches, key=len)
            kept = min(chosen)
            fixed = opened - (chosen - {kept})
            assert connected(fixed, x, y)
            assert not connected(fixed - {kept}, x, y)
            pair.append(opened)
            reduced.append(fixed)
            marked.append(kept)
        assert pair[0] & pair[1] == reduced[0] & reduced[1] == {centre}
        key = tuple(map(frozenset, reduced)), tuple(marked)
        preimage_weight[key] += fk_weight(pair[0]) * fk_weight(pair[1])
        reduced_weight[key] = fk_weight(reduced[0]) * fk_weight(reduced[1])
    # Each marked side has at most one further possible contact.
    ratios = [a / reduced_weight[key] for key, a in preimage_weight.items()]
    assert max(ratios) <= (1 + v)**2
    assert max(ratios) > 1
    print("PASS: 81 configurations, exact mass of every marked-output preimage")
    print("largest preimage / output weight =", max(ratios))


if __name__ == "__main__":
    check()
