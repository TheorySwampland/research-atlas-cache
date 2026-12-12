"""Exact finite coefficient checks for path.md. Run with uv run --no-project python -B verify.py."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, factorial, prod


def powers(n, degree):
    return [p for p in product(range(degree + 1), repeat=n) if sum(p) <= degree]


def add_one(exponent, i, increment=1):
    result = list(exponent)
    result[i] += increment
    return tuple(result)


def check_graph(n, edges, edge_bound, edge_total):
    """Compare coefficients after multiplying by Z (or Z^2) and all edge factorials."""

    signs = list(product((-1, 1), repeat=n))
    counts = [
        e for e in product(range(edge_bound + 1), repeat=len(edges)) if sum(e) <= edge_total
    ]
    monomials = [p for p in powers(n, 5) if sum(p) % 2 == 1]
    adjacency = [[] for _ in range(n)]
    for edge_number, (i, j) in enumerate(edges):
        adjacency[i].append((edge_number, j))
        adjacency[j].append((edge_number, i))

    @cache
    def degree(multiplicity):
        return tuple(sum(multiplicity[e] for e, _ in adjacency[i]) for i in range(n))

    @cache
    def paths(start, multiplicity):
        """Count ordered walks with chosen edge copies. Store endpoint and unused edge counts."""
        result = Counter({(start, multiplicity): 1})
        for e, target in adjacency[start]:
            if multiplicity[e] == 0:
                continue
            smaller = add_one(multiplicity, e, -1)
            for state, number in paths(target, smaller).items():
                result[state] += multiplicity[e] * number
        return result

    @cache
    def site_integral(power, visits):
        if power % 2:
            return Fraction(0)
        if visits == 0:
            return Fraction(1)
        # Direct polynomial expansion of (1-t^2)^(visits-1), independent of the walk count.
        value = sum(
            Fraction((-1) ** a * comb(visits - 1, a), power + 2 * a + 1)
            for a in range(visits)
        )
        return value / (2 ** (visits - 1) * factorial(visits - 1))

    @cache
    def kernel(start, end, multiplicity, exponent):
        result = Fraction(0)
        for (endpoint, unused), number in paths(start, multiplicity).items():
            if endpoint != end:
                continue
            visits = tuple(
                (degree(multiplicity)[i] - degree(unused)[i] + (i == start) + (i == end)) // 2
                for i in range(n)
            )
            result += number * prod(
                site_integral(exponent[i] + degree(unused)[i], visits[i]) for i in range(n)
            )
        return result

    @cache
    def raw(multiplicity, exponent):
        return int(all((a + b) % 2 == 0 for a, b in zip(degree(multiplicity), exponent)))

    @cache
    def expanded(monomial):
        terms = []
        for a in product(*(range(p + 1) for p in monomial)):
            b = tuple(p - q for p, q in zip(monomial, a))
            coefficient = (-1) ** sum(b) * prod(comb(p, q) for p, q in zip(monomial, a))
            terms.append((a, b, coefficient))
        return terms

    @cache
    def right_amplitude(multiplicity, root, monomial):
        value = Fraction(0)
        for i in range(n):
            if monomial[i] == 0:
                continue
            first = add_one(monomial, i, -1)
            for j in range(n):
                if first[j] == 0:
                    continue
                second = add_one(first, j, -1)
                derivative = -2 * monomial[i] * first[j]
                for e, f, coefficient in expanded(multiplicity):
                    # The edge product uses plus, in contrast with the spin differences.
                    coefficient *= (-1) ** sum(f)
                    for a, b, term in expanded(second):
                        value += derivative * coefficient * term * (
                            kernel(i, j, e, add_one(a, root)) * raw(f, b)
                            + kernel(i, j, e, a) * raw(f, add_one(b, root))
                        )
        return value

    @cache
    def left_polynomial(root, monomial, x, y):
        d = tuple(a - b for a, b in zip(x, y))
        s = tuple(a + b for a, b in zip(x, y))

        def evaluate(exponent):
            return prod(a ** p for a, p in zip(d, exponent))

        return d[root] * evaluate(monomial) - s[root] * sum(
            s[i] * p * evaluate(add_one(monomial, i, -1))
            for i, p in enumerate(monomial)
            if p
        )

    @cache
    def edge_coefficient(multiplicity, x, y):
        return prod(
            (x[i] * x[j] + y[i] * y[j]) ** m for m, (i, j) in zip(multiplicity, edges)
        )

    checks = Counter()
    for multiplicity, monomial, root in product(counts, monomials, range(n)):
        expected = raw(multiplicity, add_one(monomial, root))
        actual = Fraction(0)
        for j, p in enumerate(monomial):
            if p == 0:
                continue
            derivative = add_one(monomial, j, -1)
            a = kernel(root, j, multiplicity, derivative)
            assert a == kernel(j, root, multiplicity, derivative)
            actual += p * a
            checks["symmetry"] += 1
        assert actual == expected, (multiplicity, monomial, root, expected, actual)
        checks["single"] += 1
        checks["positive single"] += expected > 0
        left = Fraction(
            sum(
                left_polynomial(root, monomial, x, y) * edge_coefficient(multiplicity, x, y)
                for x, y in product(signs, repeat=2)
            ),
            len(signs) ** 2,
        )
        right = right_amplitude(multiplicity, root, monomial)
        assert left == right, (multiplicity, monomial, root, left, right)
        checks["amplitude"] += 1
        checks["nonzero amplitude"] += left != 0
    print(f"n={n}, edges={len(edges)}, checks={dict(checks)}")


def main():
    check_graph(1, (), 0, 0)
    check_graph(2, ((0, 1),), 8, 8)
    check_graph(3, ((0, 1), (1, 2), (0, 2)), 3, 5)
    check_graph(4, ((0, 1), (1, 2), (2, 3), (0, 3)), 2, 4)


if __name__ == "__main__":
    main()
