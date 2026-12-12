"""Exact saturation check using independent lowering and moment formulas."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from math import factorial, comb


def clean(d):
    return {w: v for w, v in d.items() if v}


def sign(v):
    return (-1) ** sum(a > b for i, a in enumerate(v) for b in v[i + 1 :])


def direct(n, labels):
    # An active exponent >=0 records c_i^j. -1 denotes a fixed leg.
    state = {(p, ()): sign(p) for p in permutations(range(n))}
    for step in range(n * n):
        out = defaultdict(int)
        for (p, w), c in state.items():
            need = n - w.count(-1)
            if n * n - step > need:
                for j, x in enumerate(p):
                    if x > 0:
                        out[p[:j] + (x - 1,) + p[j + 1 :], w + (0,)] += c
                    elif x < 0:
                        out[p, w + (0,)] += labels[j] * c
            if need:
                for j, x in enumerate(p):
                    if x == 0:
                        out[p[:j] + (-1,) + p[j + 1 :], w + (-1,)] -= c
        state = clean(out)
    return {w: c for (p, w), c in state.items() if max(p) < 0}


def expression(n, labels):
    from math import prod

    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    pref = Q(
        (-1) ** (n + len(pairs)) * prod(labels[j] - labels[i] for i, j in pairs),
        prod(factorial(i) ** 2 for i in range(n)),
    )
    poly = {(0,) * n: pref}
    for i, j in pairs * 2:
        out = defaultdict(Q)
        for p, c in poly.items():
            for k in range(i + 1, j + 1):
                out[p[:k] + (p[k] + 1,) + p[k + 1 :]] += c
        poly = clean(out)
    return {
        sum(((0,) * m + (-1,) for m in p), ()): c * prod(factorial(k) for k in p)
        for p, c in poly.items()
    }


def composition(total, n):
    if n == 1:
        yield (total,)
    else:
        for i in range(1, total - n + 2):
            for end in composition(total - i, n - 1):
                yield (i,) + end


def verify(n, limit):
    from math import prod

    labels = tuple(i * (i + 1) + 3 for i in range(n))
    paths = direct(n, labels)
    assert paths == expression(n, labels)
    vand = prod(labels[j] - labels[i] for j in range(n) for i in range(j))
    for N in range(n, limit + 1):
        val = det = Q(0)
        for m in composition(N, n):
            for w, c in paths.items():
                t = N
                j = k = 0
                f = Q(c, vand)
                for letter in w:
                    f /= t
                    if letter:
                        t -= m[j]
                        j += 1
                val += f
            for p in permutations(range(n)):
                det += sign(p) * prod(
                    Q(comb(i + j, i), m[i] ** (i + j + 1)) for i, j in enumerate(p)
                )
        assert val == (-1) ** (n * (n + 1) // 2) * det
        if N == n:
            assert det == 1
    print(n, len(paths), limit, "verified", flush=True)


if __name__ == "__main__":
    for n in range(1, 5):
        verify(n, 8)
