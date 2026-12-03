"""Strict interior base, signed Jacobian, and angular compatibility."""
import sympy as s

rho,T1,T2,T3=s.symbols('rho T1 T2 T3',positive=True)
z1,z3=s.symbols('z1 z3')
U=s.Matrix([rho*T1+z1,rho*T2,rho*T3+z3])
A=T1*U[1]-T2*U[0];B=T2*U[2]-T3*U[1]
assert U.jacobian([z1,z3,rho]).det()==-T2
assert s.Matrix([A,B]).jacobian([z1,z3]).det()==-T2**2

H7,H8,j,k=s.symbols('H7 H8 j k',positive=True)
h7,s7=H7*(1-j),H7*j/rho
h8,s8=H8*(1-k),H8*k/rho
N=s.Matrix([h7,s7,h8,s8]).jacobian([H7,j,H8,k]).det()
assert s.factor(N)==H7*H8/rho**2
M=h7*s8-h8*s7
assert s.cancel(s7*h8*M-H7**2*H8**2*j*(1-k)*(k-j)/rho**2)==0
b1,b2=s.symbols('b1 b2',positive=True)
ang={j:rho*b1,k:rho*(b1+b2)}
J=s.Matrix([ang[j],ang[k]]).jacobian([b1,b2]).det()
assert s.cancel(J/(j*(k-j)*(1-k)).subs(ang)).subs(rho,0)==1/(b1*b2)

# Exact affine lift and repivot.
t,k6,k9,kj,H,S=s.symbols('t k6 k9 kj H S')
e=s.Matrix([rho,-1])
F=s.eye(2)+t*e*s.Matrix([[k6,k9]])
D=1+t*(rho*k6-k9)
assert s.expand(F.det()-D)==0
c=s.Matrix([H-rho*S,S])
v=(F.inv()*(c+t*kj*e)).applyfunc(s.cancel)
assert s.cancel(v[0]+rho*v[1]-H)==0
assert s.cancel(v[1]*D-(S-t*kj+t*k6*H))==0
print("Strict base: signed normal Jacobian, projective scale, and angular limit verified.")
