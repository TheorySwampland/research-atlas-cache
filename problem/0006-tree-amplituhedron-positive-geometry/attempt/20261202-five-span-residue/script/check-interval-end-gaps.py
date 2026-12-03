"""Exact one-sided quotient gap charts and their angular intersection."""
from itertools import combinations
from math import comb
import sympy as s
a,b,c,d=s.symbols('g1 g2 g3 g4')
y2,y3,y4=s.symbols('y2 y3 y4')
S1=a*(y3-y2)/b-y2
T2=(y4-y3)/c-(y3-y2)/b
S3=-y4-d*(y4-y3)/c
diff=s.Matrix([S1,T2,S3]).jacobian([y2,y3,y4])
assert s.cancel(diff.det()*b*c)==-(a+b+c+d)
assert s.cancel(diff.det().subs({a:0,d:0,c:1-b})*b*(1-b))==-1
assert [x.subs({a:0,d:0,b:s.Rational(1,2),c:s.Rational(1,2),
               y2:-1,y3:-2,y4:-1}) for x in (S1,T2,S3)]==[1,4,1]
# Lift slopes at the tied endpoints, both positive with the middle negative.
K=[(-1)**j*comb(8,j) for j in range(9)]
assert K[0]-K[1]>0 and K[4]-K[3]>0
assert K[3]-2*K[2]+K[1]<0

def fixture(rho):
    return [(2,0,0,0),(2,0,-2*rho,2),(1,1,-4*rho,4),
            (0,2,-2*rho,2),(0,2,0,0),
            (0,0,1,0),(0,0,2,1),(0,0,1,2),(0,0,0,1)]
for rho in (1,0):
    C=fixture(rho)
    for S in combinations(range(1,10),4):
        M=s.Matrix([C[i-1] for i in S]).det()
        inside=[i for i in S if i<=5]
        if len(inside)==3:
            strict=bool(rho or S[-1]!=9)
        elif len(inside)==2:
            strict=inside not in ([1,2],[4,5])
        else:
            strict=False
        assert M>0 if strict else M==0
print("End-gap and angular intersections: rescaled Jacobian, slopes, and both sets of 126 minors verified.")
