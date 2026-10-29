"""Exact cycle accounting for the actual quartic branch budget.

Run from the attempt directory:
    UV_CACHE_DIR=/tmp/cy-recovery-uv-cache uv run --no-project python script/check_quartic_inertia.py

This verifies the finite permutation calculation only. It does not verify
the geometry, source minimality, or any inherited research theorem.
"""

from collections import Counter
from fractions import Fraction
from itertools import permutations
import json
from math import lcm
from pathlib import Path


def cycle_lengths(permutation):
    seen = set()
    lengths = []
    for first in range(4):
        if first in seen:
            continue
        current = first
        length = 0
        while current not in seen:
            seen.add(current)
            length += 1
            current = permutation[current]
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def main():
    counts = Counter()
    rows = {}
    for permutation in permutations(range(4)):
        lengths = cycle_lengths(permutation)
        order = lcm(*lengths)
        ramification_push = sum(length - 1 for length in lengths)
        # A cycle of length ell has inertia order order/ell in L/F.
        branch_push = sum(order > length for length in lengths)
        assert branch_push <= 2 * ramification_push
        counts[lengths] += 1
        rows[lengths] = {
            "cycle_type": list(lengths),
            "inertia_order": order,
            "source_closure_inertia_orders": [order // length for length in lengths],
            "reduced_source_branch_push": branch_push,
            "original_ramification_push": ramification_push,
            "normalized_Delta_coefficient": str(Fraction(ramification_push, 4)),
            "eight_Delta_coefficient": str(2 * ramification_push),
        }
    assert sum(counts.values()) == 24
    for lengths, row in rows.items():
        row["permutation_count"] = counts[lengths]
    result = {
        "scope": "Finite cycle calculation only; geometric hypotheses are proved in the accompanying note.",
        "permutations_checked": 24,
        "bound": "pushforward(reduced source normal-closure branch) <= 2 pushforward(original ramification) = 8 Delta",
        "rows": [rows[key] for key in sorted(rows)],
        "constant_checks": {
            "source_branch_recovery": 8 * 5740,
            "visible_source_branch_degree": 2 * 65,
            "chern_volume_threshold": 27**4,
            "hodge_volume_threshold": 168**4,
            "hodge_sum_constant": 2 * 18121789440 + 48 * 48,
        },
    }
    destination = Path(__file__).resolve().parents[1] / "output" / "inertia-check.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
