"""Localize shifted Mellin trees by their integer pole data.

Algebra over rational coefficients, t_j markers and nonnegative powers of z_i.
A station records (sign, occupancy) at every vertex. H is the unshifted order.
"""

import sys
from collections import defaultdict
from functools import cache
from itertools import product
from math import factorial
from fractions import Fraction as Q

sys.dont_write_bytecode = True
from check_contour import alltrees, group, clean, vandermonde
from check_cut import occupied, component


@cache
def timecoeff(delta, degree):
    """[x^degree] exp(delta * Theta(x)), in ordinary times."""
    if not degree:
        return {(): Q(1)}
    out = defaultdict(Q)
    for i in range(degree):
        for seq, c in timecoeff(delta, degree - 1 - i).items():
            out[tuple(sorted((i,) + seq))] += delta * c * Q(i + 1, degree)
    return clean(out)


def combine(a, b):
    return tuple(sorted(a + b))


def patterns(vertices, edges):
    for m, d in enumerate(edges):
        remain = edges[:m] + edges[m + 1 :]
        part = component(d[0], remain)
        other = tuple(i for i in vertices if i not in part)
        yield (
            part,
            other,
            tuple(e for e in remain if e[0] in part),
            tuple(e for e in remain if e[0] in other),
        )


class Localization:
    def __init__(self, h, e):
        self.h = h
        self.e = e
        self.all = tuple(range(len(e)))
        self.splits = {}

    def change(self, active, level, datum, low):
        """List of a marked single change, and its background at the station."""
        row = [(int(low), 0 if low else e) for e in self.e]
        # Contours shift first, in rank order or reverse rank order.
        for i in sorted(active, key=self.h.__getitem__, reverse=not low):
            s, b = datum[i]
            if s != low:
                yield (level, i, "C", s - int(low), 0), tuple(row)
                row[i] = (s, row[i][1])
        for i in active:
            s, b = datum[i]
            if b != row[i][1]:
                yield (level, i, "B", b - row[i][1], 0), tuple(row)
                row[i] = (s, b)

    def centered(self, vertices, edges, mark, row):
        x, i, typ, delta, d = mark
        updates = []
        if typ == "C":
            updates = [(1, row[i][1], d, (), delta), (0, row[i][1], d, (), -delta)]
        elif typ == "B":
            s, b = row[i]
            updates = [(s, b + delta, d, (), 1)]
            for l in range(d + 1):
                for seq, c in timecoeff(delta, l).items():
                    updates.append((s, b, d - l, seq, -c))
        elif typ == "R":
            updates = [(1, row[i][1], d, (), 1), (0, row[i][1], d, (), -1)]
        else:
            raise ValueError(typ)
        exp = x * sum(self.e[j] for j in vertices)
        for sig, occ, power, seq, c in updates:
            ranks = sorted(vertices, key=self.h.__getitem__)
            loc = tuple(
                (j, int(sig), occ, power) if j == i else (j, *row[j], 0) for j in ranks
            )
            yield exp, edges, (loc,), seq, c

    def anchored(self, vertices, edges, mark, state, cost):
        """A tree bearing a single dynamical or contour anchor."""
        x = mark[0]
        if cost == 0:
            yield from self.centered(
                vertices,
                edges,
                mark,
                state[x],
            )
            return
        # Activate one further station in a telescoping order.
        for n in range(x + 1, max(state) + 1):
            for new, row in self.change(vertices, n, state[n], False):
                sub = {j: state[j] for j in range(x, n)}
                sub[n] = row
                yield from self.separated(vertices, edges, mark, new, sub, cost)
        for m in range(x - 1, min(state) - 1, -1):
            for new, row in self.change(vertices, m, state[m], True):
                sub = {j: state[j] for j in range(m + 1, max(state) + 1)}
                sub[m] = row
                yield from self.separated(vertices, edges, new, mark, sub, cost)

    def separated(self, vertices, edges, left, right, state, cost):
        if cost <= 0:
            return
        m, i = left[:2]
        n, j = right[:2]
        denom = Q(1, m - n)
        # Split off each of the simple edges between the two anchors.
        if (vertices, edges) not in self.splits:
            self.splits[vertices, edges] = list(patterns(vertices, edges))
        for a, b, ea, eb in self.splits[vertices, edges]:
            if (i in a) == (j in a):
                continue
            direction = 1 if i in a else -1
            if direction < 0:
                a, b, ea, eb = b, a, eb, ea
            for l in range(cost):
                for p, e1, c1, t1, w1 in self.anchored(a, ea, left, state, l):
                    for q, e2, c2, t2, w2 in self.anchored(
                        b, eb, right, state, cost - 1 - l
                    ):
                        yield (
                            p + q,
                            e1 + e2,
                            c1 + c2,
                            combine(t1, t2),
                            w1 * w2 * direction * denom,
                        )
        # The endpoint z-m is either still anchored, or releases a moment.
        for a, b, direction in [(left, right, -1), (right, left, 1)]:
            lev, u, typ, delta, power = a
            if cost > 1:
                deeper = (*a[:4], power + 1)
                marks = (deeper, b) if direction < 0 else (b, deeper)
                for p, e, c, t, w in self.separated(
                    vertices, edges, *marks, state, cost - 1
                ):
                    yield p, e, c, t, direction * w * denom
            if typ == "B":
                for seq, v in timecoeff(delta, power + 1).items():
                    for p, e, c, t, w in self.anchored(
                        vertices, edges, b, state, cost - 1
                    ):
                        yield p, e, c, combine(seq, t), direction * w * denom * v

    def free(self, kind, v, edges, cost):
        h = self.h
        lo, hi = min(h) // 100 - 3, max(h) // 100 + 3
        rows = {
            m: tuple(
                (int(c > 100 * m), occupied(m + j, u)) for c, j, u in zip(h, v, kind)
            )
            for m in range(lo, hi + 1)
        }
        assert rows[lo] == tuple((1, 0) for _ in h)
        assert rows[hi] == tuple((0, e) for e in self.e)
        for m in range(lo + 1, hi):
            for n in range(m + 1, hi):
                if not any(s == 0 or b for s, b in rows[m]) or not any(
                    s == 1 or b < e for (s, b), e in zip(rows[n], self.e)
                ):
                    continue
                for first, row1 in self.change(self.all, m, rows[m], True):
                    for last, row2 in self.change(self.all, n, rows[n], False):
                        state = {i: rows[i] for i in range(m + 1, n)}
                        state[m], state[n] = row1, row2
                        yield from self.separated(
                            self.all, edges, first, last, state, cost
                        )


