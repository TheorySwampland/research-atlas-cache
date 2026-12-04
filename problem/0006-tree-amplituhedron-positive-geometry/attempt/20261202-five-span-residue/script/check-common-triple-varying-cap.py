"""Exact reached-face and five-column rank replay for three first-cap anchors."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def det(rows):
    if len(rows) > 5:
        M = [[F(x) for x in row] for row in rows]
        out = 1
        for j in range(len(M)):
            pivot = next((i for i in range(j,len(M)) if M[i][j]), None)
            if pivot is None:
                return 0
            if j != pivot:
                M[j], M[pivot] = M[pivot], M[j]
                out = -out
            v = M[j][j]
            out *= v
            for i in range(j+1,len(M)):
                q = M[i][j]/v
                if q:
                    for l in range(j+1,len(M)):
                        M[i][l] -= q*M[j][l]
        return out
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**i * a * det([row[:i] + row[i+1:] for row in rows[1:]])
               for i, a in enumerate(rows[0]) if a)


minors = list(combinations(range(9), 4))
edges = [(i, (i+1) % 9) for i in range(9)]
physical = {tuple(sorted(e+f)) for e, f in combinations(edges, 2) if not set(e)&set(f)}
outer_x, outer_y, cap = (0, 1, 2, 8), (0, 1, 2, 3), (0, 6, 7, 8)
capsource = (1, 2, 3, 4)
C5 = (1, 2, 3, 4, 5)


def test(nodes, heights, masses, sizes, kernel_multiplier):
    k = [(-1)**i * comb(8, i) * kernel_multiplier(i) for i in range(9)]
    Z = [[F(i**j, kernel_multiplier(i-1)) for j in range(8)] for i in range(1, 10)]
    assert all(sum(k[i]*Z[i][j] for i in range(9)) == 0 for j in range(8))
    a, b, c = [F(t, 10**6) for t in sizes]
    p, q, r = masses
    eta = k[3:]
    A1, A2 = F(k[0], p) - F(k[1], q), F(k[2], r) - F(k[1], q)
    assert A1 > 0 and A2 > 0

    def anchor(eps):
        return [[1, t, eps if j == 2 else heights[j]] for j, t in enumerate(nodes)]

    E = anchor(0)
    ratio = F(det([E[i] for i in (0, 4, 5)]), det([E[i] for i in (1, 4, 5)]))
    K = [u-ratio*v for u, v in zip(E[0], E[1])]
    D = [a*u+b*v+c*h for u, v, h in zip(E[0], E[5], K)]
    A, B = -eta[0]*a, -eta[0]*a + (-eta[0]+ratio*eta[1])*c
    bary = [(d + (b*e+c*v)/(1+A) + b*e/(1+B))/3
            for d, e, v in zip(D, E[5], K)]

    def cols(eps, x, y, t):
        T = [t*v for v in bary]
        return [[p, 0, 0, 0],
                [q, *[q*A1*u for u in T]],
                [r, *[r*(A1*u+A2*(v-u)) for u, v in zip(T,D)]]] + [
            [x if j == 0 else -y if j == 5 else 0, *[u-(eta[j]-F(k[0],p)*(x if j == 0 else -y if j == 5 else 0))*v for u, v in zip(e,T)]]
            for j, e in enumerate(anchor(eps))]

    def augmented(C):
        return -det([C[i]+[k[i]] for i in C5])

    powers = {I: [(J, det([Z[i] for i in J+I])) for J in minors if not set(I)&set(J)]
              for I in physical}
    assert all(v > 0 for i in (outer_x, outer_y, cap) for _, v in powers[i])

    for X, Y, W in product((0, 1), repeat=3):
        x, y, w = X*F(1, 10**8), Y*F(3, 10**9), W*F(1, 10**7)
        f0, f1 = [augmented(cols(e, x, y, 0)) for e in (0, 1)]
        eps = (w-f0)/(f1-f0)
        assert eps < 0
        g0, g1 = [det([cols(eps, x, y, t)[i] for i in capsource]) for t in (0, 1)]
        C = cols(eps, x, y, -g0/(g1-g0))
        S = {I: det([C[i] for i in I]) for I in minors}
        assert S[capsource] == S[(4, 5, 6, 7)] == 0
        assert augmented(C) == w
        assert all(v >= 0 for v in S.values()), (X, Y, W, [I for I in S if S[I]<0])
        zero = {I for I, terms in powers.items() if not sum(S[J]*coeff for J, coeff in terms)}
        assert zero == {i for flag, i in zip((X, Y, W),(outer_x, outer_y, cap)) if not flag}
        if X and Y and W:
            assert sum(v > 0 for v in S.values()) == 124


test((0,1,2,3,4,5),(0,0,0,2,5,9),(1,2,3),(1,1,1),lambda _: 1)
test((0,1,3,5,7,10),(0,0,0,3,9,21),(2,3,5),(3,5,2),lambda i: 1+i%3)
test((-3,-1,0,3,5,8),(0,0,0,5,12,25),(1,4,6),(7,4,3),lambda _: 1)
print("All 126 minors and all physical bracket zeros checked on 24 normal faces.")
