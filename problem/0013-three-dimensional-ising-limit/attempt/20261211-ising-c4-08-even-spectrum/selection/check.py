"""Exact finite graph checks for ghost.md, component.md and deletion.md."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import factorial, prod


def subsets(mask):
    current = mask
    while current:
        yield current
        current = (current - 1) & mask
    yield 0


def odd(bits):
    return bits.bit_count() % 2


def join(parts, edge):
    block = 0
    separate = []
    for piece in parts:
        if piece & edge:
            block |= piece
        else:
            separate.append(piece)
    return tuple(sorted(separate + [block]))


def graph_check(name, size, bonds, first, second):
    """Each input weight is tanh(J). The cosh factors cancel from the ratios."""
    whole = (1 << size) - 1
    edges = tuple(((1 << i) | (1 << j), u) for i, j, u in bonds)

    @cache
    def monomial(bits, which):
        x = (first, second)[which]
        return prod(x[i] for i in range(size) if bits & (1 << i))

    @cache
    def spin(domain):
        """Single current parity expansion without ghost edges."""
        states = {0: Q(1)}
        for edge, u in edges:
            if edge & domain != edge:
                continue
            following = defaultdict(Q, states)
            for parity, mass in states.items():
                following[parity ^ edge] += u * mass
            states = following
        plain, a, b, even, opposite = states[0], Q(), Q(), Q(), Q()
        for parity, mass in states.items():
            a += mass * monomial(parity, 0)
            b += mass * monomial(parity, 1)
            for left in subsets(domain):
                contribution = mass * monomial(left, 0) * monomial(left ^ parity, 1)
                if odd(left):
                    opposite += contribution
                else:
                    even += contribution
        return plain, a, b, even, opposite

    @cache
    def current(domain):
        """Independent red and blue currents, with open even edges retained."""
        vertices = tuple(1 << i for i in range(size) if domain & (1 << i))
        states = {(0, 0, vertices): Q(1)}
        for edge, u in edges:
            if edge & domain != edge:
                continue
            following = defaultdict(Q)
            for (red, blue, parts), mass in states.items():
                merged = join(parts, edge)
                following[red, blue, parts] += (1 - u * u) * mass
                following[red, blue, merged] += u * u * mass
                following[red ^ edge, blue, merged] += u * mass
                following[red, blue ^ edge, merged] += u * mass
                following[red ^ edge, blue ^ edge, merged] += u * u * mass
            states = following
        result = [Q() for _ in range(len(vertices) + 1)]
        connected = Q()
        for (red, blue, parts), mass in states.items():
            if blue:
                continue
            for left in subsets(domain):
                right = left ^ red
                n = sum(odd(left & piece) for piece in parts)
                assert all(not odd(red & piece) for piece in parts)
                assert odd(left) == odd(right) == n % 2
                term = mass * monomial(left, 0) * monomial(right, 1)
                result[n] += term
                if len(parts) == 1 and n == 1:
                    connected += term
        return result, connected

    @cache
    def selected(domain, k):
        """Separate recursion for the exact disjoint component sum."""
        if not k:
            _, a, b, _, _ = spin(domain)
            return a * b
        if k > domain.bit_count():
            return Q()
        ans = Q()
        for block in subsets(domain):
            if not block:
                continue
            remainder = domain ^ block
            if remainder.bit_count() < k - 1:
                continue
            crossing = prod(
                1 - u * u for edge, u in edges if edge & block and edge & remainder
            )
            ans += current(block)[1] * crossing * selected(remainder, k - 1)
        return ans / k

    _, _, _, full_even, full_odd = spin(whole)
    ratio_bound = full_odd / (full_even - full_odd)
    for domain in subsets(whole):
        z0, za, zb, ze, zo = spin(domain)
        mass, _ = current(domain)
        assert mass[0] == za * zb
        assert sum(mass[::2]) == z0 * ze
        assert sum(mass[1::2]) == z0 * zo
        if domain and zo:
            m = zo / ze
            odds = sum(mass[2::2]) / mass[0]
            correction = mass[1] / mass[0] - m
            assert (m - m / (3 * (1 - m))) * odds <= correction <= m * odds
        for k, value in enumerate(mass):
            assert value == selected(domain, k)
            if k:
                assert k * value <= ratio_bound * mass[k - 1]
            normalized_factorial = sum(
                value_j * (factorial(j) // factorial(j - k))
                for j, value_j in enumerate(mass) if j >= k and not j % 2
            ) / (z0 * ze)
            # Squaring removes all square roots in products of cosh factors.
            scale2 = prod(
                1 / ((1 - first[i] ** 2) * (1 - second[i] ** 2))
                for i in range(size) if (1 << i) & domain
            )
            upper2 = (scale2 * (zo / z0) ** 2) ** k
            if k % 2:
                upper2 *= (zo / ze) ** 2
            assert normalized_factorial ** 2 <= upper2

    support = [k for k, value in enumerate(current(whole)[0]) if value]
    print(f"{name}, {1 << size} induced graphs, nonzero component counts {support}")


if __name__ == "__main__":
    for name, n, pairs in (
        ("loop", 6, [(i, (i + 1) % 6) for i in range(6)]),
        ("chord", 5, [(i, (i + 1) % 5) for i in range(5)] + [(0, 2)]),
        ("complete", 4, list(combinations(range(4), 2))),
        ("split", 6, [(i, (i + 1) % 6) for i in range(6)] + [(1, 4)]),
    ):
        edges = [(i, j, Q(1 + ((i + 2 * j) % 4), 9)) for i, j in pairs]
        left = [Q(2 + i, 13) for i in range(n)]
        right = [Q(1 + (3 * i) % 5, 8) for i in range(n)]
        if name == "split":
            left[3:] = [Q()] * 3
            right[:3] = [Q()] * 3
        graph_check(name, n, edges, left, right)
