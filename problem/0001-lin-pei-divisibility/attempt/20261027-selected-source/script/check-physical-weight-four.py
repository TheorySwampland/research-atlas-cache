#!/usr/bin/env python3
"""Independent finite checks of the explicit physical weight-four functional."""

import argparse
from fractions import Fraction as F
from functools import lru_cache
import importlib.util
from itertools import product
import json
from math import comb, factorial
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from physical_weight_four import (H, bracket, metric, physical4, triple,
                                  weight_four_vacuum_lowerings,
                                  weight_three_lowerings)


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def add(out, other, scalar=1):
    for key, value in other.items():
        out[key] = out.get(key, F(0)) + scalar * value
        if not out[key]:
            del out[key]
    return out


def virasoro(alg):
    @lru_cache(None)
    def mode(n, word):
        assert n > 0
        if not word:
            return {}
        head, rest = word[0], word[1:]
        slot, degree, label = head
        assert slot == 0
        out = {}
        # [L_n,x_{-d}]=d x_{n-d}; move L_n through the actual word.
        for w, c in mode(n, rest).items():
            add(out, alg.normal((head,) + w), c)
        add(out, alg.mode(0, label, n - degree, rest), degree)
        return out
    return mode


def act(mode, n, states):
    out = {}
    for word, coefficient in states.items():
        add(out, mode(n, word), coefficient)
    return out


def word_from(entries):
    return tuple((0, d, x) for d, x in entries)


def current_vector(states):
    out = {}
    for word, coefficient in states.items():
        assert len(word) == 1 and word[0][:2] == (0, 1), word
        out[word[0][2]] = out.get(word[0][2], 0) + coefficient
    return {k: v for k, v in out.items() if v}


def check_lowerings(alg):
    mode = virasoro(alg)
    n3 = n4 = ngram = 0
    for degrees in ((3,), (1, 2), (2, 1), (1, 1, 1)):
        for labels in product(alg.labels, repeat=len(degrees)):
            entries = list(zip(degrees, labels))
            word = word_from(entries)
            l11 = current_vector(act(mode, 1, mode(1, word)))
            l2 = current_vector(mode(2, word))
            expected = weight_three_lowerings(alg, entries)
            assert (l11, l2) == expected, (entries, (l11, l2), expected)
            n3 += 1
    for degrees in ((4,), (1, 3), (3, 1), (2, 2), (1, 1, 2),
                    (1, 2, 1), (2, 1, 1), (1, 1, 1, 1)):
        for labels in product(alg.labels, repeat=len(degrees)):
            entries = list(zip(degrees, labels))
            word = word_from(entries)
            l4 = mode(4, word).get((), F(0))
            l22 = act(mode, 2, mode(2, word)).get((), F(0))
            expected = weight_four_vacuum_lowerings(alg, entries)
            assert (l4, l22) == expected, (entries, (l4, l22), expected)
            n4 += 1
    for x, y, u, v in product(alg.labels, repeat=4):
        left, right = {}, {}
        add(left, alg.normal(((0, 1, x), (0, 1, y))), F(1, 2))
        add(left, alg.normal(((0, 1, y), (0, 1, x))), F(1, 2))
        add(right, alg.normal(((0, 1, u), (0, 1, v))), F(1, 2))
        add(right, alg.normal(((0, 1, v), (0, 1, u))), F(1, 2))
        invariant = H(alg, x, y, u, v)
        assert isinstance(invariant, F)
        assert alg.pairing(left, right) == invariant
        ngram += 1
    return {"weight_three_positive_Virasoro_checks": n3,
            "weight_four_positive_Virasoro_checks": n4,
            "symmetric_weight_two_Gram_checks": ngram}


def physical3(alg, m, roots, inv, states):
    """Independent weight-three coordinate evaluation, including its even part."""
    a1, a2 = F(1 - m, 2), F(m * m - 1, 12)
    answer = 0
    for word, coefficient in states.items():
        slots = {}
        for i, degree, label in word:
            slots.setdefault(i, []).append((degree, label))
        profile = {i: sum(d for d, x in entries) for i, entries in slots.items()}
        assert sum(profile.values()) == 3
        if len(slots) == 1:
            entries = next(iter(slots.values()))
            labels = [x for d, x in entries]
            if len(entries) == 1:
                value = 0
            elif len(entries) == 2:
                value = -a2 * metric(alg, *labels) / (m * m)
            else:
                value = -a2 * triple(alg, *labels) / (2 * m * m)
        elif len(slots) == 2:
            i = next(i for i, w in profile.items() if w == 2)
            j = next(i for i, w in profile.items() if w == 1)
            v, u = slots[i], slots[j][0][1]
            l1 = {v[0][1]: 2} if len(v) == 1 else bracket(alg, v[0][1], v[1][1])
            q = roots[i] * roots[j] * inv(i, j) ** 2
            value = q * (a1 - roots[i] * inv(i, j)) * metric(alg, l1, u) / m**3
        else:
            i, j, k = sorted(slots)
            x, y, z = [slots[s][0][1] for s in (i, j, k)]
            phi = roots[i] * roots[j] * roots[k] * inv(i, j) * inv(i, k) * inv(j, k)
            value = phi * triple(alg, x, y, z) / m**3
        answer += coefficient * value
    return answer


