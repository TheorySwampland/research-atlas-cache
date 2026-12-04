"""Exact directional cone, all-minor edge audit, and radial pole audit."""
from itertools import combinations
from math import comb
import sympy as s

q=s.Rational
t,x,y,u,v=s.symbols("t x y u v")
T1,T2,T3,P,R,S=(2-48*t,2+120*t,2-420*t,1+28*t,2-8*t,1+t)
m,n=R-x*P,x*S-y*R
assert s.expand(S-q(27,64)*R-q(5,32)*P)==0
L,U=-q(1,60),q(1,210)
assert (R/P).subs(t,L)==4 and (S/R).subs(t,U)==q(211,412)

def left(factors, indices, roots):
    return sum(s.cancel(1/(s.diff(factors[i],t) *
                    s.prod(f.subs(t,r) for j,f in enumerate(factors) if j!=i)))
               for i,r in zip(indices,roots))

A=s.cancel(left((T1,T2,T3,P,m,n),(1,3,5),(L,-q(1,28),(2*y-x)/(x+8*y)))/y)
num,den=s.fraction(A)
lines=(x,y,x-4,5*x-8*y,211*x-412*y,27*x-64*y+10)
assert s.cancel(den/s.prod(lines)).is_constant()
assert s.Poly(num,x,y).total_degree()==4
assert s.gcd(num,den)==1
other=s.cancel(-A.subs({x:1/u,y:v/u},simultaneous=True)/u**3)
assert s.fraction(s.cancel(u*other).subs(u,0))[0] != 0
angular=left((T1,T2,T3,P,m,S),(1,3,5),(L,-q(1,28),-1))
assert s.cancel(s.cancel(x*y*A).subs(y,0)-angular)==0

K=s.Matrix([(-1)**i*comb(8,i) for i in range(9)])
Z=s.eye(8).col_join(-K[:8,0].T)
assert K.T*Z==s.zeros(1,8)
g=q(1,100)
def test(h7,h8,h9,shift,P0=1,R0=2,T10=2):
    # Fixed quotient points with the three inside differences computed before lift.
    B=s.Matrix([[2,-1,0],[-1,2,-1],[0,-1,2]])
    d=B.inv()*s.Matrix([T10,2,2])
    C=s.Matrix([
       (1,0,0,0),(3,1,0,d[0]),(2,2,0,d[1]),(1,3,0,d[2]),(0,1,0,0),
       (0,0,1,0),(0,0,h7,P0),(0,0,h8,R0),(0,0,h9,1)
    ]).T+s.Matrix([0,0,0,1])*shift*K.T
    minors=[C[:,I].det() for I in combinations(range(9),4)]
    assert min(minors)==0 and C.rank()==(C*Z).rank()==4
    return sum(1 for M in minors if M>0)
assert [
    test(g,g,0,0),
    test(g,4*g,g,L),
    test(g,g,g*q(211,412),U),
    test(g,2*g,g,0)
]==[90,86,86,70]
t0=q(1,240)
assert test(g,0,g/4,t0,R0=q(1,30))>0
assert test(0,g,g/4,-q(1,120),P0=q(7,30))>0
assert test(g,g,g*(S/R).subs(t,t0),t0,T10=q(1,5))>0
print("Four reached edges, three extra boundary patches, seven radial poles and angular identity verified.")
