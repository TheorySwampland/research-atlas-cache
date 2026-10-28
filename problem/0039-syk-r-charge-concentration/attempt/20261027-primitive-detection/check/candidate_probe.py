"""Exploratory exact symmetric-function probe, not an all-parameter proof.

This constructs the stable operator in the power-sum basis, not a physical
exterior-algebra instance. Small-n outputs only informed route selection.
"""
from functools import lru_cache
from collections import Counter, defaultdict
from itertools import product
from math import factorial, comb
import sympy as s

@lru_cache(None)
def part(n, cap=None):
    if n == 0:
        return ((),)
    if cap is None:
        cap = n
    return tuple((a,) + b for a in range(min(n, cap), 0, -1)
                 for b in part(n-a, a))

def z(l):
    c = Counter(l)
    out = 1
    for k, m in c.items():
        out *= k**m * factorial(m)
    return out

@lru_cache(None)
def D(l):
    c = Counter(l)
    keys = list(c)
    out = defaultdict(dict)
    for counts in product(*(range(c[k]+1) for k in keys)):
        deg = sum(k*m for k, m in zip(keys, counts))
        coeff = 1
        rem = []
        for k, m in zip(keys, counts):
            coeff *= comb(c[k], m)
            rem.extend([k] * (c[k]-m))
        rem = tuple(sorted(rem, reverse=True))
        out[deg][rem] = out[deg].get(rem, 0) + coeff
    return dict(out)

def mat(n, d):
    if n < 1 or d < 0:
        raise ValueError('Require n >= 1 and d >= 0')
    basis = part(d)
    idx = {l: i for i, l in enumerate(basis)}
    A = s.zeros(len(basis))
    for col, l in enumerate(basis):
        for r, terms in D(l).items():
            if r > n:
                continue
            for nu in part(r):
                c = s.Rational((-1)**(r-len(nu))*2**len(nu),
                               z(nu)*comb(2*n, r))
                for rem, cc in terms.items():
                    mu = tuple(sorted(nu+rem, reverse=True))
                    A[idx[mu], col] += cc*c
    return basis, A

if __name__ == '__main__':
    for n in range(1, 10):
        d = n+1
        basis, A = mat(n, d)
        e = s.Matrix([s.Rational((-1)**(d-len(l)), z(l)) for l in basis])
        F = A.inv()*e
        gamma = s.factor(sum(F))  # p_j=1 for all j: evaluation at one variable 1.
        print(n, gamma, flush=True)
