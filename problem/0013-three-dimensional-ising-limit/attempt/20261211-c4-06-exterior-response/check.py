"""Exact finite graph checks for marker.md."""

from fractions import Fraction as Q
from itertools import combinations
from math import prod


def spin(mask, labels):
    return (-1) ** ((mask & labels).bit_count())


def expectation(values, weights):
    return Q(sum(value * weight for value, weight in zip(values, weights)), sum(weights))


def verify_graph(n, edges):
    cube = range(1 << n)
    character = [[spin(mask, labels) for mask in cube] for labels in cube]
    weights = [
        prod(c + character[(1 << i) | (1 << j)][mask] for i, j, c in edges)
        for mask in cube
    ]
    moments = [expectation(row, weights) for row in character]

    def covariance(b, h):
        return moments[b ^ h] - moments[b] * moments[h]

    even = [b for b in cube if not (b.bit_count() % 2)]
    pairs = [b for b in even if b.bit_count() == 2]
    positive = 0
    masks_checked = 0
    determinant_checks = 0
    for f in even[1:]:
        for j in even[1:]:
            # Independent check by summing exactly at each q.
            signed_table = [
                sum(
                    weights[s] * weights[s ^ q]
                    * (character[f][s] - character[f][s ^ q])
                    * (character[j][s] - character[j][s ^ q])
                    for s in cube
                )
                for q in cube
            ]
            assert min(signed_table) >= 0
            masks_checked += len(signed_table)
            assert sum(signed_table) == 2 * sum(weights) ** 2 * covariance(f, j)
            if sum(signed_table) == 0:
                continue
            positive += 1
            for a in pairs:
                numerator = (
                    moments[a] * covariance(f ^ a, j)
                    - moments[f ^ a] * covariance(a, j)
                )
                assert expectation(character[a], signed_table) == numerator / covariance(f, j)

    for a in pairs:
        p = moments[a]
        assert 0 < p < 1
        for j0, j1 in combinations(even[1:], 2):
            l = [covariance(b, j0) for b in cube]
            h = [covariance(b, j1) for b in cube]
            if not l[a]:
                continue

            def determinant(b, u):
                def evaluate(row):
                    return (
                        row[a] + u * row[b],
                        -row[a] + u * (p * row[a ^ b] - moments[a ^ b] * row[a]),
                    )

                e, et = evaluate(l)
                r, rt = evaluate(h)
                return e * rt - r * et

            coeff = {b: (4 * determinant(b, 1) - determinant(b, 2)) / 2 for b in even}
            for b in even:
                assert (coeff[b] - p * coeff[b ^ a]) / (1 - p**2) == (
                    h[b] * l[a] - h[a] * l[b]
                )
                determinant_checks += 1
    print(n, masks_checked, positive, determinant_checks)


if __name__ == "__main__":
    verify_graph(4, [(0, 1, 2), (1, 2, 3), (2, 3, 4), (3, 0, 5)])
    verify_graph(5, [(i, j, 2 + (i + j) % 4) for i, j in combinations(range(5), 2)])
    verify_graph(6, [(i, (i + 1) % 6, 3) for i in range(6)] + [(1, 4, 2)])