def collect(out, blocks, edges, seq, c):
    h = [0] * sum(map(len, blocks))
    t = [0] * len(h)
    powers = [0] * len(h)
    for part, block in enumerate(blocks):
        for j, (i, sign, b, pow) in enumerate(block):
            h[i] = 100 * sign - 50 + 10 * j + part
            t[i] = b
            powers[i] = pow
    out[tuple(h), tuple(t), edges, tuple(powers), seq] += c


def raw(cost, levels=(1, 2, 3, 4, 5, 6, 7)):
    out = {k: defaultdict(Q) for k in levels}
    for kind, e, ct, pref, v, edges, f in alltrees():
        base = sum(i * j for i, j in zip(v, e)) + pref
        h = tuple(c - 100 * x for c, x in zip(ct, v))
        task = Localization(h, e)
        for p, E, blocks, seq, value in task.free(kind, v, edges, cost):
            k = base + p
            if k in levels:
                collect(out[k], blocks, E, seq, value * f * (-1) ** ((k - pref) % 2))
    return {k: clean(d) for k, d in out.items()}


def normalize(h, typ, edges, f, powers):
    n = len(h)
    for g, sgn in group(n):
        # g[old] = new
        ginv = tuple(g.index(i) for i in range(n))
        newh = tuple(h[j] for j in ginv)
        newty = tuple(typ[j] for j in ginv)
        newpowers = tuple(powers[j] for j in ginv)
        newedges = tuple((g[i], g[j]) for i, j in edges)
        coeff = Q(f * sgn, len(group(n)))
        # Sort each group by label, preserving sign of height.
        order = sorted(range(n), key=newh.__getitem__)
        newS = tuple(int(newh[i] > 0) for i in range(n))
        for k in range(n):
            for l in range(n - 1):
                j, i = order[l : l + 2]
                if newS[j] != newS[i] or j < i:
                    continue
                order[l], order[l + 1] = i, j
                if (i, j) not in newedges and (j, i) not in newedges:
                    continue
                if n == 2 or (n == 3 and i == 0) or (n == 4 and (j - i) % 2 == 0):
                    continue
                # Residue q_i=q_j.
                factor = coeff * (1 if (i, j) in newedges else -1)
                if n == 4:
                    others = tuple(
                        next(k for k in range(a, 4, 2) if k not in (i, j))
                        for a in [0, 1]
                    )
                    factor *= (-1) ** sum(k < 2 for k in others)
                else:
                    others = (0,)
                relabel = {q: 1 + m for m, q in enumerate(others)}
                relabel.update({i: 0, j: 0})
                hh = [0] * (n - 1)
                for r, q in enumerate(order):
                    hh[relabel[q]] = r + 1 - 10 * (1 - newS[q])
                bb = (newty[i] + newty[j],) + tuple(newty[q] for q in others)
                rest = tuple(
                    (relabel[a], relabel[b])
                    for a, b in newedges
                    if set((a, b)) != {i, j}
                )
                newpow = (newpowers[i] + newpowers[j],) + tuple(
                    newpowers[q] for q in others
                )
                yield from normalize(tuple(hh), bb, rest, factor, newpow)
        yield newS, newty, newedges, coeff, newpowers


def reduced(d):
    groups = defaultdict(lambda: defaultdict(Q))
    for (h, b, edges, powers, time), f in d.items():
        for sig, t, es, c, pp in normalize(h, b, edges, f, powers):
            n = len(sig)
            sign = (-1) ** sum(i > j for i, j in es)
            edges2 = tuple(sorted(tuple(sorted(pair)) for pair in es))
            assert set(edges2) <= set(vandermonde(n))
            key = time, sig, t
            groups[key][edges2, pp] += sign * c
    return {k: clean(v) for k, v in groups.items() if clear(v, len(k[1]))}


def clear(group, n):
    out = defaultdict(Q)
    for (edges, pp), c in group.items():
        assert len(set(edges)) == len(edges)
        rem = tuple(p for p in vandermonde(n) if p not in edges)
        for choice in product((0, 1), repeat=len(rem)):
            new = list(pp)
            for pair, j in zip(rem, choice):
                new[pair[j]] += 1
            out[tuple(new)] += c * (-1) ** sum(choice)
    return clean(out)


if __name__ == "__main__":
    for expense in [1, 2]:
        data = raw(expense)
        for k, v in data.items():
            d = reduced(v)
            print(expense, k, len(v), len(d))
