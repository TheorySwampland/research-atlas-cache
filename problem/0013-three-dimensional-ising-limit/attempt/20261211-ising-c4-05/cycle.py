"""Finite tests of joint replica-twist inequalities on a spanning tree with chords.

Run with uv run --no-project python -B cycle.py
"""
from fractions import Fraction


def walsh(x):
    y = x.copy()
    n = len(y)
    s = 1
    while s < n:
        for i in range(0, n, s * 2):
            for j in range(s):
                k = i + j
                y[k], y[k + s] = y[k] + y[k + s], y[k] - y[k + s]
        s *= 2
    return y


def weights(n, edges):
    # First n-1 edges are a rooted tree, with edge i from a parent to i+1.
    masks = [0]
    for i in range(n-1):
        x, y, _ = edges[i]
        assert x < y == i + 1
        masks.append(masks[x] | (1 << i))
    loops = [masks[x] ^ masks[y] | (1 << i)
             for i, (x, y, w) in enumerate(edges) if i >= n - 1]
    k = len(loops)
    a, b = [0] * (1 << k), [0] * (1 << k)
    for q in range(1 << n):
        # q_i = 1 marks the minus domain, w = exp(2 J)
        active, neg, wp = 0, 0, 1
        for i, (x, y, w) in enumerate(edges):
            if (q >> x & 1) == (q >> y & 1):
                active |= 1 << i
                if q >> x & 1:
                    neg |= 1 << i
                wp *= w*w + 1
            else:
                wp *= 2*w
        terms = [(0, 0)]
        for j, loop in enumerate(loops):
            if active & (1 << (n - 1 + j)):
                terms += [(s | (1 << j), m ^ loop) for s, m in terms]
        for s, m in terms:
            if m & ~active:
                continue
            mass = wp
            while m:
                i = (m & -m).bit_length() - 1
                w = edges[i][2]
                mass = mass // (w*w + 1) * (w*w - 1)
                m ^= 1 << i
            index = s & (neg >> (n-1))
            a[index] += mass
            b[index] += (-1 if q & 1 else 1) * mass
    return walsh(a), walsh(b)


def rose():
    n = 7
    e = [(0, 1), (1, 2), (0, 3), (3, 4), (0, 5), (5, 6),
         (0, 2), (0, 4), (0, 6)]
    a, b = weights(n, [(i, j, 2) for i, j in e])
    h = [Fraction(v, u) for u, v in zip(a, b)]
    f = walsh(h)[7]/8
    assert f == Fraction(127526157, 1324145470504)
    print(h[1], h[3], h[7], f)


def test(n, edges):
    a, b = weights(n, edges)
    h = [Fraction(v, u) for u, v in zip(a, b)]
    f = walsh(h)
    size = len(h)
    dn = max(f[1:])
    tri = max((float(h[i^j])-float(h[i])-float(h[j]), i, j)
              for i in range(1, size) for j in range(1, i))
    tanh = max((float(h[i^j])*(1+float(h[i])*float(h[j]))-float(h[i])-float(h[j]), i, j)
               for i in range(1, size) for j in range(1, i))
    return float(dn)/size, tri, tanh


def run():
    import random
    rng = random.Random(5)
    best = [-1, -1, -1]
    for k in range(500):
        n = rng.randrange(4, 10)
        tree = [(rng.randrange(i), i) for i in range(1, n)]
        rest = [(i, j) for i in range(n) for j in range(i+1, n) if (i, j) not in tree]
        extra = rng.sample(rest, rng.randint(2, min(6, len(rest))))
        edges = [(x, y, rng.choice((2, 3, 5, 15, 90))) for x, y in tree + extra]
        dn, tri, th = test(n, edges)
        vals = (dn, tri[0], th[0])
        for i, x in enumerate(vals):
            if x > max(1e-9, best[i]):
                print(i, dn, tri, th, n, edges)
            best[i] = max(best[i], x)
    print(best)


if __name__ == "__main__":
    import sys
    if "--search" in sys.argv:
        run()
    else:
        rose()
