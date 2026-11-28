"""Exact Spin(8) character audit; integer arithmetic only, no spectral numerics.

Run with ``uv run --no-project python work/fixed_type_multiplicity.py``.
Weights use doubled orthogonal coordinates.  The central -1 of Spin(8)
acts by fermion parity, so the integral target and integral harmonic force
even parity; half-integral weights in the ordinary character never contribute.
"""

from collections import Counter
from itertools import permutations, product
from math import prod
import json


ZERO = (0, 0, 0, 0)
VECTOR = [tuple(2 * s if j == i else 0 for j in range(4))
          for i in range(4) for s in (-1, 1)]
SPIN = {s: [x for x in product((-1, 1), repeat=4) if prod(x) == s]
        for s in (-1, 1)}
RHO = (6, 4, 2, 0)


def multiply(character, weights):
    out = Counter()
    for a, multiplicity in character.items():
        for b in weights:
            out[tuple(x + y for x, y in zip(a, b))] += multiplicity
    return out


def fiber(p, q):
    character = Counter({ZERO: 1})
    for chirality in [1] * p + [-1] * q:
        character = multiply(character, VECTOR + SPIN[chirality])
    assert sum(character.values()) == 16 ** (p + q)
    return character


def permutation_sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))


WEYL = [(p, s, permutation_sign(p))
        for p in permutations(range(4))
        for s in product((-1, 1), repeat=4) if prod(s) == 1]
assert len(WEYL) == 192


def multiplicity(character, parent, ell):
    target = tuple(2 * a + b for a, b in zip(parent, RHO))
    harmonic_shift = (2 * ell + 6, 4, 2, 0)
    result = 0
    for p, s, sign in WEYL:
        weight = tuple(target[i] - s[i] * harmonic_shift[p[i]] for i in range(4))
        result += sign * character.get(weight, 0)
    assert result >= 0
    return result


def main():
    result = {}
    for name, p, q in [('P', 3, 3), ('T_plus', 3, 4),
                        ('T_minus', 4, 3), ('D', 4, 4)]:
        character = fiber(p, q)
        result[name] = {}
        # If any Weyl term is nonzero, ell+3 <= max(mu+rho)+p+q.
        for k in (6, 9):
            max_ell = k + p + q
            row = {}
            for r in range(k + 1):
                values = [(ell, multiplicity(character, (k, k, r, 0), ell))
                          for ell in range(max_ell + 1)]
                nonzero = [(ell, m) for ell, m in values if m]
                if nonzero:
                    row[r] = nonzero
            result[name][k] = row
    assert result['T_plus'] == result['T_minus']
    assert all(result[name][9] == {} for name in result)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
