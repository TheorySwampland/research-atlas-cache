"""Exact reached double pinch with two independent target normals."""
from itertools import combinations
from math import comb
import sympy as s

q=s.Rational
A,y,t=s.symbols("A y t")
T1,T2,T3,P,R,S=(A-48*t,2+120*t,2-420*t,1+28*t,2-8*t,1+t)
m,n=R-P,S-y*R
tn=(2*y-1)/(1+8*y)
u,v=T1.subs(t,tn),T3.subs(t,tn)
yy,AA=q(211,412),q(8,35)
assert tn.subs(y,yy)==q(1,210)
assert s.Matrix([u,v]).jacobian([A,y]).det().subs(y,yy)!=0
assert u.subs({A:AA,y:yy})==v.subs(y,yy)==0
factors=(T1,T2,T3,P,m,n)
left=sum(s.cancel(1/(s.diff(factors[i],t)*s.prod(f.subs(t,r)
                    for j,f in enumerate(factors) if j!=i)))
         for i,r in zip((1,3,5),(-q(1,60),-q(1,28),tn)))
C=s.factor(left.subs(A,AA)/y)
double=s.cancel((y-yy)**2*C).subs(y,yy)
print("Frozen density double-pole coefficient:",double)
assert double==q(7503125,141258240896)

K=s.Matrix([(-1)**i*comb(8,i) for i in range(9)])
Z=s.eye(8).col_join(-K[:8,0].T)
B=s.Matrix([[2,-1,0],[-1,2,-1],[0,-1,2]])
for uu,vv in ((0,0),(q(1,100),0),(0,q(1,100)),(q(1,100),q(1,100))):
    shift=(2-q(vv))/420
    yi=(S/R).subs(t,shift)
    d=B.inv()*s.Matrix([uu+48*shift,2,2])
    h=q(1,100)
    source=s.Matrix([
        (1,0,0,0),(3,1,0,d[0]),(2,2,0,d[1]),(1,3,0,d[2]),(0,1,0,0),
        (0,0,1,0),(0,0,h,1),(0,0,h,2),(0,0,h*yi,1),
    ]).T+s.Matrix([0,0,0,1])*shift*K.T
    assert source.rank()==(source*Z).rank()==4
    minors=[source[:,I].det() for I in combinations(range(9),4)]
    assert min(minors)==0
    assert (source[2:4,7:9].det())==0
print("Independent normal openings and both source/projected ranks verified.")
