"""Exact pulling-fan normalization at a reached common-triple fusion fixture."""
from itertools import combinations
from math import comb
from fractions import Fraction as F
from sympy.polys.rings import ring
from sympy import QQ
R,x,y,t=ring('x,y,t',QQ)
def det(rows):
 n=len(rows)
 if n==1:return rows[0][0]
 return sum((-1)**i*v*det([r[:i]+r[i+1:] for r in rows[1:]]) for i,v in enumerate(rows[0]) if v)
k=[(-1)**j*comb(8,j) for j in range(9)]
E=[[1,j,j*j] for j in range(6)]
s=F(det([E[0],E[4],E[5]]),det([E[1],E[4],E[5]]))
D=[t*(E[0][i]+2*E[5][i]+3*(E[0][i]-s*E[1][i])) for i in range(3)]
B=F(k[2],3)-F(k[1],2)
# x,y are transverse opening perturbations on first/last exterior column.
cols=[[1,0,0,0],[2,0,0,0],[3,*[3*B*u for u in D]]]+[[x if j==0 else -y if j==5 else 0,*e] for j,e in enumerate(E)]
h=[]
for j in range(9):
 I=[(j+r)%9 for r in range(4)]
 # To obtain the ordered positive minor rather than cyclic determinant.
 I.sort()
 rows=[cols[i] for i in I]
 const=det(rows)
 grad=[det([r[:d]+[k[i]]+r[d+1:] for r,i in zip(rows,I)]) for d in range(4)]
 h.append(grad+[const])
edges=[(j,(j+1)%9) for j in range(9)]
facets={frozenset(a+b) for a,b in combinations(edges,2) if len(set(a+b))==4}
cache={}
def terms(J):
 if J not in cache:
  a=det([h[j][:4] for j in J])
  bs=[det([h[j] for j in (*J,i)]) for i in range(9) if i not in J]
  cache[J]=(a,bs)
 return cache[J]
def val(p,order):
 d,c=min(p.items(),key=lambda ic:tuple(ic[0][j] for j in order))
 return tuple(d[j] for j in order),F(int(c.numerator),int(c.denominator))
def coef(J,order):
 a,bs=terms(J)
 assert a and all(bs), J
 dz,v=val(a,order); score=v**4
 orders=[4*i for i in dz]
 for b in bs:
  dz,w=val(b,order)
  for j in range(3):orders[j]-=dz[j]
  score/=w
 assert orders[0] >= -1
 if orders[0] == -1:
  assert orders[1] >= -1
 return tuple(orders),score*(1 if v>0 else -1)

# Reach the open physical wedge with an interior tangent lift.
direction=[F(k0,7)+F(2*k1,3)+k2/3 for k0,k1,k2 in zip(E[0], [2*v for v in E[5]], [3*(a-s*b) for a,b in zip(E[0],E[1])])]
pivot=(0,4,7,8)  # a_2 and the three mixed faces incident to T=0
amplitude=F(1,324403200000000000)
for a,b in ((0,0),(QQ(1,10**30),0),(0,QQ(1,10**30)),(QQ(1,10**30),QQ(1,10**30))):
 tv=QQ(1,10**6)
 vv=[QQ(d.numerator,d.denominator)*tv for d in direction]
 C=[[R(c).evaluate([(x,a),(y,b),(t,tv)])-k[i]*q
     for c,q in zip(col,(0,*vv))] for i,col in enumerate(cols)]
 zeros=[J for J in combinations(range(9),4) if not det([C[j] for j in J])]
 assert len(zeros)==(15 if not a and not b else 5 if not a or not b else 1), zeros
 assert min(det([C[j] for j in J]) for J in combinations(range(9),4))>=0

assert all(not R(h[j][-1]).evaluate([(x,0),(y,0)]) for j in pivot)
assert terms(pivot)[0].evaluate([(x,0),(y,0)])
for point in range(9):
 poles=sorted(tuple(sorted(set(range(9))-f-{point})) for f in facets if point not in f)
 assert len(poles)==15
 for order in ((0,1,2),(1,0,2)):
  selected=[(J,c) for J in poles for powers,c in [coef(J,order)]
            if powers[:2]==(-1,-1) and powers[2]==-3]
  assert all(coef(J,order)[0][2]>=-3 for J in poles if coef(J,order)[0][:2]==(-1,-1))
  assert sum(c for J,c in selected)==amplitude
  assert coef(pivot,order)==((-1,-1,-3),amplitude)
  if point==3:  # The fan at vertex 4 has one leading pole, the tetrahedron anchor.
   assert selected==[(pivot,amplitude)]
   next_order=[c for J in poles if J!=pivot for powers,c in [coef(J,order)]
               if powers==(-1,-1,-2)]
   assert len(next_order)==9
   other=sum(next_order)
   assert other/amplitude == -F(1146214734436328,316293216525)
print("All nine fans match the unit anchor at leading order in both normal orders.")
print("Fan 4 has non-anchor correction -1146214734436328/316293216525 times t (relative).")