def translate(alg, word):
    out = {}
    for j, (slot, d, x) in enumerate(word):
        changed = word[:j] + ((slot, d + 1, x),) + word[j + 1:]
        add(out, alg.normal(changed), d)
    return out


def check_coordinate_compatibility(alg):
    m = 5
    roots = [F(1), F(2), F(3), F(5)]
    inv = lambda i, j: 1 / (roots[i] - roots[j])
    translations = reorderings = 0
    for pattern in (((0, 3),), ((0, 1), (0, 2)), ((0, 1), (0, 1), (0, 1)),
                    ((0, 2), (1, 1)), ((0, 1), (0, 1), (1, 1)),
                    ((0, 1), (1, 1), (2, 1))):
        for labels in product(alg.labels, repeat=len(pattern)):
            word = tuple((s, d, x) for (s, d), x in zip(pattern, labels))
            got = physical4(alg, m, roots, inv, translate(alg, word))
            expected = -3 * physical3(alg, m, roots, inv, {word: F(1)})
            assert isinstance(got, F) or got == 0 and type(got) is int
            assert isinstance(expected, F) or expected == 0 and type(expected) is int
            assert got == expected, (word, got, expected)
            translations += 1
    for pattern in (((0, 1), (0, 2), (0, 1)), ((0, 2), (0, 1), (0, 1)),
                    ((0, 1), (0, 1), (0, 1), (0, 1)),
                    ((0, 2), (0, 1), (1, 1)),
                    ((0, 1), (0, 1), (1, 1), (1, 1)),
                    ((0, 1), (0, 1), (1, 1), (2, 1))):
        for labels in product(alg.labels, repeat=len(pattern)):
            word = tuple((s, d, x) for (s, d), x in zip(pattern, labels))
            got = physical4(alg, m, roots, inv, {word: F(1)})
            expected = physical4(alg, m, roots, inv, alg.normal(word))
            assert isinstance(got, F) or got == 0 and type(got) is int
            assert isinstance(expected, F) or expected == 0 and type(expected) is int
            assert got == expected, (word, got, expected)
            reorderings += 1
    return {"physical_translation_checks": translations,
            "actual_PBW_reordering_checks": reorderings,
            "positions": list(map(str, roots)),
            "position_scope": "exact rational seed-correlation arguments, not a VOA family or new physical source"}


def check_four_point_ward(alg):
    positions = [F(1), F(2), F(3), F(5)]
    z1, z2, z3, z4 = positions
    d = lambda i, j: positions[i] - positions[j]
    count = 0
    for x, y, z, w in product(alg.labels, repeat=4):
        pair = (metric(alg, x, y) * metric(alg, z, w) / (d(0, 1)**2 * d(2, 3)**2)
                + metric(alg, x, z) * metric(alg, y, w) / (d(0, 2)**2 * d(1, 3)**2)
                + metric(alg, x, w) * metric(alg, y, z) / (d(0, 3)**2 * d(1, 2)**2))
        denominator = d(1, 2) * d(1, 3) * d(2, 3)
        ward = pair + (triple(alg, bracket(alg, x, y), z, w) / d(0, 1)
                       + triple(alg, y, bracket(alg, x, z), w) / d(0, 2)
                       + triple(alg, y, z, bracket(alg, x, w)) / d(0, 3)) / denominator
        value = physical4(alg, 5, positions, lambda i, j: 1 / d(i, j),
                          {((0, 1, x), (1, 1, y), (2, 1, z), (3, 1, w)): F(1)})
        expected = ward * z1 * z2 * z3 * z4 / 5**4
        assert isinstance(value, F) and isinstance(expected, F)
        assert value == expected
        count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--support-dir", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    old = load_module("weight_four_affine_reference", args.support_dir / "check-current-low-returns.py")
    alg = old.Algebra([F(6)])
    record = {"status": "passed", "arithmetic": "exact rational",
              "fixture": "affine sl2 at level 6; one current-algebra normalization check, not a holomorphic VOA claim",
              "lowerings": check_lowerings(alg),
              "coordinate_compatibility": check_coordinate_compatibility(alg),
              "independent_four_point_Ward_checks": check_four_point_ward(alg),
              "source_policy": "original c and inverse current metrics remain in caller state; no added coevaluation"}
    args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
