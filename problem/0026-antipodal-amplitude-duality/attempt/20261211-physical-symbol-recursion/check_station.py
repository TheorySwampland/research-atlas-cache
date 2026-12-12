"""Rational forest identities for the fourth and fifth layers."""

import sys
from itertools import product
from collections import defaultdict
from math import comb
from fractions import Fraction as Q

sys.dont_write_bytecode = True
from station import Localization, collect, raw, reduced, clear, clean
from forest import plus


def negraw(cost, levels=(1, 2, 3, 4)):
    """Negative small-sheet contribution expressed by a fixed central residue."""
    out = {k: defaultdict(Q) for k in levels}
    for j in range(-1, 4):
        for l in (0, 1, 2):
            if l == 2 and j == 0:
                continue
            b = Q(-comb(4, j + 1), 2)
            if l == 2:
                e = (2, 2)
                h = (0, 50 * (3 - j) - 4)
                edges = ((1, 0),)
                b *= 1 if j > 0 else -1
            else:
                e = (2, 1, 1)
                h = (0, 150, 150 - 100 * j + (-2 if l == 0 else 2))
                edges = ((1, 0), (2, 1))
            state = {}
            for m in range(-6, 7):
                dat = [(int(m < 0), 1 if m == 0 else 2 * int(m > 0))]
                vals = (int(m > 1), int(m + j - 1 > 0))
                if l == 2:
                    vals = (sum(vals),)
                dat.extend((int(u > 100 * m), v) for u, v in zip(h[1:], vals))
                state[m] = tuple(dat)
            task = Localization(h, e)
            for p, ce, blocks, seq, value in task.anchored(
                task.all, edges, (0, 0, "R", 1, 0), state, cost
            ):
                k = p + j - 3
                if k in levels:
                    collect(out[k], blocks, ce, seq, b * value * (-1) ** (p % 2))
    return {k: clean(d) for k, d in out.items()}


# J (pair), R (central residue), H (leg differences)
def terms(atom):
    if atom == "J":
        yield (1, 1), (1, -1), (0, 1), ((0, 1),), 1
        yield (1, 1), (-1, 1), (1, 0), ((0, 1),), -1
        yield (2,), (-1,), (1,), (), -1
    elif atom == "H":
        for u, v in product([1, -1], repeat=2):
            yield (1, 1), (u, v), (int(u < 0), int(v < 0)), (), u * v
    elif atom == "R":
        for sign in (1, -1):
            yield (2,), (sign,), (1,), (), sign
    else:
        raise NotImplementedError


def pairpred(atom1, atom2, coef=1, seq=(), p=(0, 0)):
    d = defaultdict(Q)
    for (e, a, b, r, f), (ee, x, y, u, g) in product(terms(atom1), terms(atom2)):
        if len(e) == 2 and len(ee) == 1:
            t = ee + e
            sig = x + a
            ty = y + b
            edges = tuple((i + 1, j + 1) for i, j in r)
            pow1 = tuple(0 if i != 0 else int(p[1]) for i in range(3))
            assert p[0] == 0
        else:
            t = e + ee
            sig = a + x
            ty = b + y
            edges = r + tuple((i + len(e), j + len(e)) for i, j in u)
            pow1 = tuple(
                int((i in [0, len(e)]) and p[int(i == len(e))]) for i in range(len(t))
            )
        h = tuple(s * 10 + i for i, s in enumerate(sig))
        d[h, ty, edges, pow1, seq] += coef * f * g
    return d


def flatten(src):
    return {
        (key, z): v
        for key, t in reduced(src).items()
        for z, v in clear(t, len(key[1])).items()
    }


def weighted_pair():
    # sum over two orientations of the second pair and its local term
    # multiply by z - (a+b)/2 on the two distinct legs, z-a on a local pair
    d = defaultdict(Q)
    for (h, b, edges, pp, seq), f in pairpred("R", "J", Q(1, 2)).items():
        for i in range(len(pp)):
            powers = tuple(int(m == i) for m in range(len(pp)))
            d[h, b, edges, powers, seq] += f * (1 if i == 0 else -Q(1, len(pp) - 1))
    # Add half the factor F-- - (F+- + F-+)/2.
    for z in (-1, 1):
        for a, b in [(-1, -1), (1, -1), (-1, 1)]:
            factor = Q(1, 2) if a == b else -Q(1, 4)
            sig = (10 * z, 11 * a, 12 * b)
            ty = (1, int(a < 0), int(b < 0))
            d[sig, ty, (), (0, 0, 0), ()] += z * factor
    return d


def test():
    t = (0,)
    one = raw(1, range(1, 35))
    two = raw(2, range(1, 35))
    first = negraw(1, range(1, 35))
    second = negraw(2, range(1, 35))
    for data in (one, two, first, second):
        for k, x in data.items():
            if k > 2:
                assert not reduced(x)
    for k, c in [(1, 4), (2, 1)]:
        assert flatten(one[k]) == flatten(pairpred("J", "J", -Q(c, 2)))
        assert flatten(first[k]) == flatten(pairpred("R", "J", Q(c, 2)))
    assert flatten(two[2]) == flatten(pairpred("J", "J", -1, t))
    onepower = defaultdict(Q, pairpred("J", "J", -3, t))
    plus(onepower, -2, pairpred("J", "H"))
    assert flatten(two[1]) == flatten(clean(onepower))
    residual = defaultdict(Q, weighted_pair())
    plus(residual, Q(3, 4), pairpred("R", "J", 1, t))
    actual = flatten(second[2])
    residual1 = defaultdict(Q, actual)
    plus(residual1, -1, flatten(clean(residual)))
    assert not clean(residual1), list(clean(residual1).items())[:6]
    rest = defaultdict(Q, flatten(second[1]))
    plus(rest, -4, actual)
    plus(rest, 1, flatten(pairpred("R", "J", 1, t)))
    plus(rest, -1, flatten(pairpred("R", "H")))
    assert not clean(rest), list(clean(rest).items())[:5]
    print("all positive exponents agree at both orders in both sectors")


if __name__ == "__main__":
    test()
