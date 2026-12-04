"""Exact inverse, Jacobian, grouped residues and all six real faces."""
from itertools import combinations
from math import comb
import sympy as s

q=s.Rational
x,u,p,L,U,a,b,C=s.symbols("x u p L U a b C")
lam=8+28*p/u
v=-(28+56*u)*x*L/(1+56*L)
h=s.cancel(u*x+v)
m=lam*h*U/(1-28*U/u)
A=28*x+56*h
B=lam*h+28*m/u
assert s.cancel(v+A*L)==s.cancel(m-B*U)==0
assert s.factor(s.diff(v,L)+A/(1+56*L))==0
assert s.factor(s.diff(m,U)-B/(1-28*U/u))==0
assert s.diff(v,U)==0
Q=(a,b,U)
D=s.prod(j*(j-L) for j in Q)
N=a*b+a*U+b*U-L*(a+b+U)+L*L
terms=1/(L*(p+C*L)*s.prod(j-L for j in Q))-1/(p*L*s.prod(Q))
assert s.expand(p*s.prod(Q)-(p+C*L)*s.prod(j-L for j in Q)
                -L*(p*N-C*s.prod(j-L for j in Q)))==0

K=s.Matrix([(-1)**i*comb(8,i) for i in range(9)])
Z=s.eye(8).col_join(-K[:8,0].T)
Diff=s.Matrix([[2,-1,0],[-1,2,-1],[0,-1,2]])
X=q(1,100)
rows=((0,0,0,0),(0,2,2,-1),(2,0,2,-1),(2,2,0,-1),
      (1,2,2,1),(2,1,2,1),(2,2,1,1),(3,3,3,1))
counts=[30,84,84,86,86,86,70,90]
for row,count in zip(rows,counts):
    aa,bb,uu,ll=[q(j,1000) for j in row]
    V=v.subs({x:X,u:1,p:1,L:ll})
    M=m.subs({x:X,u:1,p:1,L:ll,U:uu})
    r=max(0,ll)
    d=(0,*(-Diff.inv()*s.Matrix([48*aa,0,420*bb])),0)
    source=s.Matrix([
        (1,3,2,1,0,0,0,0,0),(0,1,2,3,1,0,0,0,0),
        (*d,1,1,1,0),(*(-X*j for j in d),0,V,V+M,1)
    ])-s.Matrix([0,0,1,-X])*r*K.T
    minors=[source[:,I].det() for I in combinations(range(9),4)]
    assert min(minors)==0 and sum(1 for y in minors if y>0)==count
    assert source.rank()==(source*Z).rank()==4
print("Moving roots, exact density and all six reached facet fixtures verified.")
