"""Exact mixed-current shores, overlap fields and avoided trails on a ladder."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement, product
from math import prod

from check_common_exploration import EDGES, EXP_J, FULL, NEIGHBORS, PARITIES, T, ht, leg, source
from check_partner import component, current_weights


@cache
def sector(allowed, sources):
    return [(s, w) for s, w in current_weights()[sources].items() if not s & ~allowed]


@cache
def joint(full, kept, first, second):
    out = Counter()
    for s, w in sector(full, first):
        for t, v in sector(kept, second):
            out[(s & kept) | t] += w*v
    return out


def components(mask):
    return sorted({component(mask, x) for x in range(6)})


@cache
def remove_sites(allowed, sites):
    return sum(1 << i for i, (u, v) in enumerate(EDGES)
               if allowed & (1 << i) and not sites & ((1 << u) | (1 << v)))


@cache
def spins(allowed):
    raw = {
        s: prod((j**(s[x]*s[y]) for e, ((x, y), j) in enumerate(zip(EDGES, EXP_J))
                 if allowed & (1 << e)), start=Q(1))
        for s in product((-1, 1), repeat=6)
    }
    norm = sum(raw.values())
    return {s: w/norm for s, w in raw.items()}


def check_overlap(full, kept, b, c):
    # Compute the full probability on all 64 sign patterns in two ways.
    z = leg(full, b, c)
    signs = Counter()
    union = joint(full, kept, source(b, c), 0)
    mass = sum(union.values())
    for s, w in union.items():
        cb, cc = component(s, b), component(s, c)
        if cb == cc:
            continue
        neutral = [part for part in components(s) if part != cb and part != cc]
        for choices in product((False, True), repeat=len(neutral)):
            positive = cc | sum(part for part, chosen in zip(neutral, choices) if chosen)
            signs[positive] += z*Q(w, mass*2**len(neutral))
    folded = Counter()
    for s, ws in spins(full).items():
        for t, wt in spins(kept).items():
            coefficient = (s[b] - t[b])*(s[c] + t[c])
            if coefficient:
                mask = sum(1 << x for x in range(6) if s[x] == t[x])
                folded[mask] += ws*wt*coefficient
    assert all(folded[q] == signs[q] for q in range(64))
    assert sum(signs.values()) == z - leg(kept, b, c)


def check_fk_contacts(kept, b, c):
    checks = 0
    for signs in range(64):
        if signs & (1 << b) or not signs & (1 << c):
            continue
        weights = []
        gates = []
        for e, (x, y) in enumerate(EDGES):
            same = bool(signs & (1 << x)) == bool(signs & (1 << y))
            if kept & (1 << e):
                weights.append(EXP_J[e]**4 - 1 if same else Q(0))
            else:
                weights.append(EXP_J[e]**2 - 1)
                if not same:
                    gates.append(e)
        gate_mask = sum(1 << e for e in gates)
        full_mass = connected = base_mass = direct = Q(0)
        for opened in range(FULL + 1):
            w = 2**len(components(opened))*prod(
                (weight for e, weight in enumerate(weights) if opened & (1 << e)), start=Q(1))
            full_mass += w
            cb, cc = component(opened, b), component(opened, c)
            if cb == cc:
                connected += w
            if opened & gate_mask:
                continue
            miss = Q(1)
            for e in gates:
                x, y = EDGES[e]
                if (cb & (1 << x) and cc & (1 << y)) or (cb & (1 << y) and cc & (1 << x)):
                    miss *= 1 - T[e]
            base_mass += w
            direct += w*(1 - miss)
        assert direct/base_mass <= connected/full_mass
        checks += 1
    return checks


def check_shores():
    pairs = tuple(combinations_with_replacement(range(6), 2))
    matrices = 0
    for kept in range(FULL + 1):
        for b, c in pairs:
            union = joint(FULL, kept, source(b, c), 0)
            mass = sum(union.values())
            odd = source(b, c)
            v = leg(FULL, b, c)
            mean = [0]*6
            gram = Counter()
            cut = 0
            for s, w in union.items():
                cb, cc = component(s, b), component(s, c)
                if cb == cc:
                    continue
                cut += w
                orientation = [int(bool(cc & (1 << x))) - int(bool(cb & (1 << x)))
                               for x in range(6)]
                for x, label in enumerate(orientation):
                    mean[x] += w*label
                for x, y in pairs:
                    same = component(s, x) == component(s, y)
                    gram[x, y] += w*(1 if same else orientation[x]*orientation[y])
            assert Q(cut, mass) == 1 - leg(kept, b, c)/v
            for x in range(6):
                assert v*Q(mean[x], mass) == (
                    leg(FULL, x, b)*leg(kept, x, c) - leg(FULL, x, c)*leg(kept, x, b)
                )
            for x, y in pairs:
                boundary = odd ^ source(x, y)
                assert v*Q(gram[x, y], mass) == (
                    leg(kept, x, y)*ht(FULL, boundary)/ht(FULL)
                    - leg(FULL, x, y)*ht(kept, boundary)/ht(kept)
                )
            trial = (2, -3, 5, -7, 11, -13)
            square = sum(trial[x]*trial[y]*gram[min(x, y), max(x, y)]
                         for x, y in product(range(6), repeat=2))
            assert sum(u*v for u, v in zip(trial, mean))**2 <= cut*square
            matrices += 1
    return matrices


def check_relocation():
    checks = 0
    for full in (FULL, FULL ^ 2, FULL ^ 35):
        for kept in range(full + 1):
            if kept & ~full:
                continue
            for x, b in ((0, 2), (0, 5), (1, 4), (3, 2)):
                v = leg(full, x, b)
                if not v:
                    continue
                original = joint(full, kept, source(x, b), 0)
                total = sum(original.values())
                for z in range(6):
                    w = leg(kept, x, z)*leg(full, z, b)
                    if not w:
                        continue
                    visit = failed = 0
                    for s, weight in original.items():
                        root = component(s, x)
                        if root & (1 << z):
                            visit += weight
                            if not root & (1 << b):
                                failed += weight
                    assert v*Q(visit, total) == w
                    swapped = joint(full, kept, source(z, b), source(x, z))
                    cut = sum(weight for s, weight in swapped.items()
                              if not component(s, z) & (1 << b))
                    assert v*Q(failed, total) == w*Q(cut, sum(swapped.values()))
                    new_vacuum = joint(full, kept, source(z, b), 0)
                    weighted_cut = Q(0)
                    for s, weight in new_vacuum.items():
                        far = component(s, b)
                        if not far & ((1 << x) | (1 << z)):
                            weighted_cut += weight*leg(remove_sites(kept, far), x, z)
                    assert v*Q(failed, total) == leg(full, z, b)*weighted_cut/sum(new_vacuum.values())
                    checks += 1
    return checks


def check_first_mark():
    checks = 0
    for kept in range(FULL + 1):
        for x, b, sequence in ((0, 5, (1, 4, 3)), (3, 2, (5, 1)), (1, 4, (1, 0, 2))):
            original = joint(FULL, kept, source(x, b), 0)
            mask = sum(1 << z for z in sequence)
            for require_cut in (False, True):
                hit = sum(w for s, w in original.items()
                          if component(s, x) & mask
                          and (not require_cut or not component(s, x) & (1 << b)))
                transported = Q(0)
                for i, z in enumerate(sequence):
                    destination = joint(FULL, kept, source(z, b), 0)
                    expression = Q(0)
                    for s, w in destination.items():
                        revealed = component(s, b) if require_cut else 0
                        for early in sequence[:i]:
                            revealed |= component(s, early)
                        if not revealed & ((1 << x) | (1 << z)):
                            expression += w*leg(remove_sites(kept, revealed), x, z)
                    transported += leg(FULL, z, b)*expression/sum(destination.values())
                assert transported == leg(FULL, x, b)*Q(hit, sum(original.values()))
                checks += 1
    return checks


@cache
def paths(allowed, a, b, reverse):
    result = Counter()
    for odd, w in PARITIES[source(a, b)].items():
        if odd & ~allowed:
            continue
        x, used = a, 0
        path = [x]
        while x != b:
            neighbors = NEIGHBORS[x][::-1] if reverse else NEIGHBORS[x]
            for e, y in neighbors:
                bit = 1 << e
                if not used & bit:
                    used |= bit
                    if odd & bit:
                        x = y
                        path.append(x)
                        break
            else:
                raise AssertionError("incomplete sourced path")
        result[tuple(path)] += w/ht(allowed)
    return result


def check_untouched():
    checks = 0
    for kept in range(FULL + 1):
        for a, b in combinations_with_replacement(range(6), 2):
            for reverse in (False, True):
                for path, w in paths(FULL, a, b, reverse).items():
                    used = [EDGES.index((min(x, y), max(x, y))) for x, y in zip(path, path[1:])]
                    if all(kept & (1 << e) for e in used):
                        assert w <= paths(kept, a, b, reverse)[path]
                        checks += 1
    return checks


if __name__ == "__main__":
    matrices = check_shores()
    moved = check_relocation()
    markers = check_first_mark()
    paths_checked = check_untouched()
    examples = [(FULL, kept, b, c) for kept in (0, 31, 73, 94, 125, FULL)
                for b, c in ((0, 5), (1, 3), (2, 2))]
    for case in examples:
        check_overlap(*case)
    gates = sum(check_fk_contacts(kept, 0, 5) for kept in (0, 31, 73, 94, 125, FULL))
    print(f"{matrices} signed-shore matrices, {moved} moved-source identities, {markers} first-mark laws, "
          f"{paths_checked} surviving trail comparisons, {len(examples)} complete overlap laws, "
          f"{gates} FK contact bounds.")
