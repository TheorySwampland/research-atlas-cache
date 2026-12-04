"""Exact height-six joint angle contour, pole factors and real continuations."""
from itertools import combinations
from math import comb

import sympy as s

Q=s.Rational
z,w,r,xi,tau=s.symbols("z w r xi tau")
al,be=Q(1,40),Q(1,10)
def left(factors,roots):
    return s.cancel(sum(1/(s.diff(factors[i],r)*
               s.prod(f.subs(r,k) for j,f in enumerate(factors) if j!=i))
               for i,k in zip((0,3,5),roots)))
G=left((r,al-r,be-r,z+(84+56*z)*r,w-(36*(1+z)+28*w)*r,1+8*r),
       (0,-z/(84+56*z),-Q(1,8)))
num,den=s.fraction(G)
lines=(w,8*z+7,7*w+3*z,11*z+14,z+1,z+w+1)
assert s.cancel(den/s.prod(lines)).is_constant() and s.gcd(num,den)==1
assert s.Poly(num,z,w).total_degree()==4
ANG=left((r,al-r,be-r,1+56*r,tau-(36+28*tau)*r,1+8*r),(0,-Q(1,56),-Q(1,8)))
assert s.cancel(s.cancel(G.subs({z:1/xi,w:tau/xi},simultaneous=True)/xi**2)
                .subs(xi,0)-ANG)==0

K=s.Matrix([(-1)**i*comb(8,i) for i in range(9)])
Z=s.eye(8).col_join(-K[:8,0].T)
Diff=s.Matrix([[2,-1,0],[-1,2,-1],[0,-1,2]])
def audit(x,v,q,p,a,b,rr):
    d=(0,*(-Diff.inv()*s.Matrix([48*a,0,420*b])),0)
    C=s.Matrix([
        (1,3,2,1,0,0,0,0,0),(0,1,2,3,1,0,0,0,0),
        (*d,1,1,p,0),(*(-x*j for j in d),0,v,q,1)
    ])-s.Matrix([0,0,1,-x])*rr*K.T
    M=[C[:,I].det() for I in combinations(range(9),4)]
    assert min(M)==0 and C.rank()==(C*Z).rank()==4
    return C
g=Q(1,100)
audit(g,-Q(7,8)*g,Q(1,8)*g,1,be,al,al)
assert audit(g,-g,0,1,Q(1,20),be,Q(1,28))[:,6]==s.zeros(4,1)
assert audit(g,g,g/25,-Q(1,25),al,be,Q(1,200))[:,7]==s.zeros(4,1)
print("Seven poles, exact angular overlap and three real continuation facets verified.")
