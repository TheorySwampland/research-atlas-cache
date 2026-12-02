#!/usr/bin/env python3
"""Exact verification of the rooted target-set partition decoder."""

import json
import math


def partitions(n):
    out = []

    def extend(labels, next_label):
        if len(labels) == n:
            out.append(tuple(labels))
            return
        for label in range(next_label + 1):
            extend(labels + [label], max(next_label, label + 1))

    extend([0], 1)
    return out


def refines(rho, pi):
    image = {}
    for a, b in zip(rho, pi):
        if a in image and image[a] != b:
            return False
        image[a] = b
    return True


def mobius(rho, pi):
    blocks = {}
    for a, b in zip(rho, pi):
        blocks.setdefault(b, set()).add(a)
    value = 1
    for block in blocks.values():
        k = len(block)
        value *= (-1) ** (k - 1) * math.factorial(k - 1)
    return value


def stirling_second(n, m):
    table = [[0] * (m + 1) for _ in range(n + 1)]
    table[0][0] = 1
    for i in range(1, n + 1):
        for j in range(1, min(i, m) + 1):
            table[i][j] = j * table[i - 1][j] + table[i - 1][j - 1]
    return table[n][m]


def fubini(n):
    return sum(
        stirling_second(n, j) * math.factorial(j)
        for j in range(n + 1)
    )


def condition_number(nuisance):
    return sum(
        math.comb(nuisance, r) * 2 ** (nuisance - r) * fubini(r)
        for r in range(nuisance + 1)
    )


def predicted_coefficient(rho, target):
    blocks = {}
    for i, label in enumerate(rho):
        blocks.setdefault(label, set()).add(i)

    root_block = blocks[rho[0]]
    if root_block & target:
        return 1 if len(blocks) == 1 else 0

    target_blocks = [
        block for label, block in blocks.items()
        if label != rho[0] and block & target
    ]
    nuisance_blocks = [
        block for label, block in blocks.items()
        if label != rho[0] and not (block & target)
    ]
    if len(target_blocks) != 1:
        return 0
    j = len(nuisance_blocks)
    return (-1) ** (j + 1) * math.factorial(j)


def exact_coefficient(rho, all_partitions, target):
    total = 0
    for pi in all_partitions:
        if not refines(rho, pi):
            continue
        if any(pi[0] == pi[b] for b in target):
            total += mobius(rho, pi)
    return total


def main():
    summary = []
    for n in range(2, 8):
        all_partitions = partitions(n)
        target_sets_checked = 0
        for mask in range(1, 1 << (n - 1)):
            target = {
                i + 1 for i in range(n - 1) if (mask >> i) & 1
            }
            nuisance = n - 1 - len(target)
            target_sets_checked += 1
            l1 = 0

            for rho in all_partitions:
                exact = exact_coefficient(rho, all_partitions, target)
                predicted = predicted_coefficient(rho, target)
                assert exact == predicted, (
                    n, sorted(target), rho, exact, predicted
                )
                if len(set(rho)) > 1:
                    l1 += abs(exact)

            assert l1 == condition_number(nuisance), (
                n, sorted(target), nuisance, l1,
                condition_number(nuisance)
            )

        summary.append({
            "terminal_count": n,
            "target_sets_checked": target_sets_checked,
            "condition_numbers": [
                condition_number(k) for k in range(n - 1)
            ],
        })

    expected = [1, 3, 11, 51, 299, 2163]
    assert [condition_number(k) for k in range(6)] == expected
    print(json.dumps({
        "verified": True,
        "arithmetic": "exact integer enumeration",
        "all_nonempty_target_sets_checked_through_n": 7,
        "condition_numbers": [
            {"nuisance_count": k, "L_k": condition_number(k)}
            for k in range(9)
        ],
        "partition_enumeration": summary,
    }, indent=2))


if __name__ == "__main__":
    main()
