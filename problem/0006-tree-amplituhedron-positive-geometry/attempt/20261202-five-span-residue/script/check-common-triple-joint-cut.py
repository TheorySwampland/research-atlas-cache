"""Exact reached quadrant at adjacent common-triple exterior cuts."""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from sympy import QQ
from sympy.polys.rings import ring


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**i * a * det([r[:i]+r[i+1:] for r in rows[1:]])
               for i,a in enumerate(rows[0]) if a)


ix = list(combinations(range(9),4))
edges = [(i,(i+1)%9) for i in range(9)]
facets = {tuple(sorted(a+b)) for a,b in combinations(edges,2) if not set(a)&set(b)}
outer = {(0,1,2,3),(0,1,2,8)}
middle = (2,3,7,8)
joint = {(0,1,7,8),(1,2,7,8)}
eta = (-56,70,-56,28,-8,1)


def anchor(u,v):
    return [[1,j,h] for j,h in enumerate((0,0,u,2*u+v,4,11))]


def H(E):
    return -det([[eta[i],*E[i]] for i in range(4)])


def at(v,h):
    h0=H(anchor(0,v))
    return anchor((h-h0)/(H(anchor(1,v))-h0),v)


def directions(E):
    q=F(det([E[i] for i in (0,4,5)]),det([E[i] for i in (1,4,5)]))
    Q=[e-q*f for e,f in zip(E[0],E[1])]
    a=b=c=F(1,10**6)
    D=[a*e+b*f+c*g for e,f,g in zip(E[0],E[5],Q)]
    A=-eta[0]*a
    B=A+(-eta[0]+q*eta[1])*c
    T=[D,[(b*e+c*f)/(1+A) for e,f in zip(E[5],Q)],
       [b*e/(1+B) for e in E[5]]]
    return D,T


def shift(E,T):
    return [[a-k*b for a,b in zip(e,T)] for e,k in zip(E,eta)]


def source(E,D,T):
    return [[1,0,0,0], [2,*[10*t for t in T]],
            [3,*[15*t+40*(d-t) for t,d in zip(T,D)]]] + [[0,*e] for e in shift(E,T)]


def score(E,D,T):
    C=source(E,D,T)
    return {I:det([C[i] for i in I]) for I in ix}


def bracket(S,I):
    return sum(p*prod(j-i for i,j in combinations(J+I,2)) for J,p in S.items()
               if not set(J)&set(I))


def check(v,h):
    E=at(v,h)
    D,T=directions(E)
    b=[v-det(shift(E,Z)[1:4]) for Z in T]
    assert all(x>0 for x in b)
    if v:
        caps=[[v*z/bb for z in Z] for Z,bb in zip(T,b)]
        P=[sum(z)/3 for z in zip(*caps)]
        for U in [*caps,P]:
            assert det(shift(E,U)[1:4])==0
            assert H(shift(E,U))==h
            assert (det(shift(E,U)[0:3])>0)==(h>0)
            assert min(score(E,D,U).values())>=0
        if h:
            # Stay below the P2 cap but above the P1 cut.
            cut=[F(999,1000)*x for x in P]
            assert det(shift(E,cut)[0:3])>0
            assert det(shift(E,cut)[1:4])>0
            assert min(score(E,D,cut).values())>=0
    else:
        P=[0,0,0]
        assert min(score(E,D,P).values())>=0
    S=score(E,D,P)
    expected=outer | ({middle} if not v else set()) | (joint if not h else set())
    assert {I for I in facets if not bracket(S,I)}==expected


e=F(1,10**9)
check(0,0)
check(0,e)
check(e,0)
check(e,e)
E=at(e,-e)
D,T=directions(E)
assert all(bracket(score(E,D,[0,0,0]),I)<0 for I in joint)
E=at(-e,e)
D,T=directions(E)
assert bracket(score(E,D,[0,0,0]),middle)<0
print("All four ridge faces reached; two distinct physical brackets share the joint wall.")

# Compare both ridge orders in two generic dual chambers using the eight simplex factors.
R,vv,hh=ring("v,h",QQ)
alpha=H(anchor(1,0))
gamma=H(anchor(0,1))
_,vertices=directions(anchor(0,0))
vertices.append([0,0,0])
E=anchor((hh-gamma*vv)/alpha,vv)
P=[[R(det(shift(E,T)[j:j+3])) for j in range(4)] for T in vertices]
assert all(not ((p[0]+gamma*p[1]/alpha) % hh) for p in P)
expected=QQ(alpha)/ (P[-1][2].get((0,0),0)*P[-1][3].get((0,0),0))
rows=[[int(i==j) for i in range(3)]+[0] for j in range(3)]
rows += [[-1,-1,-1,1]]
rows += [[P[i][j]-P[-1][j] for i in range(3)]+[P[-1][j]] for j in range(4)]


def lex(p,order):
    p=R(p)
    k=min(p,key=lambda k: tuple(k[i] for i in order))
    return [k[i] for i in order],p[k]


def residue(order,xi):
    total=QQ.zero
    for I in combinations(range(8),3):
        G=[rows[i][:3] for i in I]
        A=det(G)
        if not A:
            continue
        power,a=lex(A,order)
        E=[det(G[:i]+[xi]+G[i+1:]) for i in range(3)]
        if any(not q or lex(q,order)[1]*a<=0 for q in E):
            continue
        power=[4*q for q in power]
        co=a**5/abs(a)
        # det(G)^5/|det(G)| from the five remaining affine factors,
        # with the degree-four power in the exponents above.
        for j in range(8):
            if j in I:
                continue
            a=det([rows[i] for i in (*I,j)])
            assert a
            exp,d=lex(a,order)
            power=[p-e for p,e in zip(power,exp)]
            co/=d
        if power[0]==-1:
            assert power[1]>=-1
        else:
            assert power[0]>=-1
        if power==[-1,-1]:
            total+=co
    return total


for ordering in ((0,1),(1,0)):
    for chamber in ([11,151,179],[-127,97,43]):
        assert residue(ordering,chamber)==expected, (ordering,chamber,residue(ordering,chamber),expected)
print("Both orders and two dual chambers match the joint normalized ridge coefficient.")
