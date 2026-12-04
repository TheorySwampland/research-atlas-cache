"""Exact normal Jacobian and mixed volume factors on the common-triple source."""
from itertools import combinations
from math import comb
import sympy as s

q=s.Rational
det=lambda *xs:s.Matrix.hstack(*xs).det()
cols=[s.Matrix([1,i,i*i]) for i in range(6)]
G=s.Matrix.hstack(*cols)
E=G[:,:3].inv()*G
r4,r5,r6=s.symbols("r4 r5 r6")
add=s.Matrix([[0,0,0,r4,r5,r6]]).col_join(E)
a=s.Matrix([add[:,i:i+4].det() for i in range(3)])
local=lambda i,j,k:E[:,[i-1,j-1,k-1]].det()
assert a.jacobian([r4,r5,r6]).det()==-local(2,3,4)*local(3,4,5)
eta=s.Matrix([[(-1)**j*comb(8,j) for j in range(3,9)]])
normal=[eta.col_join(E)[:,i:i+4].det() for i in range(3)]
assert normal[0]<0<normal[1] and normal[2]<0
for ell in s.eye(3).columnspace():
    sol=s.solve(list(a-ell),(r4,r5,r6))
    assert all(add[:,I].det().subs(sol)>=0 for I in combinations(range(6),4))

f,g=cols[0],cols[-1]
sig=det(f,cols[4],g)/det(cols[1],cols[4],g)
v=f-sig*cols[1]
frame=s.Matrix.hstack(f,g,v)
D1,D2,D3=q(1,1000000),q(2,1000000),q(3,1000000)
D=frame*s.Matrix([D1,D2,D3])
T=frame*s.Matrix([D1/7,2*D2/3,D3/3])
y1,y2,y3=q(1,7),q(1,3)-q(1,7),q(2,3)-q(1,3)
A,B,p2,p3=q(5,1),q(11,1),q(2,1),q(3,1)
shifted=[e-eta[j]*T for j,e in enumerate(cols)]
C=s.Matrix.hstack(s.Matrix([1,0,0,0]),s.Matrix([p2]).col_join(p2*A*T),
    s.Matrix([p3]).col_join(p3*(A*T+B*(D-T))),
    *(s.Matrix([0]).col_join(e) for e in shifted))
mixed=[C[:,[int(j)-1 for j in I]].det() for I in ("1289","1239","1234","2345")]
unitA=-eta[0]*D1
unitB=sig*eta[1]*D3-eta[0]*(D1+D3)
expected=(det(f,cols[4],g)*det(f,cols[1],g)*frame.det()**2*(D1*D2*D3)**2
          *y1*y2*y3*(1-y1-(1+unitA)*y2-(1+unitB)*y3))
assert s.prod(mixed)==p2**4*p3**3*(A*B)**3*expected
assert all(C[:,I].det()>=0 for I in combinations(range(9),4))
print("Three-normal orthant, alternating kernel, and exact mixed volume factors verified.")
