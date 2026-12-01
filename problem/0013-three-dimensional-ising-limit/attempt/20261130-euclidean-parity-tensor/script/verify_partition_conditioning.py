#!/usr/bin/env python3
"""Verify the partition-color decoder coefficients using exact integers."""

import json
import math


def partitions(n: int):
    out = []

    def rec(labels, next_label):
        if len(labels) == n:
            out.append(tuple(labels))
            return
        for label in range(next_label + 1):
            rec(labels + [label], max(next_label, label + 1))

    rec([0], 1)
    return out


def refines(rho, pi):
    image = {}
    for r, p in zip(rho, pi):
        if r in image and image[r] != p:
            return False
        image[r] = p
    return True


def mobius(rho, pi):
    blocks = {}
    for r, p in zip(rho, pi):
        blocks.setdefault(p, set()).add(r)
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


def main():
    rows = []
    for n in range(2, 8):
        ps = partitions(n)
        decoder_l1 = 0
        for rho in ps:
            m = len(set(rho))
            coarsenings = [pi for pi in ps if refines(rho, pi)]
            if rho[0] == rho[1]:
                coefficient = sum(mobius(rho, pi) for pi in coarsenings)
                expected = 1 if m == 1 else 0
            else:
                coefficient = sum(
                    mobius(rho, pi) for pi in coarsenings if pi[0] == pi[1]
                )
                expected = (-1) ** (m - 1) * math.factorial(m - 2)
            assert coefficient == expected, (n, rho, coefficient, expected)
            decoder_l1 += abs(coefficient)

        stirling_formula = 1 + sum(
            (stirling_second(n, m) - stirling_second(n - 1, m))
            * math.factorial(m - 2)
            for m in range(2, n + 1)
        )
        assert decoder_l1 == stirling_formula
        rows.append(
            {
                "n": n,
                "bell_number": len(ps),
                "decoder_l1": decoder_l1,
                "probability_lipschitz": decoder_l1 - 1,
                "factorial_lower_bound": math.factorial(n - 2),
            }
        )

    print(json.dumps({"verified": True, "rows": rows}, indent=2))


if __name__ == "__main__":
    main()
