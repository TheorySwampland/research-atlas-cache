"""Exact linear algebra over a prime field. No floating-point operations."""
from itertools import combinations


def sign(n):
    return 1 - 2 * (n & 1)


def exterior(i, bit, create):
    b = 1 << bit
    if bool(i & b) == create:
        return i, 0
    return i ^ b, sign((i & (b - 1)).bit_count())


def clifford(j, i):
    if j < 4:
        return exterior(i, j // 2, j % 2 == 0)
    if j == 4:
        return i, sign(i.bit_count())
    if j == 5:
        return i ^ 4, sign(i.bit_count())
    if j == 6:
        return i ^ 4, sign((i & 3).bit_count())
    raise ValueError(j)


def spinword(word, i):
    if not word:
        return i, 1
    if len(word) == 1:
        return clifford(word[0], i)
    j, k = word
    m, x = clifford(k, i)
    n, y = clifford(j, m)
    u, a = clifford(j, i)
    v, b = clifford(k, u)
    if a * b:
        if x * y:
            assert n == v
        return v, x * y - a * b
    return n, x * y


def gram(t, u, k, p, root):
    # The two pairs are in the circular basis. k is the sign of the right spinor.
    r, s = (2, -1)[t // 2], (2, -1)[u // 2]
    assert (t ^ u) & 1
    return (7 * r * s + 12 - sign(t) * root * (r + s) * k) % p


def gamma(t, i, state, p, root):
    if i & 1:
        out, v = exterior(state, 4 * (i >> 1) + t, True)
        if v:
            yield out, v
    else:
        dual = 7 - i
        pairing = sign((i & 5).bit_count())
        for u in (1 - (t & 1), 3 - (t & 1)):
            out, v = exterior(state, 4 * (dual >> 1) + u, False)
            v *= pairing * gram(t, u, (1 if dual & 4 else -1), p, root)
            if v % p:
                yield out, v % p


def weight(i):
    return (1 if i & 1 else -1, 1 if i & 2 else -1)


def columns(a, b):
    # a,b are the coordinates obtained from the physical weights (a+b,a-b)/2.
    for i in range(8):
        u, v = weight(i)
        n1, n2 = 4 + a - (u + v) // 2, 4 + b - (u - v) // 2
        if min(n1, n2) < 0:
            continue
        for row1 in combinations((*range(4, 8), *range(12, 16)), n1):
            for row2 in combinations((*range(4), *range(8, 12)), n2):
                state = sum(1 << j for j in row1 + row2)
                for side in range(2):
                    yield i, state, side


def sector(i, state, side):
    q = state.bit_count() - 2 * (state & 0xaaaa).bit_count() + sign(side)
    k = state.bit_count() - 2 * (state & 0x00ff).bit_count() - sign(i >> 2)
    return (q % 4) // 2 + 2 * ((k % 4) // 2)


def matrix(part, p=13):
    root = next(i for i in range(p) if (i * i - 3) % p == 0)
    rows = {}
    n = 0
    for i, state, side in columns(1, 0):
        if sector(i, state, side) != part:
            continue
        # The four types of rows in clifford.md (7), in order.
        for term, words in enumerate((
            [(j,) for j in range(7)],
            [(j,) for j in range(5)],
            combinations(range(6), 2),
            [()],
        )):
            for word in words:
                spin, c = spinword(word, i)
                if not c:
                    continue
                t = term ^ side
                for out, coeff in gamma(t, spin, state, p, root):
                    index = (term, word, out)
                    row = rows.setdefault(index, {})
                    assert n not in row
                    row[n] = (c * coeff) % p
                    assert row[n]
        n += 1
    assert n == 13132
    return n, rows
