"""Exact backward equations for the marked reveal in reveal.md."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import product


def solve(matrix, rhs):
    n = len(matrix)
    rows = [a + b for a, b in zip(matrix, rhs)]
    for i in range(n):
        assert rows[i][i]
        rows[i] = [v / rows[i][i] for v in rows[i]]
        for j in range(n):
            if i != j:
                rows[j] = [v - rows[j][i] * x for v, x in zip(rows[j], rows[i])]
    return [row[n:] for row in rows]


def check(bonds, bias, f):
    n = len(f)
    spins = list(product((-1, 1), repeat=n))
    weights = {}
    for s in spins:
        w = Q(1)
        for j in range(n):
            if s[j] == s[j-1]:
                w *= bonds[j]
            if s[j] == 1:
                w *= bias[j]
        weights[s] = w

    # First n coordinates of the test family are f_i sigma_i, so their
    # marked terminal gradients are endpoint indicators.
    def values(s):
        return [Q(x * v) for x, v in zip(s, f)] + [
            Q(s[0] * s[2] + s[1]), Q(s[1] * s[2] * s[3] - 2*s[0])]

    obs = {s: values(s) for s in spins}
    m = n + 2

    @lru_cache(None)
    def moments(state):
        live = [i for i, s in enumerate(state) if s == 0]
        table = [(obs[s], w) for s, w in weights.items()
                 if all(not x or x == y for x, y in zip(state, s))]
        z = sum(w for _, w in table)
        e = [sum(w * x[i] for x, w in table)/z for i in range(m)]
        c = [[sum(w*x[i]*x[j] for x, w in table)/z-e[i]*e[j]
              for j in range(m)] for i in range(m)]
        a = [sum(c[i][j] for j in live)/f[i] for i in range(n)]
        return live, z, c, a

    state_count = 0

    @lru_cache(None)
    def backward(state):
        nonlocal state_count
        state_count += 1
        live, z, c, a = moments(state)
        lam = {j: c[j][j]/(f[j]*a[j]) for j in live}
        rate = sum(lam.values())
        p = [[c[i][j]/(a[i]*f[i]) for j in live] for i in live]
        assert all(sum(row) == 1 and min(row) >= 0 for row in p)
        r = range(len(live))
        if len(live) == 1:
            i, = live
            pos = obs[state[:i] + (1,) + state[i+1:]]
            neg = obs[state[:i] + (-1,) + state[i+1:]]
            h = [[(x-y)/(2*f[i]) for x, y in zip(pos, neg)]]
            joint = [[x*y for x in h[0] for y in h[0]]]
        else:
            hr = [[Q(0)]*m for _ in live]
            jr = [[Q(0)]*(m*m) for _ in live]
            exits = [Q(0)] * len(live)
            for j, s in product(live, (-1, 1)):
                nxt = state[:j] + (s,) + state[j+1:]
                rest, z1, _, a1 = moments(nxt)
                h1, joint1 = backward(nxt)
                for e, i in enumerate(live):
                    if i == j:
                        continue
                    jump = lam[j] * (z1/z) * (a1[i]/a[i])
                    exits[e] += jump
                    k = rest.index(i)
                    hr[e] = [v+jump*x for v, x in zip(hr[e], h1[k])]
                    jr[e] = [v+jump*x for v, x in zip(jr[e], joint1[k])]
            assert all(x == rate - 1 for x in exits)
            matrix = [[int(i == j)*rate - p[i][j] for j in r] for i in r]
            h = solve(matrix, hr)
            for i in r:
                matrix[i][i] += 1
                pairs = [x*y for x in h[i] for y in h[i]]
                jr[i] = [u+v for u, v in zip(jr[i], pairs)]
            joint = solve(matrix, jr)
        assert h == [[c[i][j]/(a[i]*f[i]) for j in range(m)] for i in live]
        for i, j in product(range(m), repeat=2):
            assert sum(f[k]*a[k]*joint[l][m*i+j]
                       for l, k in enumerate(live)) == c[i][j]
        return h, joint

    backward((0,)*n)
    return state_count


if __name__ == "__main__":
    count = sum(check(*params) for params in (
        ((1, 1, 1, 1), (1, 1, 1, 1), (1, 4, 3, 1)),
        ((1, 3, 4, 2), (1, 1, 1, 1), (2, 1, 5, 3)),
        ((5, 2, 3, 4), (2, Q(3, 7), 1, Q(1, 2)), (3, 2, 1, 5)),
        ((2, 3, 2, 3, 4), (1, 2, 1, 2, 1), (2, 1, 3, 4, 5)),
    ))
    print(f"{count} transient or marked terminal records checked exactly.")
