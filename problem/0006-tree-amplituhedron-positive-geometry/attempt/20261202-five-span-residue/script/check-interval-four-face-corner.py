"""Exact source, projected bracket, and orientation audit at the 2-by-2 pinch."""
from itertools import combinations
from math import comb
import sympy as s

q=s.Rational
K=s.Matrix([(-1)**i*comb(8,i) for i in range(9)])
Z=s.eye(8).col_join(-K[:8,0].T)
B=s.Matrix([[2,-1,0],[-1,2,-1],[0,-1,2]])
t=-q(1,60)
def src(e1,e2,em,en):
    u=B.inv()*s.Matrix([-q(4,5)+q(1,100)*e1,2+q(1,100)*e2,2])
    return s.Matrix([
        (1,0,0,0),(3,1,0,u[0]),(2,2,0,u[1]),(1,3,0,u[2]),
        (0,1,0,0),(0,0,1,0),(0,0,q(1,100),1-q(1,400)*em),
        (0,0,q(1,25),2),(0,0,q(59,3200),1+q(1,400)*en),
    ]).T+s.Matrix([0,0,0,1])*t*K.T

def audit(C):
    M=[C[:,I].det() for I in combinations(range(9),4)]
    assert min(M)==0 and C.rank()==(C*Z).rank()==4
    return sum(1 for m in M if m>0)

opens=((0,0,0,0),(0,0,1,1),(1,0,0,1),(0,1,1,0),(1,1,0,0))
assert [audit(src(*opening)) for opening in opens]==[54,84,86,86,70]
V=src(0,0,0,0)[[0,1,3],:].col_join(K.T)
assert V[:,0:4].det()==0 and V[:,1:5].det()!=0
e1,e2,em,en=s.symbols("e1 e2 em en")
a0=e1/q(4800)+e2/q(12000)
b0=(em+e2)/q(12000)
c0=e1/q(4800)+en/q(1875)
d0=em/q(12000)+en/q(1875)
F=src(e1,e2,em,en).col_join(K.T)
units=[]
for labels,gap in zip(("5678","1569","4567","1236","5689"),(a0,b0,c0,d0,a0)):
    I=[j for j in range(9) if str(j+1) not in labels]
    unit=s.cancel(F[:,I].det()/gap)
    assert unit.is_constant() and unit!=0, (labels,unit)
    units.append(unit)

a,b,c,d=s.symbols("a b c d")
d0=b+c-a
g=(b+c)/(a*b*c*d0)
assert s.cancel(1/(a*b*(c-a))-1/(c*d0*(c-a))-g)==0
assert s.cancel(s.cancel(a*g).subs(a,0))==1/(b*c)
assert s.cancel((-b*g).subs(b,0).subs(c,a+d))==-1/(a*d)
assert s.cancel((c*g).subs(c,0).subs(b,a+d))==1/(a*d)
# Change coordinates from (a,b,c) to (d,b,c) on the fourth face.
assert s.cancel(s.cancel(-d*g.subs(a,b+c-d)).subs(d,0))==-1/(b*c)
print("All facets, augmented normal units",units,"and four oriented residues verified.")
