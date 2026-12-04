"""Exact strict common-triple test and two actual source fixtures."""
from itertools import combinations
from math import comb

import sympy as s

K=s.Matrix([(-1)**i*comb(8,i) for i in range(9)])
Z=s.eye(8).col_join(-K[:8,0].T)
det=lambda a,b,c:s.Matrix.hstack(a,b,c).det()
for points in ((0,1,2,3,4,5),(-7,-2,0,6,19,35)):
    E=[s.Matrix([1,t,t*t]) for t in points]
    l,r=E[0],E[-1]
    v=l-det(l,E[4],r)/det(E[1],E[4],r)*E[1]
    for z in (l,r,v):
        assert all(det(z,a,b)>=0 for a,b in combinations(E,2))
    D=s.Matrix([[det(z,E[i],E[j]) for z in (l,r,v)]
                for i,j in ((0,1),(0,5),(4,5))])
    assert D.det()!=0
    assert all(sum(1 for a in D.row(i) if a>0)==1 for i in range(3))
    ep=s.Rational(1,1000000)
    d1=r+ep*(l+v)
    d2=l+ep*(r+v)
    cols=[s.Matrix([1,0,0,0]),s.Matrix([1]).col_join(d1),
          s.Matrix([1]).col_join(d1+d2)]+[s.Matrix([0]).col_join(z) for z in E]
    C=s.Matrix.hstack(*cols)
    assert C.rank()==(C*Z).rank()==4
    for I in combinations(range(9),4):
        m=C[:,I].det()
        assert m>0 if min(I)<3 else m==0
print("Three-pair cone, all mixed minors, and projected rank verified in two frames.")
