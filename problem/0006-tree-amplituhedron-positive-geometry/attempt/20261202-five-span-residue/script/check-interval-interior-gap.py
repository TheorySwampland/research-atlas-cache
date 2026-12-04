"""Source and base check for either collapsing interior quotient gap."""
from itertools import combinations
from math import comb
import sympy as s

q=s.Rational
rho=q(3,2)
g=s.symbols("g", positive=True)
z,K,A,B,p,r=s.symbols("z K A B p r")
lo=A/(K-g*p)
hi=B/(K-g*r)
assert s.cancel((hi-lo).subs(g,0)-(B-A)/K)==0
# With dlog masses kept first (three forms), coordinate signs follow the x pullbacks.
x2,x3,x4=s.symbols("x2 x3 x4")
assert s.Matrix([x2,x2+g,x4]).jacobian([g,x2,x4]).det()==-1
assert s.Matrix([x2,x3,x3+g]).jacobian([g,x2,x3]).det()==1
k=s.Matrix([(-1)**j*comb(8,j) for j in range(9)])
Z=s.eye(8).col_join(-k[:8,0].T)
for i in (2,3):
    # x2/x3 tied or x3/x4 tied; y=x(x-1) gives strict retained convexity.
    xs=[0,q(1,4),q(1,2),q(3,4),1]
    xs[i]=xs[i-1]
    m=[1,2,3,4,1]
    y=[x*(x-1) for x in xs]
    inside=[(M*(1-x),M*x,M*rho*Y,-M*Y) for x,Y,M in zip(xs,y,m)]
    C=inside+[(0,0,1,0),(0,0,2,1),(0,0,1,2),(0,0,0,1)]
    assert s.Matrix(C[i])*m[i-1]==s.Matrix(C[i-1])*m[i]
    assert s.Matrix(inside).rank()==3 and s.Matrix(C).rank()==4
    assert (s.Matrix(C).T*Z).rank()==4
    for I in combinations(range(9),4):
        M=s.Matrix([C[j] for j in I]).det()
        n=sum(j<5 for j in I)
        strict=n in (2,3) and not ({i-1,i}<=set(I))
        assert (M>0 if strict else M==0), (i,I,M)
print("Both interior fusions: exact retained convexity, 126 minors, width and base signs verified.")
