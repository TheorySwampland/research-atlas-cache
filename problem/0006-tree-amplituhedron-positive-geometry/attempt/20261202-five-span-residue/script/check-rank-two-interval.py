"""Exact rank-two 1234 corner in the alternate B fiber chart."""
import sympy as s
from math import comb
from itertools import combinations
d,h,u=s.symbols('d h u')
K=[(-1)**i*comb(8,i) for i in range(9)]
E=s.Matrix([1,6,36,1]); V=s.Matrix([0,1,12,3])
C=[s.Matrix([1,i,i*i+(2-2*d if i in (2,3) else 0),-h*int(i==1)]) for i in range(1,6)]+[E+j*V for j in range(4)]
def det(cols): return s.expand(s.Matrix.hstack(*cols).det())
def move(v):return [c+v*k for c,k in zip(C,K)]
def minor(S,Z):return det([Z[i-1] for i in S])
def aug(S,Z=C):return det([Z[i-1].col_join(s.Matrix([K[i-1]])) for i in S])
def ak(S,Z=C):return det([Z[i-1][:3,0].col_join(s.Matrix([K[i-1]])) for i in S])
def at(f):return f.subs({d:0,h:0,u:0})
H=aug((1,2,3,4,5))
A=(1,2,3,4);B=(2,3,4,5)
def aff(J,u,v):
    p=minor(J,C); return s.expand(p+(minor(J,move(E))-p)*u+(minor(J,move(V))-p)*v)
v=s.Symbol('v')
aa,bb=[aff(J,u,v) for J in (A,B)]
tp=s.cancel((v*bb.coeff(v)-bb)/bb.coeff(v))
O=s.expand(s.cancel(aa.subs(v,tp)/H).subs(h,0))
F=[s.expand(f.subs({v:-u/3,h:0})) for f in (aff((1,2,3,9),u,v),aff((3,4,5,6),u,v),aff((4,5,6,7),u,v),aff((1,2,8,9),u,v))]
T=F[0]
assert H==(480+180*d)*h or s.expand(H-(480+180*d)*h)==0
assert ak(A)==-330*d and ak(B)==480+180*d
assert at(bb.coeff(v))==1440 and at(aa.coeff(v))==0
assert F[0].coeff(u).subs(d,0)==3450 and O.coeff(u).subs(d,0)==-s.Rational(23,12)
assert all(at(minor(J,C))>=0 for J in combinations(range(1,10),4))
assert min(at(minor((*S,6,9),C)) for S in combinations(range(1,6),2))==9
assert {J for J in combinations(range(1,10),4)
        if sum(j<=5 for j in J) in (2,3) and at(minor(J,C))==0}=={
           (*I,j) for I in combinations(range(1,5),3) for j in range(6,10)}
L=-T.subs(u,0)/T.coeff(u)
R=-O.subs(u,0)/O.coeff(u)
P=-ak(A)
gap=s.limit((R-L)/P,d,0)
assert gap==s.Rational(1,41400)
Q=1+76*u
passive=at(Q*s.prod(F[1:]))
assert passive==276
norm=1/(at(abs(bb.coeff(v)))*at(abs(T.coeff(u)*O.coeff(u)))*gap*passive)
assert norm==s.Rational(1,63480)
edges=[{i,1+i%9} for i in range(1,10)]
pbr={tuple(sorted(a|b)) for a,b in combinations(edges,2) if len(a|b)==4}
assert {J for J in pbr if at(aug(tuple(sorted(set(range(1,10))-set(J)))))==0}=={
    (1,2,3,4),(1,2,4,5),(2,3,4,5),(5,6,7,8),(5,6,8,9),(6,7,8,9)}
assert aug((1,2,3,4,9)).subs(h,0)==10*P
assert aug((1,2,3,4,7)).subs(h,0)==4*P
print("Rank-two 1234 corner, positive augmented 5678 normalization:",10*norm)
