"""Exact occupation and difference tests for the scalar shift obstruction."""

from fractions import Fraction
from math import comb
import json

from verify_tower_crossing import ordered


def g(weight, k, order):
    return sum((-1)**a * comb(order, a) * weight.get(k+a, 0)
               for a in range(order+1))


def reflected_difference(weight, k, d):
    return g(weight, k, 2*d-1) + g(weight, -k-2*d, 2*d-1)


def b(d, n):
    return comb(n+d-1, d-1)


def native_from_polynomial(s, d, u, v):
    """Reverse coefficient from expanding (3), including the vacuum."""
    def coefficient(k, power):
        index = s-k
        return (-1)**index * comb(power, index) if 0 <= index <= power else 0

    result = int(s >= 0) - 1
    for n in (u, v):
        result += b(d, n) * (coefficient(n, d-1) - coefficient(-d-n, d-1))
    result += b(d, u)*b(d, v) * (
        coefficient(u+v, 2*d-1) + coefficient(-2*d-u-v, 2*d-1)
        - coefficient(u-v-d, 2*d-1) - coefficient(v-u-d, 2*d-1)
    )
    return result


ground, tower, excited = (0, 0, 0), (1, 0, 0), (1, 0, 1)
jets = (ground, tower)
physical = (ground, excited)
forward, reverse = [], []
for step in range(4):
    first = (jets, -4+step, False)
    second = (jets, -step, True)
    forward.append(ordered(second, first, physical)[0][physical])
    reverse.append(ordered(first, second, physical)[0][physical])
assert forward == [-7, -4, -3, -3] and reverse == [-6, -3, -3, -4]
stencil = [1, -3, 3, -1]
assert sum(x*y for x, y in zip(stencil, forward)) == -1
assert sum(x*y for x, y in zip(stencil, reverse)) == -2

# Compare one-particle-per-tower generating functions to the actual
# oscillator action, including signed terms inside the shift window.
direct = 0
jets = ((1, 0, 0), (1, 1, 0))
for u, v in [(0, 0), (1, 0), (2, 1), (3, 0)]:
    state = ((1, 0, u), (1, 1, v))
    for s in [-3, -1, 0, 1, 3]:
        result = 0
        for a in range(6):
            first = (jets, -s-6+a, False)
            second = (jets, s-a, True)
            result += (-1)**a * comb(5, a) * ordered(first, second, state)[0][state]
        assert result == native_from_polynomial(s, 3, u, v)
        direct += 1

checks = 0
examples = []
for d, S, v in [(3, 2, 4), (5, 7, 9), (7, 15, 21), (9, 32, 40)]:
    denominator = comb(S+2*d, 2*d)
    ratio = Fraction(b(d, v+d)*b(d, v), denominator)
    assert ratio >= Fraction(1, 2)
    # Linear identities checked on every basis vector, hence for all
    # real stencils in this window, regardless of normalization.
    for s in range(-S, S+1):
        weight = {s: 1}
        difference = [reflected_difference(weight, k, d) for k in range(S+1)]
        assert sum(comb(k+2*d-1, 2*d-1)*val for k, val in enumerate(difference)) == (
            2*int(s >= 0)-1)
        for k, val in enumerate(difference):
            u = v+d+k
            assert native_from_polynomial(s, d, u, v) == (
                int(s >= 0)-1-b(d, u)*b(d, v)*val)
            checks += 1
    examples.append({"active_pole_order": d, "max_abs_shift": S,
                     "second_mode_index": v, "min_ratio": str(ratio)})

print(json.dumps({"status": "pass", "forward_terms": forward, "reverse_terms": reverse,
                  "forward_and_reverse_diagonal": [-1, -2],
                  "direct_tower_columns": direct, "basis_coefficient_checks": checks,
                  "finite_certificates": examples}, indent=2))
