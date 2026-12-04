"""Exact simplex lift in the signed common-triple chart."""
from itertools import combinations
from math import comb

import sympy as s

det=lambda *t:s.Matrix.hstack(*t).det()
K=s.Matrix([(-1)**j*comb(8,j) for j in range(9)])
Z=s.eye(8).col_join(-K[:8,0].T)
E=[s.Matrix([1,j,j*j]) for j in range(6)]
f,g=E[0],E[-1]
sigma=det(f,E[4],g)/det(E[1],E[4],g)
v=f-sigma*E[1]
basis=s.Matrix.hstack(f,g,v)
di=s.Matrix([s.Rational(j,1000000) for j in (1,2,3)])
D=basis*di
y1,y2,y3=s.symbols("y1 y2 y3")
T=basis*s.diag(*di)*s.Matrix([y1,y1+y2+y3,y1+y2])
S=[det(T,D,j) for j in E]
eta=K[3:,0]
correction=lambda l,m:s.cancel((eta[m]*S[l]-eta[l]*S[m])/det(D,E[l],E[m]))
a=-eta[0]*di[0]
b=eta[1]*sigma*di[2]-eta[0]*(di[0]+di[2])
assert s.expand(correction(0,1)-a*y2-b*y3)==0
assert s.expand(correction(0,5)-a*y2-eta[5]*di[1]*y3)==0
assert all(c>=0 for c in s.Poly(
    s.expand(y2+y3+correction(0,1)-correction(4,5)),y2,y3).coeffs())
C0=s.Matrix.hstack(s.Matrix([1,0,0,0]),s.Matrix([1,0,0,0]),
         s.Matrix([1]).col_join(36*D),*(s.Matrix([0]).col_join(e) for e in E))
C=C0-s.Matrix([0]).col_join(T)*K.T
def audit(data,positive):
    mat=C.subs(dict(zip((y1,y2,y3),data)))
    M=[mat[:,I].det() for I in combinations(range(9),4)]
    if positive:
        assert min(M)==0 and mat.rank()==(mat*Z).rank()==4
    else:
        assert min(M)<0
for z in ((0,0,0),(1,0,0),(0,1/(1+a),0),(0,0,1/(1+b)),
          (s.Rational(1,4),1/(4*(1+a)),1/(4*(1+b)))):
    audit(z,True)
audit((0,0,s.Rational(101,100)/(1+b)),False)
for labels,test in zip(("1289","1239","1234","2345"),(y1,y2,y3,1-y1-(1+a)*y2-(1+b)*y3)):
    minor=C[:,[int(i)-1 for i in labels]].det()
    unit=s.cancel(minor/test)
    assert unit.is_constant() and unit>0, (labels,unit)
print("Four vertices, strict interior, upper-wall exclusion and slope units verified.")
