"""Finite proof of the rational identities after normalizing the shifted trees."""

import sys

sys.dont_write_bytecode = True
from forest import cache, Q, scalar, mixed, localized, comb, clean, defaultdict
import itertools as it


@cache
def alltrees():
    l = []
    for kind in ("ssss", "Fss", "Pss", "FF", "FP", "PP"):
        src = (
            scalar()
            if kind == "ssss"
            else mixed(kind)
            if kind.endswith("ss")
            else localized(kind)
        )
        for (e, pairs, ct, pref), v, edges, f in src:
            v = tuple(map(int, v))
            l.append((kind, e, ct, pref, v, edges, f))
    return tuple(l)


def raw(lev):
    for case, e, ct, pref, v, edges, f in alltrees():
        k = sum(a * b for a, b in zip(v, e)) + pref
        if (lev - k) % 4:
            continue
        m = tuple(int(x + (lev - k) // 4) for x in v)
        sign = (-1) ** (sum(x * y for x, y in zip(m, e)) % 2)
        h = tuple(c - 100 * j for c, j in zip(ct, m))
        typ = tuple(
            int(j > 0)
            if r == "s"
            else (int(j > 1) + int(j >= 0) if r == "F" else int(j > 0) + int(j >= 0))
            for j, r in zip(m, case)
        )
        yield h, typ, edges, f * sign


@cache
def group(n):
    if n == 4:
        return tuple(
            (g, sgn)
            for g in it.permutations(range(4))
            if ((g[0] - g[2]) % 2 == 0)
            for sgn in [(-1) ** int((g[0] > g[2]) != (g[1] > g[3]))]
        )
    if n == 3:
        return (((0, 1, 2), 1), ((0, 2, 1), 1))
    return (((0, 1), 1), ((1, 0), 1))


def normalize(h, typ, edges, f):
    n = len(h)
    for g, sgn in group(n):
        # g[old] = new
        ginv = tuple(g.index(i) for i in range(n))
        newh = tuple(h[j] for j in ginv)
        newty = tuple(typ[j] for j in ginv)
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
                yield from normalize(tuple(hh), bb, rest, factor)
        yield newS, newty, newedges, coeff


def base(lev):
    out = defaultdict(lambda: defaultdict(Q))
    for h, t, edges, f in raw(lev):
        for s, t1, E, c in normalize(h, t, edges, f):
            sign = (-1) ** sum(i > j for i, j in E)
            key = tuple(sorted(tuple(sorted(pair)) for pair in E))
            out[(s, t1)][key] += c * sign
    return {k: clean(v) for k, v in out.items() if any(v.values())}


def vandermonde(length):
    return tuple(it.combinations(range(length), 2))


def cleared(h, length):
    out = defaultdict(Q)
    for edges, value in h.items():
        allpairs = vandermonde(length)
        assert len(set(edges)) == len(edges) and set(edges) <= set(allpairs)
        rem = tuple(pair for pair in allpairs if pair not in edges)
        for factors in it.product((0, 1), repeat=len(rem)):
            word = tuple(sorted(pair[choice] for pair, choice in zip(rem, factors)))
            out[word] += value * (-1) ** sum(factors)
    return clean(out)


def predicted(k):
    ans = defaultdict(lambda: defaultdict(Q))
    if -4 <= k <= 0:
        c = Q(comb(4, k + 4), 2)
        for i in [0, 1]:
            d = c * (2 * i - 1)
            if k <= -2:
                ans[(i, 1, 1), (1, 0, 0)][((0, 1), (0, 2))] += d
            else:
                ans[(i, 0, 1), (1, 1, 0)][((0, 2), (1, 2))] -= d
                ans[(i, 1, 0), (1, 0, 1)][((0, 1), (1, 2))] += d
                ans[(i, 1 - i), (1, 1)][((0, 1),)] -= d / 2
    return ans


def verify():
    active = []
    for level in range(-39, 40):
        found, expected = base(level), predicted(level)
        for key in set(found) | set(expected):
            n = len(key[0])
            assert cleared(found.get(key, {}), n) == cleared(
                expected.get(key, {}), n
            ), (level, key, found.get(key), expected.get(key))
        if expected:
            active.append(level)
    # Outside this window each of the four residue classes repeats.
    for level in [-39, -38, -37, -36, 36, 37, 38, 39]:
        for h, t, edges, f in raw(level):
            assert all(x * level < 0 for x in h)
            assert all(x == 0 for x in t) if level < 0 else sum(t) == 4
    print("Exact common-contour identities hold. Nonzero levels:", active)


if __name__ == "__main__":
    verify()
