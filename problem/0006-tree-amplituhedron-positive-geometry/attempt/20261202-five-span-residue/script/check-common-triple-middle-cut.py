"""Exact positivity and complementary-bracket test at the middle exterior cut."""
from fractions import Fraction as F
from itertools import combinations


def det(rows):
    M = [[F(x) for x in row] for row in rows]
    out = 1
    for j in range(len(M)):
        pivot = next((i for i in range(j, len(M)) if M[i][j]), None)
        if pivot is None:
            return 0
        if j != pivot:
            M[j], M[pivot] = M[pivot], M[j]
            out = -out
        v = M[j][j]
        out *= v
        for i in range(j+1, len(M)):
            q = M[i][j]/v
            if q:
                for k in range(j+1, len(M)):
                    M[i][k] -= q*M[j][k]
    return out


indices = list(combinations(range(9), 4))
edges = [(i, (i+1) % 9) for i in range(9)]
physical = {tuple(sorted(e+f)) for e, f in combinations(edges, 2) if not set(e)&set(f)}
eta = [-56, 70, -56, 28, -8, 1]
a = b = c = F(1, 10**6)
Z = [[i**j for j in range(8)] for i in range(1, 10)]
weights = {I: [(J, det([Z[i] for i in J+I])) for J in indices if not set(J)&set(I)]
           for I in physical}


def anchor(eps):
    return [[1, i, w] for i, w in enumerate([0, 1, 4, 7+eps, 16, 27])]


E0 = anchor(0)
q = F(det([E0[i] for i in (0,4,5)]), det([E0[i] for i in (1,4,5)]))
v = [u-q*w for u,w in zip(E0[0],E0[1])]
D = [a*u+b*w+c*z for u,w,z in zip(E0[0],E0[5],v)]
A, B = -eta[0]*a, -eta[0]*a+(-eta[0]+q*eta[1])*c
verts = [D, [(b*u+c*w)/(1+A) for u,w in zip(E0[5],v)], [b*u/(1+B) for u in E0[5]]]


def lift(eps, T, x=0, y=0):
    E = [[u-k*t for u,t in zip(e,T)] for k,e in zip(eta,anchor(eps))]
    return [[1,0,0,0], [2,*[10*t for t in T]],
            [3,*[15*t+40*(d-t) for t,d in zip(T,D)]]] + [
                [x if j==0 else -y if j==5 else 0,*e] for j,e in enumerate(E)]


def minors_of(C):
    return {I: det([C[i] for i in I]) for I in indices}


def bracket(S, I):
    return sum(S[J]*coeff for J, coeff in weights[I])


apex = [0,0,0]
Bcap = (2,3,7,8)
zeros = {(0,1,2,3), (0,1,2,8), Bcap}
S = minors_of(lift(0, apex))
assert min(S.values()) == 0
assert {I for I in physical if not bracket(S,I)} == zeros, [I for I in physical if not bracket(S,I)]
all_t = [sum(v[i] for v in verts)/3 for i in range(3)]
for eps in [F(0), F(1,10**9), F(-1,10**9)]:
    E = anchor(eps)
    assert all(det([E[i] for i in J]) > 0 for J in combinations(range(6),3) if J!=(1,2,3))
    L = lambda T: det([lift(eps,T)[i][1:] for i in (4,5,6)]) - eps
    assert all(L(T)<0 for T in verts)
    # Physical third coordinate is linear in eps, independent of endpoint openings.
    coef = sum(weights[Bcap][j][1]*(1 if weights[Bcap][j][0][0]==0 else 2)
               for j in range(len(weights[Bcap]))
               if weights[Bcap][j][0] in ((0,4,5,6),(1,4,5,6)))
    assert coef > 0
    for x, y in ((0,0), (F(3,10**7), F(1,10**8))):
        assert bracket(minors_of(lift(eps,apex,x,y)),Bcap) == coef*eps
    if eps > 0:
        for t,positive in [(-eps/(2*L(all_t)),True), (-2*eps/L(all_t),False)]:
            S = minors_of(lift(eps,[t*u for u in all_t]))
            assert all(z>=0 for z in S.values()) == positive
            if not positive:
                assert all({4,5,6}<=set(I) for I in S if S[I]<0)
    else:
        assert all({4,5,6}<=set(I) for I,z in minors_of(lift(eps,all_t)).items() if z<0)
        assert any(z<0 for z in minors_of(lift(eps,all_t)).values())
print("Middle cut leaves the apex; physical 3489 is linear across the cut.")
