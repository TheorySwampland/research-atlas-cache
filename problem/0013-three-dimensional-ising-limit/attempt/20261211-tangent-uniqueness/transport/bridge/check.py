"""Exact finite checks for path, product interpolation, and rank-one completion."""

from collections import defaultdict
from fractions import Fraction as Rational
from itertools import combinations, product
from math import atan, cos, log, pi, prod, sin, sqrt


def check_path(vertex_count, edges):
    # Each edge weight is exp(2J), so all configuration weights are rational.
    vertices = tuple(range(vertex_count))
    law = {}
    for spins in product((-1, 1), repeat=vertex_count):
        law[spins] = prod(weight for i, j, weight in edges if spins[i] == spins[j])
    total = sum(law.values())
    kernel = {
        (i, j): Rational(sum(weight * s[i] * s[j] for s, weight in law.items()), total)
        for i, j in product(vertices, repeat=2)
    }
    results = [0, 0, 0]
    for idx in vertices:
        others = [v for v in vertices if v != idx]
        for size in range(vertex_count):
            for pinned in combinations(others, size):
                mass = defaultdict(int)
                average = defaultdict(int)
                for spins, weight in law.items():
                    pattern = tuple(spins[j] for j in pinned)
                    mass[pattern] += weight
                    average[pattern] += spins[idx] * weight
                error = {
                    pattern: sum(kernel[idx, j] * s for s, j in zip(pattern, pinned))
                    - Rational(average[pattern], weight)
                    for pattern, weight in mass.items()
                }
                for pattern, value in error.items():
                    for position, sign in enumerate(pattern):
                        if sign != -1:
                            continue
                        upper = pattern[:position] + (1,) + pattern[position + 1 :]
                        diff = error[upper] - value
                        assert 0 <= diff <= 2 * kernel[idx, pinned[position]]
                        results[0] += 1
                for ghost in vertices:
                    actual = sum(
                        weight * spins[ghost] * error[tuple(spins[j] for j in pinned)]
                        for spins, weight in law.items()
                    ) / total
                    bound = sum(
                        kernel[idx, j] * kernel[j, ell] * kernel[ell, ghost]
                        for j in pinned for ell in pinned if j != ell
                    )
                    assert 0 <= actual <= bound
                    results[1] += 1
                    results[2] += int(0 < actual < bound)
    return results


def check_pair():
    def capacity(p):
        return p**2 / 2 - p**3 / 3

    count = 0
    values = [Rational(i, 12) for i in range(1, 12)]
    for (x, X), (y, Y) in product(combinations(values, 2), repeat=2):
        gain = min(X - x, Y - y, X * Y - x * y, (1 - x) * (1 - y) - (1 - X) * (1 - Y))
        assert gain >= min(x, 1 - X, y, 1 - Y) * min(X - x, Y - y)
        assert gain >= min(capacity(X) - capacity(x), capacity(Y) - capacity(y))
        count += 1
    return count


def check_project():
    # One cell, two spins on each side, with an arbitrary correlated flip vector.
    def value(v):
        return min(v[0] + v[1], v[2] + v[3])

    count = 0
    vectors = list(product((0, 1), repeat=4))
    for seed in range(1, 14):
        mass = [1 + (i**2 + seed * i + 3 * seed) % 17 for i in range(16)]
        total = sum(mass)
        a = [
            Rational(sum(w * v[i] for w, v in zip(mass, vectors)), total)
            for i in range(4)
        ]
        for d in product((0, 1, 4), repeat=4):
            h = [x * y for x, y in zip(a, d)]
            norm = sum(x * y for x, y in zip(a, h))
            result = Rational(0)
            for w, v in zip(mass, vectors):
                slope = sum(x * y for x, y in zip(h, v)) / norm if norm else 0
                result += w * value([x * slope for x in h])
            assert result / total == value(h)
            count += 1
    return count


