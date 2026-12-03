"""Exact rank-two inside fixture and rank-one normal model."""
from itertools import combinations
from math import comb
import sympy as s

p=s.Matrix([1,0,-4,0])
q=s.Matrix([0,1,5,0])
E=s.Matrix([1,6,36,1])
V=s.Matrix([0,1,12,3])
C={i:p+i*q for i in range(1,6)} | {j:E+(j-6)*V for j in range(6,10)}
K={i:(-1)**(i-1)*comb(8,i-1) for i in range(1,10)}
det=lambda cols:s.Matrix.hstack(*cols).det()
assert det((p,q,E,V))==23
minor={J:det([C[j] for j in J]) for J in combinations(C,4)}
for S,val in minor.items():
    if sum(i<=5 for i in S)==2:
        i,j,k,l=S
        assert val==23*(j-i)*(l-k)>0
    else:
        assert val==0
assert sum(1 for x in minor.values() if x>0)==60
edges=[{i,1+i%9} for i in C]
pbr={tuple(sorted(a|b)) for a,b in combinations(edges,2) if len(a|b)==4}
def bracket(S):
    return det([C[i].col_join(s.Matrix([K[i]])) for i in sorted(set(C)-set(S))])
assert {S for S in pbr if not bracket(S)}=={
    (1,2,3,4),(1,2,4,5),(1,6,7,9),(1,7,8,9),
    (2,3,4,5),(5,6,7,8),(5,6,8,9),(6,7,8,9)}
assert [K[i+2]-2*K[i+1]+K[i] for i in (1,2,3)]==[45,-120,210]

a,b,x,z,r,h=s.symbols('a b x z r h')
v1=s.Matrix([a,a*x]);v3=s.Matrix([b,b*x+h]);w=s.Matrix([-r,-r*x+z])
jac=s.Matrix.vstack(v1,v3,w).jacobian([a,x,b,h,r,z]).det()
assert abs(jac.subs(a,1))==1 and jac/a in (1,-1)
A=det([v1,w]);B=det([w,v3])
assert A==a*z
assert s.expand(B)==-r*h-b*z
assert det([v1,v3])==a*h
assert s.cancel(jac/s.Matrix([A,B]).jacobian([z,h]).det()) in (1/r,-1/r)
# Ray coordinate in K: use e=-e9+x*e6, so the two height tests
# are proportional to 1 and x.  At r=0 the exterior translation vanishes.
basis_E=s.Matrix([1,0]);basis_e9=s.Matrix([1,3]);e=-basis_e9+x*basis_E
assert det([e,basis_E])==3 and det([e,basis_e9])==3*x
assert s.residue(1/(r*(a-r)*(b-r)),r,0)==1/(a*b)
print("Rank-one fixture: 60 positive minors, eight physical zeros; ray Jacobian and polar density verified.")
