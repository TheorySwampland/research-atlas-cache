"""All seven regular 6789 endpoint types. Run with SymPy."""
from itertools import combinations
from math import comb
import sympy as s

d,u=s.symbols("d u")
K=[(-1)**j*comb(8,j) for j in range(9)]
E=s.Matrix([1,6,36,1])
V=s.Matrix([0,1,12,3])
base=[s.Matrix([1,i,i*i,0]) for i in range(1,6)]+[E+j*V for j in range(4)]
def det(cols):
    return s.expand(s.Matrix.hstack(*cols).det())
def value(f):
    return f.subs({u:0,d:0})
def run(C, active, physical, sign, gap_slope, normal_slope, answer):
    Z=[c+(E-V/3)*k*u for c,k in zip(C,K)]
    sets=list(combinations(range(1,10),4))
    minors={S:det([Z[i-1] for i in S]) for S in sets}
    assert all(value(f)>=0 for f in minors.values())
    assert all(value(f)>0 for S,f in minors.items() if sum(i<=5 for i in S)==2 and S[-2:]==(6,9))
    assert all(f.subs(u,0)==0 or f.as_poly(d,u).eval({d:0,u:0})>0
               or f.subs(u,0).coeff(d)>0 for f in minors.values())
    pivots=[det([Z[i-1][:3,0].col_join(s.Matrix([K[i-1]])) for i in S])
            for S in ((1,2,3,4),(2,3,4,5))]
    assert all(value(p)!=0 for p in pivots)
    s234=det([Z[i-1][:3,0] for i in (2,3,4)])
    Q=s.det(s.Matrix([[1+K[i]*u for i in (6,7)],
                      [C[i][1]-6-K[i]*u/3 for i in (6,7)]]))
    # y-coordinate of E is 6, and of V is 1; remove 6 times the E coordinate.
    Q=s.expand(Q)
    f={'s':s.expand(-s234/pivots[0]),'Q':Q,
       '3':minors[3,4,5,6], '4':minors[4,5,6,7],
       '8':minors[1,2,8,9], '9':minors[1,2,3,9]}
    assert {k for k,v in f.items() if value(v)==0}==set(active)
    assert all(value(v)>0 for k,v in f.items() if k not in active)
    left,right=active
    assert value(f[left].coeff(u))>0>value(f[right].coeff(u))
    a,b=[-f[k].subs(u,0)/f[k].coeff(u) for k in active]
    assert s.limit((b-a)/d,d,0)==gap_slope
    comp=sorted(set(range(1,10))-set(physical))
    P=sign*det([C[i-1].col_join(s.Matrix([K[i-1]])) for i in comp])
    assert s.limit(P/d,d,0)==normal_slope
    norm=normal_slope/(gap_slope*abs(value(3*pivots[0]))*
         abs(value(f[left].coeff(u)*f[right].coeff(u)))*
         s.prod(value(v) for k,v in f.items() if k not in active))
    assert norm==s.Rational(1,answer)
    print(physical, active, norm)

def mixed(m,j,*a):
    C=[c.copy() for c in base]
    C[m-1][2]+=1-d
    C[j-1]=E+(j-5-d)*V
    run(C,*a)

mixed(2,6,('9','4'),(4,5,8,9),1,s.Rational(779,62160),2337,26640)
mixed(2,8,('9','8'),(4,5,6,7),1,s.Rational(41,1110),1845,13320)
mixed(3,7,('Q','s'),(1,5,6,9),-1,s.Rational(37,2520),2664,27540)
mixed(4,6,('3','4'),(1,2,8,9),1,s.Rational(41,2800),1722,61200)
mixed(4,8,('3','8'),(1,2,6,7),1,s.Rational(41,1050),1230,30600)
C=[c.copy() for c in base]
C[5]=E+(2-2*d)*V
C[6]=E+(2-d)*V
run(C,('Q','4'),(1,2,3,9),-1,s.Rational(5,294),360,199920)
C=[c.copy() for c in base]
C[6]=E+(3-2*d)*V
C[7]=E+(3-d)*V
run(C,('Q','8'),(3,4,5,6),1,s.Rational(1,24),2295,7200)
