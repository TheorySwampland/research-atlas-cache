"""用精确整数校验 six.md 的六站基底系数。

uv run --no-project --with numpy python -B six.py
"""
from collections import defaultdict
from itertools import combinations, permutations, product
from math import comb, prod

import numpy as np


S = [(1,) + s for s in product((-1, 1), repeat=3)]
E = list(combinations(S, 5))
EDGES = list(combinations(range(4), 2))
PERMS = list(permutations(range(4)))


def inversion_sign(p):
    return (-1) ** sum(i > j for i, j in combinations(p, 2))


def det4(rows):
    """4 阶行列式，Python 整数。"""
    return sum(inversion_sign(p) * prod(row[j] for row, j in zip(rows, p))
               for p in PERMS)


def unshifted(rows):
    """以 q_i=exp(2a_i) 表示最右列的 5 阶行列式。"""
    c = tuple((-1) ** i * det4(rows[:i] + rows[i + 1:]) for i in range(5))
    terms = defaultdict(int)
    for signs in product((-1, 1), repeat=5):
        coefficient = sum(s * z for s, z in zip(signs, c))
        index = tuple(sum(s == row[k] for s, row in zip(signs, rows))
                      for k in range(4))
        terms[index] += coefficient
    return terms


def shifted(terms):
    """作 q_i=1+x_i 的逐项二项式变换。"""
    out = defaultdict(int)
    for exps, d in terms.items():
        if not d:
            continue
        for p in product(*(range(m + 1) for m in exps)):
            out[p] += d * prod(comb(m, k) for m, k in zip(exps, p))
    return {p: x for p, x in out.items() if x}


def internal(rows):
    exps = tuple(sum(s[i] == s[j] for s in rows) for i, j in EDGES)
    return shifted({exps: 1})


def row_table(function):
    columns = [function(e) for e in E]
    indices = sorted(set().union(*(t.keys() for t in columns)))
    table = [[t.get(k, 0) for t in columns] for k in indices]
    return indices, table


def permuted(p, x):
    return tuple(x[EDGES.index(tuple(sorted((p[i], p[j]))))]
                 for i, j in EDGES)


def check():
    a, d = row_table(lambda rows: shifted(unshifted(rows)))
    b, w = row_table(internal)
    reps = [i for i, x in enumerate(b) if all(x <= permuted(p, x) for p in PERMS)]
    # 先在 Python 整数上界定全部乘积、全部部分和，再转有号 64 位。
    dm = max(abs(x) for row in d for x in row)
    wm = max(x for row in w for x in row)
    bound = len(E) * dm ** 2 * wm
    if bound >= 2 ** 63:
        raise ArithmeticError(bound)
    print('rows', len(E), len(a), len(b), len(reps))
    print('bound', dm, wm, bound, flush=True)
    d = np.array(d, dtype=np.int64)
    w = np.array(w, dtype=np.int64)
    zeros = 0
    maximum = 0
    for k in reps:
        gram = (d * w[k]) @ d.T
        if gram.min() < 0:
            p, q = np.unravel_index(gram.argmin(), gram.shape)
            raise ValueError((a[p], a[q], b[k], gram[p, q]))
        zeros += int(np.count_nonzero(gram == 0))
        maximum = max(maximum, int(gram.max()))
    print('checked', len(a) ** 2 * len(reps), 'zero', zeros, 'max', maximum)


if __name__ == '__main__':
    check()
