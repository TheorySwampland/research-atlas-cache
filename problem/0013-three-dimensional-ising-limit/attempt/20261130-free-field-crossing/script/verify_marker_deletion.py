"""Verify diagonal output filtering on exact three-dimensional shells."""

from collections import defaultdict
from itertools import product
from math import comb, factorial, prod
import json

import sympy as sp


def occupation(weights, energy):
    if not weights:
        if energy == 0:
            yield ()
        return
    weight = weights[0]
    for count in range(energy // weight + 1):
        for tail in occupation(weights[1:], energy - count * weight):
            yield (count,) + tail


def addition(a, b):
    return tuple(x + y for x, y in zip(a, b))


def multi_factorial(a):
    return prod(factorial(x) for x in a)


def psd_rank(matrix):
    """Return exact rank by positive pivots and a vanishing final complement."""
    rank = 0
    while matrix.rows:
        assert all(matrix[i, i] >= 0 for i in range(matrix.rows))
        pivot = next((i for i in range(matrix.rows) if matrix[i, i] > 0), None)
        if pivot is None:
            assert matrix == sp.zeros(matrix.rows)
            return rank
        remaining = [i for i in range(matrix.rows) if i != pivot]
        column = matrix.extract(remaining, [pivot])
        matrix = matrix.extract(remaining, remaining) - column * column.T / matrix[pivot, pivot]
        rank += 1
    return rank


def verify(shell):
    s = 1 if shell % 2 == 0 else 2
    m = shell - s
    weights = tuple(w for w in range(1, shell + 1, 2) for _ in range(w))
    basis = list(occupation(weights, shell))
    ground = (1,) + (0,) * (len(weights) - 1)
    marker_indices = [i for i, w in enumerate(weights) if w == m]
    marker = {a for a in basis if any(a[i] for i in marker_indices)}
    assert len(marker) == m
    assert all(a[0] == s and sum(a) == s + 1 for a in marker)
    floor_count = sum(a[0] > 0 for a in basis)
    assert floor_count == len(list(occupation(weights, shell - 1)))

    output_splits = defaultdict(set)
    charges = defaultdict(list)
    for a, u in product(basis, repeat=2):
        output_splits[addition(a, u)].add((a, u))
        charges[tuple(y - x for x, y in zip(a, u))].append((a, u))

    output_weight = {}
    for x, u in product(sorted(marker), basis):
        output = addition(x, u)
        assert output_splits[output] == {(x, u), (u, x)}
        b = comb(s + u[0], s)
        value = sp.Rational(1, comb(output[0], s))
        assert value == sp.Rational(1, b)
        if output in output_weight:
            assert output_weight[output] == value
        output_weight[output] = value
    assert all(0 < value <= 1 for value in output_weight.values())
    modified_rows = sum(1 for value in output_weight.values() if value < 1)

    # Each charge block of the partial transpose is diagonally congruent
    # to this rational matrix. The diagonal scale on |a,u> is sqrt(a! u!).
    old_rank = new_rank = deleted = 0
    zero_charge_ranks = None
    negative_minor = None
    for charge, states in charges.items():
        def entry(i, j, weighted):
            a, u = states[i]
            b, v = states[j]
            out = addition(b, u)
            assert out == addition(a, v)
            weight = output_weight.get(out, 1) if weighted else 1
            value = weight * multi_factorial(out)
            if i == j:
                value -= multi_factorial(a) * multi_factorial(u)
            return value

        size = len(states)
        old = sp.Matrix(size, size, lambda i, j: entry(i, j, False))
        new = sp.Matrix(size, size, lambda i, j: entry(i, j, True))
        rank_old, rank_new = psd_rank(old), psd_rank(new)
        old_rank += rank_old
        new_rank += rank_new
        if any(charge):
            if new != old:
                assert size == 1 and old[0, 0] > 0 and new[0, 0] == 0
                deleted += 1
            continue

        # Return to normalized coordinates and compare with independent
        # factorizations assembled from all proper residual occupations.
        ordered_basis = [a for a, u in states]
        assert all(a == u for a, u in states)
        inverse = sp.diag(*(sp.Rational(1, multi_factorial(a)) for a in ordered_basis))
        old, new = inverse * old * inverse, inverse * new * inverse
        residual = [t for e in range(shell) for t in occupation(weights, e)]
        factor = sp.Matrix([
            [prod(comb(x, y) for x, y in zip(a, t)) for a in ordered_basis]
            for t in residual
        ])
        changed = factor.copy()
        for x in marker:
            column = ordered_basis.index(x)
            for i, t in enumerate(residual):
                changed[i, column] = int(not any(t))
        assert old == factor.T * factor
        assert new == changed.T * changed
        for i in marker_indices:
            t = tuple(int(k == i) for k in range(len(weights)))
            row = factor.row(residual.index(t))
            assert list(row) == [a[i] for a in ordered_basis] and sum(row) == 1
        assert rank_old - rank_new == m - int(shell % 2 == 0)
        zero_charge_ranks = [rank_old, rank_new]
        x = min(marker)
        u = tuple(shell * y for y in ground)
        indices = [ordered_basis.index(x), ordered_basis.index(u)]
        negative_minor = (old - new).extract(indices, indices).det()
        assert negative_minor == -(comb(s + shell, s) - 1) ** 2

    assert deleted == 2 * m * floor_count - m * m - m
    predicted = 2 * m * floor_count - m * m - int(shell % 2 == 0)
    assert old_rank - new_rank == predicted
    return {
        "integer_energy": shell,
        "physical_energy": str(sp.Rational(shell, 2)),
        "shell_dimension": len(basis),
        "balanced_central_dimension": len(basis) ** 2,
        "marker_count": m,
        "ground_occupied_dimension": floor_count,
        "charge_blocks_checked_positive": len(charges),
        "creation_rank_before_and_after": len(output_splits),
        "strictly_attenuated_output_rows": modified_rows,
        "original_crossed_rank": old_rank,
        "modified_crossed_rank": new_rank,
        "zero_charge_rank_before_and_after": zero_charge_ranks,
        "deleted_singletons": deleted,
        "total_rank_decrease": predicted,
        "indefinite_difference_principal_minor": int(negative_minor),
    }


if __name__ == "__main__":
    print(json.dumps({"status": "pass", "balanced_shell": [verify(6), verify(7)]}, indent=2))