def check_mixture():
    # Ordered probability laws on a four-state chain. Each arc is replaced
    # by a product-coin step with uniformly bounded conditional probabilities.
    count = 0
    for seed in range(1, 20):
        weights = [1 + (seed * j + j**2) % 7 for j in range(4)]
        base = [Rational(v, sum(weights)) for v in weights]
        for width in (16, 28, 39):
            theta = Rational(4, width)
            down = (1 - theta) / 2
            up = (1 + theta) / 2
            flux = {
                (i, j): theta * min(base[i], base[j]) * ((seed * i + j) % 7 + 1) / 16
                for i in range(2) for j in range(2, 4)
            }
            target, low, high = base.copy(), [Rational(0)] * 4, [Rational(0)] * 4
            for (i, j), amount in flux.items():
                target[i] -= amount
                target[j] += amount
                for row, prob in ((low, down), (high, up)):
                    row[i] += amount * (1 - prob) / theta
                    row[j] += amount * prob / theta
            for j in range(4):
                assert 0 <= base[j] - low[j] == target[j] - high[j]
            for p in range(12):
                p0 = Rational(p, 12)
                p1 = p0 + theta / 4
                assert p1 <= 1
                gain = min(
                    p1 - p0, theta, p1 * up - p0 * down,
                    (1 - p0) * (1 - down) - (1 - p1) * (1 - up),
                )
                assert gain >= theta / 16
                count += 1
    return count


def check_reflection():
    count = 0
    for size in (4, 5, 8, 13, 24, 40):
        for slope in (0.01, 0.05, 0.1):
            profile = [sin(pi * i / (size - 1)) for i in range(size)]
            test = [cos(pi * (i + 0.5) / size) for i in range(size)]
            u = [1.0 / size] * size
            for _ in range(size**2):
                next_u = [0.0] * size
                for i, mass in enumerate(u):
                    right = 0.5 + slope * profile[i] / size
                    next_u[i] += 0.5 * mass
                    next_u[min(i + 1, size - 1)] += 0.5 * right * mass
                    next_u[max(i - 1, 0)] += 0.5 * (1.0 - right) * mass
                assert abs(sum(next_u) - 1.0) < 1e-11
                assert 0.5 / size <= min(next_u) <= max(next_u) <= 2.0 / size
                assert max(abs(x - y) for x, y in zip(next_u, next_u[1:])) <= 20 * slope / size**2
                real = sum(x * y for x, y in zip(test, next_u))
                expected = 0.5 * (1.0 + cos(pi / size)) * sum(x * y for x, y in zip(test, u))
                expected -= slope * sin(pi / size) / size * sum(
                    x * y * sin(pi * (i + 0.5) / size) for i, (x, y) in enumerate(zip(u, profile))
                )
                assert abs(real - expected) < 1e-12
                u = next_u
                count += 1
            assert real <= -0.1 * slope
    return count


def check_ratio():
    # Sample the concavity calculations in ratio.md and escape.md.
    count = 0
    for radius in (1.0, 0.3, 0.1, 0.01, 0.001):
        width = radius / 4

        def escape_value(x):
            def primitive(v):
                return v * atan(v / radius) - 0.5 * radius * log(radius**2 + v**2)
            return sqrt(1 - x**2) + primitive(1) - primitive(abs(x))

        def clipped_value(x):
            if abs(x) >= width:
                return 1 - abs(x)
            return 1 - 0.5 * (width + x**2 / width)

        for step in (0.02, 0.05, 0.1):
            for index in range(-999, 1000):
                x = index / 1000
                jump = step * (abs(x) + radius)
                nodes = [
                    ((1 + sign * jump * x) / 2, (x + sign * jump) / (1 + sign * jump * x))
                    for sign in (-1, 1)
                ]
                assert abs(sum(p * y for p, y in nodes) - x) < 1e-12
                gap = escape_value(x) - sum(p * escape_value(y) for p, y in nodes)
                assert gap + 1e-13 >= 0.01 * step**2 * radius * escape_value(x)
                loss = clipped_value(x) - sum(p * clipped_value(y) for p, y in nodes)
                assert -1e-13 <= loss <= 20 * step**2 * radius * clipped_value(x) + 1e-13
                count += 1
    return count


if __name__ == "__main__":
    samples = [
        (5, [(0, 1, 2), (2, 3, 5), (3, 4, 3)]),
        (6, [(j, (j + 1) % 6, 2 + j) for j in range(6)] + [(1, 4, 4), (2, 5, 3)]),
        (7, [(i, j, 2 + (i * j + i + j) % 4) for i, j in combinations(range(7), 2)]),
    ]
    totals = tuple(map(sum, zip(*(check_path(*graph) for graph in samples))))
    print("pin increments, path inequalities, strict interior cases", totals)
    print("ordered product tables", check_pair())
    print("cell projection identities", check_project())
    print("mixture and simultaneous gains", check_mixture())
    print("reflected walk steps (floating point)", check_reflection())
    print("ratio martingale tests (floating point)", check_ratio())
