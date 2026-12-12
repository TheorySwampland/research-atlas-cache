"""Independent finite checks for the mixed current in field.md.

The physical edges in each colour have three states (0, positive even,
odd). Only the first colour has ghost edges. Vertex and edge weights are
specified by exp(coupling), so all normalizations are exact.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import permutations, product
from math import prod


def verify(fields, edges):
    n = len(fields)
    points = range(n)
    vertex = tuple(1 << x for x in points)
    full = (1 << n) - 1
    counts = defaultdict(int)

    def bits(mask):
        return (i for i in points if mask & vertex[i])

    def states(value):
        a, b = value.as_integer_ratio()
        return (2 * a * b, (a - b)**2, a**2 - b**2)

    ew = [states(u) for i, j, u in edges]
    hw = [states(v) for v in fields]
    zero = tuple(F(1) for _ in points)

    @cache
    def moment(vertices, source, field=True):
        if source & ~vertices:
            return F(0)
        active = list(bits(vertices))
        total = signed = F(0)
        for values in product((-1, 1), repeat=len(active)):
            s = [0] * n
            for i, v in zip(active, values):
                s[i] = v
            w = prod(a ** (s[i] * s[j]) for i, j, a in edges)
            w *= prod(v**k for v, k in zip(fields if field else zero, s))
            total += w
            signed += w * prod(s[i] for i in bits(source))
        return signed / total

    def q(x, *args):
        return moment(full, x, *args)

    def g(x):
        return q(x, False)

    @cache
    def parts(mask):
        blocks = list(vertex)
        for k, (i, j, _) in enumerate(edges):
            if mask & (1 << k):
                both = blocks[i] | blocks[j]
                for b in bits(both):
                    blocks[b] = both
        return tuple(blocks)

    def physical():
        for state in product(range(3), repeat=len(edges)):
            parity = support = 0
            weight = 1
            for k, (s, (i, j, _)) in enumerate(zip(state, edges)):
                weight *= ew[k][s]
                if s:
                    support |= 1 << k
                if s == 2:
                    parity ^= vertex[i] | vertex[j]
            yield parity, support, weight

    @cache
    def ghost(parity, clear=0):
        if parity & clear:
            return 0
        return prod(hw[i][2] if parity & vertex[i] else
                    hw[i][0] if clear & vertex[i] else sum(hw[i][:2])
                    for i in points)

    table = defaultdict(int)
    for (a, x, w), (b, y, z) in product(physical(), repeat=2):
        table[b, a, parts(x | y)] += w * z

    @cache
    def law(first, second, clear_at=None):
        entries = defaultdict(int)
        for (b, a, partition), weight in table.items():
            if b != second:
                continue
            clear = 0 if clear_at is None else partition[clear_at]
            entries[partition] += weight * ghost(a ^ first, clear)
        return entries

    vacuum = law(0, 0)
    base = sum(vacuum.values())

    def probability(entries, test):
        return F(sum(w * test(part) for part, w in entries.items()), base)

    def check(label, test):
        assert test, label
        counts[label] += 1

    for a in range(1 << n):
        for b in range(1 << n):
            if b.bit_count() % 2 == 0:
                check("mass", F(sum(law(a, b).values()), base) == q(a) * g(b))

    def retained(partition, marks):
        keep = full
        for w in bits(marks):
            keep &= ~partition[w]
        return keep

    @cache
    def expected(marks, i, v=None):
        out = F(0)
        for partition, weight in vacuum.items():
            keep = retained(partition, marks)
            if v is None:
                out += weight * moment(keep, vertex[i])
            else:
                out += weight * moment(keep, vertex[i] ^ vertex[v], False) * moment(keep, vertex[v])
        return out / base

    for i, v in product(points, repeat=2):
        a, b = vertex[i], vertex[v]
        pair = a ^ b
        single = law(a, 0)
        separated = probability(law(pair, 0), lambda p: p[i] != p[v])
        check("6", separated == q(pair) - g(pair) == probability(
            single, lambda p: moment(full & ~p[i], b)))
        clear = F(sum(law(0, pair, i).values()), base)
        if i != v:
            check("no-mark", q(pair) - q(a) * q(b) <= clear <= g(pair))
        for marks in range(1 << n):
            check("8", expected(marks, i) == probability(
                single, lambda p: not p[i] & marks))
            check("8", expected(marks, i, v) == probability(
                single, lambda p: p[i] == p[v] and not p[i] & marks))
        for w, c in enumerate(vertex):
            check("9", q(b) - expected(c, v) == g(b ^ c) * q(c))
            loss = g(pair) - probability(vacuum, lambda p:
                                         moment(full & ~p[w], pair, False))
            if i == v:
                loss = probability(vacuum, lambda p: p[w] == p[i])
            check("9", loss <= g(a ^ c) * q(b ^ c))
            check("10", probability(single, lambda p: p[i] == p[v] == p[w]) <=
                  q(b) * g(a ^ c) * q(b ^ c) + q(c) * g(a ^ b) * g(b ^ c))

    for a, c, x, y, z, w in permutations(points, 6):
        i, j = vertex[a], vertex[c]
        red = vertex[x] | vertex[y]
        blue = vertex[z] | vertex[w]
        left = probability(law(i ^ j, 0), lambda p:
                           p[a] == p[x] == p[y] and p[c] == p[z] == p[w] and p[a] != p[c])
        sep = probability(law(0, red | blue), lambda p: p[x] == p[y] and
                          p[z] == p[w] and p[x] != p[z])
        check("12", left <= q(i | red) * q(j | blue) * sep)
        t = F(1, 2) * (g(red)*g(blue)
                        - g(vertex[x] | vertex[z])*g(vertex[y] | vertex[w])
                        - g(vertex[x] | vertex[w])*g(vertex[y] | vertex[z])
                        + g(red | blue))
        check("mixed-loss", sep <= t + (q(vertex[x])*q(vertex[y])) * g(blue))
    print(f"vertices={n} edges={len(edges)}", dict(counts))


if __name__ == "__main__":
    a = F(3, 2)
    verify([a, F(1), F(5, 3)], [(0, 1, a), (1, 2, F(5, 4)), (2, 0, F(9, 7))])
    verify([a]*4, [(i, (i+1) % 4, F(5, 4)) for i in range(4)] + [(0, 2, a)])
    verify([a, F(1), F(5, 3), F(1), F(4, 3), F(9, 7)],
           [(i, (i+1) % 6, F(5, 4)) for i in range(6)])
