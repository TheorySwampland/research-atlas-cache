"""Exact algebra checks for the direction and Wick identities. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from pathlib import Path
import re


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def cross(u, v):
    return tuple(u[i-2]*v[i-1] - u[i-1]*v[i-2] for i in range(3))


def test_integer_basis():
    e = tuple(tuple(int(i == j) for j in range(3)) for i in range(3))
    directions = e + tuple(tuple(a + sign*b for a, b in zip(u, v))
                           for u, v in combinations(e, 2) for sign in (1, -1))
    # The perpendicular directions have rank 0, 1 or 2.
    bad = {frozenset()} | {frozenset([w]) for w in directions}
    for u, v in combinations(directions, 2):
        bad.add(frozenset(w for w in directions if not dot(cross(u, v), w)))
    exceptions = []
    for removed, banned in product((frozenset(), *(frozenset([w]) for w in directions)), bad):
        usable = set(directions) - removed - banned
        index = gcd(*(dot(cross(i, j), k) for i, j, k in combinations(usable, 3)))
        if index == 1:
            continue
        assert len(removed) == 1 and index == 2
        w, = removed
        assert w in e and banned == {u for u in directions if dot(u, w) == 0}
        exceptions.append(w)
    assert set(exceptions) == set(e)
    print("tested integral direction patterns", 10 * len(bad), "parity exceptions", len(exceptions))


def test_edge_estimator():
    # Substitute noise into (6) and compare with the Wick expansion in (7).
    count = 0
    for g, v, c in product([F(0), F(4, 7), F(99, 100)], [F(1), F(9, 5)], [F(0), F(2, 3)]):
        a = -1/(2*(1-g))
        for x, y, z, w in product([1, -1], [1, -1], range(-2, 2), range(-2, 2)):
            r, s = x+z, y+w
            actual = r + a*(r*r - 1)*(r-s) - a*(v*(r-s)+2*(v-c)*r)
            first = (x*y-g)*z/(1-g)
            second = a*((x-y)*(z*z-v) + 2*x*(z*(z-w)-v+c))
            third = a*(z*z*(z-w)-v*(z-w)-2*(v-c)*z)
            assert actual == x + first + second + third
            count += 1
    print("tested Wick substitutions", count)


def test_document():
    for path in sorted(Path(__file__).parent.glob("*.md")):
        body = path.read_text()
        assert body.count("$$") % 2 == 0, path
        for line_number, line in enumerate(body.splitlines(), start=1):
            assert line.replace("$$", "").count("$") % 2 == 0, (path, line_number)
            for link in re.findall(r"\]\(([^()]+)\)", line):
                if not link.startswith(("https://", "http://", "#")):
                    assert (path.parent / link.split("#")[0]).exists(), (path, link)
    print("checked local links and math delimiters")


if __name__ == "__main__":
    test_integer_basis()
    test_edge_estimator()
    test_document()
