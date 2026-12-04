"""Exact anchor chart and strict opening of the common-triple fusion."""
from itertools import combinations
from math import comb
import sympy as s

det=lambda *x:s.Matrix.hstack(*x).det()
eta,nu=s.symbols("eta nu")
t,d,l,m=[s.Matrix(s.symbols(k+"0:3")) for k in "tdlm"]
assert s.expand(det(d-t,l-eta*t,m-nu*t)-det(d-t,l,m)
                -eta*det(t,d,m)+nu*det(t,d,l))==0
K=s.Matrix([(-1)**i*comb(8,i) for i in range(9)])
Z=s.eye(8).col_join(-K[:8,0].T)
E=[s.Matrix([1,j,j*j]) for j in range(6)]
f,g=E[0],E[-1]
v=f-det(f,E[4],g)/det(E[1],E[4],g)*E[1]
D0=f+g+v
X=D0/2+(g-f)/10
assert all(det(X,D0,e)>0 for e in E)
for eps in (s.Rational(0),s.Rational(1,1000000)):
    D,T=eps*D0,eps*X
    C=s.Matrix.hstack(s.Matrix([1,0,0,0]),s.Matrix([1,0,0,0]),
        s.Matrix([1]).col_join(36*D),*(s.Matrix([0]).col_join(e) for e in E))
    C-=s.Matrix([0]).col_join(T)*K.T
    assert C.rank()==(C*Z).rank()==4
    for I in combinations(range(9),4):
        M=C[:,I].det()
        n=sum(i<3 for i in I)
        assert M>0 if n==1 or n>=2 and eps>0 else M==0
print("Exact signed pair identity, fused apex and strict scaled fiber opening verified.")
