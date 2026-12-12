"""Exact checks of all period-free lengths of the first collinear power."""
import sys
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, factorial

sys.dont_write_bytecode = True
from check_second import two_loop, three_loop, shuffle


def add(*terms):
    out = defaultdict(F)
    for scale, term in terms:
        for w, c in term.items():
            out[w] += scale*c
    return {w: c for w, c in out.items() if c}


@cache
def xp(m):
    return {w: (-1)**w.count(0) for w in product((0, 1), repeat=m)}


def cat(*series):
    out = defaultdict(F)
    for items in product(*(s.items() for s in series)):
        w, c = (), F(1)
        for word, value in items:
            w += word
            c *= value
        out[w] += c
    return {w: c for w, c in out.items() if c}


def sub(seq, mask):
    return tuple(a for j, a in enumerate(seq) if mask & (1 << j))


@cache
def flow(seq):
    # Q(0)=U+B.  Differentiate the Riccati equation by Leibniz's rule.
    if not seq:
        return {(0,): F(1), (1,): F(1)}
    j, rem = seq[0], seq[1:]
    terms = [] if rem else [(-F(1, 2), xp(j+2))]
    for m in range(1 << len(rem)):
        terms.append((F(1, 2), cat(flow(sub(rem, m)), xp(j), flow(sub(rem, ~m)))))
    return add(*terms)


@cache
def marked(seq, word, power):
    # The marker in (11). The sequence lists its common-time derivatives.
    k = len(word)
    if power == 0:
        if seq:
            return 0
        zeros = word.count(0)
        return comb(k, zeros)*((tuple(sorted(word)) == word)
                               + (tuple(sorted(word, reverse=True)) == word))
    if k and any(i != (1-power)//2 for i in word):
        return 0
    order = sum(j+1 for j in seq)
    if not order:
        return int(k == 0)
    return power**sum(seq)*comb(order+k-1, k)


@cache
def cut(seq, w, power):
    out = defaultdict(F)
    for i in range(len(w)+1):
        for j in range(i, len(w)+1):
            factor = marked(seq, w[i:j], power)
            if not factor:
                continue
            for key, n in shuffle(w[:i], w[j:][::-1]).items():
                out[key] += factor*n
    return out


@cache
def cut_flow(seq, left, right, power):
    out = defaultdict(F)
    for m in range(1 << len(seq)):
        words = cat(xp(left), flow(sub(seq, m)), xp(right))
        for w, value in words.items():
            for key, coeff in cut(sub(seq, ~m), w, power).items():
                out[key] += value*coeff
    return {k: c/2 for k, c in out.items() if c}


def operators():
    # (left, right, external X factors); orders are relative powers of q.
    unity = {(0, 0, 0): F(1)}
    f1 = {(2, 0, 0): -F(7, 4), (0, 2, 0): -F(7, 4), (1, 1, 0): F(1, 2)}
    f2 = {(4, 0, 0): F(27, 8), (0, 4, 0): F(27, 8),
          (3, 1, 0): -F(1, 2), (1, 3, 0): -F(1, 2), (2, 2, 0): -F(1, 4)}
    p1 = {(1, 0, 1): F(1), (0, 1, 1): F(1)}
    p2 = {(3, 0, 1): -F(1), (0, 3, 1): -F(1)}
    first = add((1, f1), (1, p1))
    second = defaultdict(F, add((1, f2), (1, p2)))
    for a, ca in first.items():
        for b, cb in first.items():
            second[tuple(x+y for x, y in zip(a, b))] += ca*cb/2
    pref = [unity, first, second]
    # (common-time derivatives, external L_v power)
    heat = [{((), 0): F(1)},
            {((0, 0), 0): -F(1), ((0,), 1): F(2)},
            {((0, 0, 0, 0), 0): F(1, 2), ((0, 2), 0): F(2),
             ((1, 1), 0): F(1, 2), ((0, 0, 0), 1): -F(2),
             ((2,), 1): -F(2), ((0, 0), 2): F(2)}]
    return pref, heat


def upper(loop):
    pref, heat = operators()
    out = defaultdict(F)
    for i in range(loop):
        for (seq, k), a in heat[loop-i-1].items():
            for (left, right, phase), b in pref[i].items():
                for p in [-1, 0, 1]:
                    for w, c in cut_flow(seq, left, right, p).items():
                        for x, sign in xp(phase).items():
                            scale = sign*factorial(phase)*a*b*c
                            for key, n in shuffle(w, x).items():
                                out[p, k, key] += scale*n
    return {k: c for k, c in out.items() if c}


@cache
def endpoint(w):
    # Expansion at large A in z=1/A; arrays use ordinary powers of Y=log z.
    if not w:
        return {0: F(1)}, {}
    seed, linear = endpoint(w[:-1])
    forcing = add((-1, seed), (int(w[-1] == 0), linear))
    ans = defaultdict(F)
    for j, c in forcing.items():
        for d in range(j+1):
            ans[j-d] += (-1)**d*c*factorial(j)/factorial(j-d)
    zero = {len(w): F(1, factorial(len(w)))} if not any(w) else {}
    return zero, ans


def normalized(series):
    out = defaultdict(F, series)
    zero = defaultdict(F)
    for side in [-1, 1]:
        for (p, k, w), coeff in series.items():
            if p not in [0, side]:
                continue
            lead, linear = endpoint(w if side == 1 else tuple(1-i for i in w))
            if p:
                for j, c in lead.items():
                    for x, sign in xp(j).items():
                        out[p, k, x] -= sign*c*coeff*(-side)**j*factorial(j)
            for j, c in (linear if p else lead).items():
                zero[side, k, j] += c*coeff*(-side)**j
    for (side, k, j), c in list(zero.items()):
        assert zero[-side, k, j] == c
        if side == 1:
            for x, sign in xp(j).items():
                out[0, k, x] -= sign*c*factorial(j)
    return {k: c for k, c in out.items() if c}


def direct(data):
    # Strip v^m at the right of each symbol and integrate 1/(1+partial_L)^(m+1).
    normal = {0: 0, 2: 1, 3: 1, 5: 0}
    reg = {2: {0: -1, -1: -1}, 4: {0: -1}, 5: {0: 1, 1: 1}}
    out = defaultdict(F)
    for w, value in data.items():
        m = 0
        while w and w[-1] == 1:
            w, m = w[:-1], m+1
        if not w:
            continue
        g, i = w[:-1], w[-1]
        k = 0
        while g and g[-1] == 1:
            g, k = g[:-1], k+1
        if 1 in g or 4 in g:
            continue
        key = tuple(normal[i] for i in g)
        for p, sign in reg.get(i, {}).items():
            for d in range(k+1):
                out[p, k-d, key] += value*sign*(-1)**d*comb(m+d, d)/factorial(k-d)
    return {k: c for k, c in out.items() if c}


if __name__ == "__main__":
    for loop, raw in [(2, two_loop()), (3, three_loop())]:
        end = upper(loop)
        lhs, rhs = normalized(end), direct(raw)
        assert all(p != 0 for p, k, w in add((1, lhs), (-1, end)))
        diff = add((1, lhs), (-1, rhs))
        assert not diff, (loop, len(diff), list(diff.items())[:8])
        lengths = sorted({len(w)+k for p, k, w in rhs}, reverse=True)
        print(f"L={loop}  terms={len(rhs)}  lengths={lengths}  residual=0")
