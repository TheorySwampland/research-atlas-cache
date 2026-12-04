"""Check the signed tower crossing in the original scalar Fock dimensions.

Run with uv run --no-project python script/verify_tower_crossing.py.
The polynomial occupation basis makes all coefficient extractions integral.
"""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, permutations, product
import json
from math import comb, factorial, prod

import sympy as sp


def choose(n, k):
    if n < 0:
        return (-1)**k * comb(k - n - 1, k)
    return comb(n, k) if n >= k else 0


def doubled_energy(mode):
    tower, _, index = mode
    return 2*tower + 1 + 2*index


def energy(state):
    return sum(map(doubled_energy, state))


@cache
def states(limit):
    modes = [(r, c, n)
             for r in range((limit + 1)//2)
             for c in range(1 if r == 0 else 2)
             for n in range((limit - 1)//2 - r + 1)]
    def fill(start, left, current):
        yield tuple(current)
        for k in range(start, len(modes)):
            q = doubled_energy(modes[k])
            if q <= left:
                yield from fill(k, left-q, current+[modes[k]])
    return tuple(sorted(fill(0, limit, [])))


def mode_weight(mode):
    r, _, n = mode
    return comb(2*r+n, n)


def physical_norm(state):
    return prod(factorial(k)*mode_weight(mode)**k
                for mode, k in Counter(state).items())


@cache
def act(jets, exponent, dual, state):
    """One Laurent coefficient of a normal product, before jet normalizing."""
    target = energy(state) + 2*exponent + energy(jets)
    answer = defaultdict(int)
    if target < 0:
        return {}
    for mask in product((False, True), repeat=len(jets)):
        deletions = [field for field, create in zip(jets, mask) if not create]
        creations = [field for field, create in zip(jets, mask) if create]
        values = {state: 1}
        # Normal ordering applies all differentiations to the input polynomial.
        for r, c, j in deletions:
            next_values = defaultdict(int)
            for occ, coeff in values.items():
                for mode, copies in Counter(occ).items():
                    if mode[:2] != (r, c):
                        continue
                    n = mode[-1]
                    factor = choose(-2*r-1-n, j)*mode_weight(mode)*copies
                    result = list(occ)
                    result.remove(mode)
                    next_values[tuple(result)] += coeff * (-factor if dual else factor)
            values = next_values
        for r, c, j in creations:
            next_values = defaultdict(int)
            for occ, coeff in values.items():
                for n in range(j, (target-energy(occ)-2*r-1)//2+1):
                    result = tuple(sorted((*occ, (r, c, n))))
                    next_values[result] += coeff*choose(n, j)
            values = next_values
        for occ, coeff in values.items():
            if energy(occ) == target:
                answer[occ] += coeff
    return {occ: coeff for occ, coeff in answer.items() if coeff}


def raw_pair(I, J):
    def moment(a, b):
        r, _, n = a
        m = b[-1]
        return (factorial(2*r+n+m)//(factorial(2*r)*factorial(n)*factorial(m))
                if a[:2] == b[:2] else 0)
    return sum(prod(moment(a, b) for a, b in zip(I, perm))
               for perm in permutations(J))


def row_sign(I):
    return (-1)**sum(a[-1] for a in I)


def ordered(first, second, state):
    answer = defaultdict(int)
    jets, exponent, dual = first
    intermediate = act(jets, exponent, dual, state)
    for v, f in intermediate.items():
        for w, g in act(*second, v).items():
            answer[w] += f*g
    return answer, max(map(energy, intermediate), default=-1)


def checks():
    physical = states(4)
    labels = states(4)[1:]
    cutoffs = {}
    matrix, paired, lower = 0, 0, 0
    asymmetric = 0
    negative = []
    balanced_entries = defaultdict(dict)
    for shift in (-1, 0, 1):
        max_forward, max_reverse = -1, -1
        for I in labels:
            for J in labels:
                if len(I) != len(J):
                    continue
                h2, j2 = energy(I), energy(J)
                L = (h2+j2)//2-1
                assert h2%2 == j2%2
                c = row_sign(I)*raw_pair(I, J)
                for state in physical:
                    A, B = Counter(), Counter()
                    for u in range(L+1):
                        f = (I, -shift-1-L+u, False)
                        g = (J, shift-u, True)
                        weight = (-1)**u*comb(L, u)
                        forward, bound = ordered(g, f, state)
                        max_forward = max(max_forward, bound)
                        assert bound <= energy(state)+j2+2*shift or bound == -1
                        reverse, bound = ordered(f, g, state)
                        max_reverse = max(max_reverse, bound)
                        assert bound <= energy(state)+h2-2-2*shift or bound == -1
                        for w, x in forward.items():
                            A[w] += weight*x
                        for w, x in reverse.items():
                            B[w] += weight*x
                    assert all(A[w]-B[w] == (c if w == state else 0)
                               for w in set(A)|set(B)|{state})
                    if shift == 0 and h2 == j2:
                        for name, cut in (("forward", A), ("reverse", B)):
                            entries = balanced_entries[h2, len(I), energy(state), name]
                            for w in set(cut):
                                a, b = (I, J) if name == "forward" else (J, I)
                                entries[a, w, b, state] = row_sign(I)*cut[w]*physical_norm(w)
                    matrix += 1
                    if I == J:
                        for name, cut in (("forward", A), ("reverse", B)):
                            if row_sign(I)*cut[state] < 0:
                                negative.append((shift, I, state, name, row_sign(I)*cut[state]))
                    if A != B and c:
                        asymmetric += 1
                    if I != J and c:
                        paired += 1
        cutoffs[str(shift)] = {"forward": max_forward, "reverse": max_reverse}
    # Normalized shell matrices: pairing >= I by strictly lower-energy rows.
    for h2 in range(1, 7):
        for m in range(1, h2+1):
            rows = [I for I in states(h2) if energy(I) == h2 and len(I) == m]
            if not rows:
                continue
            gram = sp.Matrix([[sp.Rational(raw_pair(I, J), 1) /
                               sp.sqrt(physical_norm(I)*physical_norm(J))
                               for J in rows] for I in rows])
            assert (gram-sp.eye(len(rows))).is_positive_semidefinite
            lower += 1
    assert paired and asymmetric
    balanced_witness = []
    for key, entries in balanced_entries.items():
        h2, m, e2, name = key
        domain = list(product([a for a in labels if energy(a) == h2 and len(a) == m],
                              [a for a in physical if energy(a) == e2]))
        for (a, b), (c, d) in combinations(domain, 2):
            aa = entries.get((a, b, a, b), 0)
            cc = entries.get((c, d, c, d), 0)
            mid = entries.get((a, b, c, d), 0) + entries.get((c, d, a, b), 0)
            if 4*aa*cc < mid*mid:
                balanced_witness.append({"block": key, "states": [[a, b], [c, d]],
                                         "twice_hermitian_minor": [[2*aa, mid], [mid, 2*cc]]})
                break
    assert balanced_witness[0]["block"] == (4, 2, 3, "forward")
    assert balanced_witness[0]["twice_hermitian_minor"] == [[6, 18], [18, 48]]
    return {"status": "pass", "external_and_physical_doubled_cutoff": 4,
            "complete_output_column_checks": matrix,
            "nonzero_offdiagonal_pairing_columns": paired,
            "unequal_order_columns_with_central_term": asymmetric,
            "physical_basis_size": len(physical),
            "max_observed_doubled_intermediate_energy": cutoffs,
            "shell_pairing_spectral_floor_checks": lower,
            "negative_native_diagonal_count": len(negative),
            "balanced_negative_minor": balanced_witness[:1],
            "first_negative_native_diagonal_by_shift": {
                str(s): next((w for w in negative if w[0] == s), None)
                for s in (-1, 0, 1)}}


if __name__ == "__main__":
    print(json.dumps(checks(), indent=2))
