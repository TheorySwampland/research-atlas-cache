"""Exact angular direction residues and joint opening of height six."""
from itertools import combinations
from math import comb

import sympy as s

Q=s.Rational
r,t=s.symbols("r t")
F=(r,Q(1,20)-r,Q(1,10)-r,1+56*r,1+8*r,t-(36+28*t)*r)
form=s.cancel(sum(1/(s.diff(F[i],r)*s.prod(f.subs(r,z)
           for j,f in enumerate(F) if j!=i)) for i,z in zip((0,3,4),(0,-Q(1,56),-Q(1,8)))))
res=[s.residue(form,t,z) for z in (0,-Q(3,7),-1)]
res.append(s.residue(-form.subs(t,1/t)/t**2,t,0))
assert res==[200,-Q(548800,5643),Q(1600,1701),-Q(36861800,355509)]
assert sum(res)==0
K=s.Matrix([(-1)**i*comb(8,i) for i in range(9)])
Z=s.eye(8).col_join(-K[:8,0].T)

def source(x,v,q,r,p=1,al=Q(1,20)):
    coeff=-s.Matrix([[2,-1,0],[-1,2,-1],[0,-1,2]]).inv()*s.Matrix([48*al,0,42])
    inside=(0,*coeff,0)
    C=s.Matrix([
        (1,3,2,1,0,0,0,0,0),(0,1,2,3,1,0,0,0,0),
        (*inside,1,1,p,0),(*( -x*z for z in inside),0,v,q,1),
    ])-s.Matrix([0,0,1,-x])*r*K.T
    minors=[C[:,I].det() for I in combinations(range(9),4)]
    assert min(minors)==0 and C.rank()==(C*Z).rank()==4
    return sum(1 for d in minors if d>0)

g=Q(1,100)
assert [source(0,v,q,r) for v,q,r in ((0,0,0),(0,2*g,0),(g,g,0),
                 (g,2*g,0),(g,2*g,g),(0,0,g))]==[39,68,77,87,90,40]
assert source(0,g,0,g/2,p=-4*g)==50
assert source(0,g,g,g/2,p=-4*g)==90
u,p,x,v,m=s.symbols("u p x v m")
lam=8+28*p/u
h=u*x+v
A,B=28*x+56*h,lam*h+28*m/u
assert s.cancel(A*m+B*v-h*((56+28/u)*m+lam*v))==0
d,b=Q(7,8),Q(7,3)
for x,v,m in ((0,g,g),(g,g,0),(g,-d*g,g),(g,-b*g/5,g/5)):
    h=x+v
    A=28*x+56*h
    B=36*h+28*m
    r=max(0,-v/A) if A else 0
    assert 0<=r<=Q(1,40) and m-B*r>=0 and v+A*r>=0
    assert source(x,v,m+v,r,al=Q(1,40))>0
print("Four angular residues and four exact joint-opening facets verified.")
