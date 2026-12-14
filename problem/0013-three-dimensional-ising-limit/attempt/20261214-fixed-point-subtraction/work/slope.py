"""用整数核对 slope.md 的两个多项式在 30 个盒上的符号。"""

from collections import Counter
from functools import cache
from itertools import product
from math import comb

UNIT = 10**6
# H 的分子，键为 z,u 的幂，值依次是 v 的 0,1,2 次系数。
TABLE = {
    (0, 0): (0, 1105716, -62127),
    (0, 1): (196068, -215638, -15442),
    (0, 2): (-78348, 0, 4335),
    (0, 3): (0, 1121, -378),
    (1, 0): (12, -406842, 0),
    (1, 1): (-863669, -370111, 43234),
    (1, 2): (0, 84927, 0),
    (1, 3): (15851, -2417, 0),
    (2, 0): (0, 136902, 0),
    (2, 1): (0, 167900, -12955),
    (2, 2): (145461, -20858, 0),
    (2, 3): (-22377, 0, 0),
    (3, 0): (10, -23283, 1333),
    (3, 1): (0, -17327, 0),
    (3, 2): (-13207, 0, 0),
}
DEGREE = (4, 10, 3)


def target():
    # G=H_v 与 F=2v-u-LH，公用正分母 UNIT。
    g = Counter()
    f = Counter({(0, 0, 1): 2 * UNIT, (0, 1, 0): -UNIT})
    for (i, j), row in TABLE.items():
        for k, h in enumerate(row):
            f[i, j, k] -= (-3 * i + 2 * j + k) * h
            f[i + 1, j, k] -= (i - j) * h
            f[i, j + 1, k] -= (i + k) * h
            f[i, j, k + 1] += j * h
            if k:
                f[i, j + 1, k - 1] += k * h
                f[i + 1, j + 1, k - 1] += k * h
                g[i, j, k - 1] += k * h
    return g, f


def substitute(poly, power):
    # v = (u + t (6 + 4u - u^2))/(1 + u)，清分母 (1 + u)^power。
    out = Counter()
    for (i, j, k), val in poly.items():
        if not val:
            continue
        assert 0 <= k <= power
        terms = Counter({(i, j, 0): val})
        for m in range(power):
            nxt = Counter()
            for (a, b, c), x in terms.items():
                nxt[a, b + 1, c] += x
                if m < k:
                    nxt[a, b, c + 1] += 6 * x
                    nxt[a, b + 1, c + 1] += 4 * x
                    nxt[a, b + 2, c + 1] -= x
                else:
                    nxt[a, b, c] += x
            terms = nxt
        out.update(terms)
    return {key: val for key, val in out.items() if val}


@cache
def column(n, e, a, b):
    # 区间 [a/4, b/4]，输出 (a+bX)^e [4(1+X)]^(n-e) 的各项系数。
    assert 0 <= e <= n
    row = [0] * (n + 1)
    for r in range(e + 1):
        for s in range(n - e + 1):
            row[r + s] += (comb(e, r) * a ** (e - r) * b**r
                           * 4 ** (n - e) * comb(n - e, s))
    return row


def transform(poly, axis, a, b):
    out = Counter()
    for key, val in poly.items():
        if val:
            for h, weight in enumerate(column(DEGREE[axis], key[axis], a, b)):
                out[key[:axis] + (h,) + key[axis + 1:]] += weight * val
    return out


def verify(poly):
    number = zeros = 0
    grid = ((0, 4, 8, 12), (0, 4, 8, 12, 16, 21), (0, 2, 4))
    for box in product(*(zip(g, g[1:]) for g in grid)):
        out = poly
        for axis, (a, b) in enumerate(box):
            out = transform(out, axis, a, b)
        for key in product(*(range(n + 1) for n in DEGREE)):
            if out[key] < 0:
                raise ArithmeticError((box, key, out[key]))
            number += 1
            zeros += out[key] == 0
    return number, zeros


if __name__ == "__main__":
    g, f = target()
    for name, poly in [("G", substitute(g, 1)), ("F", substitute(f, 3))]:
        count, zeros = verify(poly)
        print(f"{name}  检查 {count} 项，负项 0，零项 {zeros}")
