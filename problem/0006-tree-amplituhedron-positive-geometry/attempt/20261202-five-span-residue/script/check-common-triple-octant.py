"""Exact physical common-triple coefficient on the full small fusion octant."""
from itertools import combinations
from math import comb
from fractions import Fraction as F
from sympy.polys.rings import ring
from sympy import QQ
from sympy.polys.fields import field
K,a,b,c=field('a,b,c',QQ)
R,x,y=ring('x,y',K)
def det(rows):
 n=len(rows)
 if n==1:return rows[0][0]
 return sum((-1)**i*v*det([r[:i]+r[i+1:] for r in rows[1:]]) for i,v in enumerate(rows[0]) if v)
k=[(-1)**j*comb(8,j) for j in range(9)]
E=[[1,j,j*j] for j in range(6)]
s=F(det([E[0],E[4],E[5]]),det([E[1],E[4],E[5]]))
D=[(R(a)*E[0][i]+R(b)*E[5][i]+R(c)*(E[0][i]-s*E[1][i])) for i in range(3)]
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

def bottom(poly):
 degree=min(map(sum,poly))
 return poly.ring.from_dict({m:v for m,v in poly.items() if sum(m)==degree})


def covers(poly, lower):
 return all(any(all(i>=j for i,j in zip(m,n)) for n in lower) for m in poly)


def small_octant_sign(z):
 # Every higher monomial is bounded by delta times an initial monomial
 # on 0<a,b,c<delta<=1. Check delta=10^-8 pays their combined coefficients.
 assert len(z.denom)==1 and (0,0,0) in z.denom
 first=bottom(z.numer)
 assert covers(z.numer,first)
 q=list(first.values())
 assert all(u*q[0]>0 for u in q)
 remainder=sum(abs(v) for v in (z.numer-first).values())
 assert remainder < 10**8*min(map(abs,q))
 return 1 if q[0]*z.denom[(0,0,0)]>0 else -1


def leading_xy(poly,order):
 exponents=min(poly,key=lambda m:tuple(m[j] for j in order))
 coefficient=poly[exponents]
 return tuple(exponents[j] for j in order),coefficient


def ridge(order):
 point=2  # The fan pulled from label 3 exempts us from wall-crossing signs.
 out=K.zero
 selected=0
 for J in sorted(tuple(sorted(set(range(9))-f-{point})) for f in facets if point not in f):
  aj,bs=terms(J)
  ex,v=leading_xy(aj,order)
  score=small_octant_sign(v)*v**4
  power=[4*i for i in ex]
  for b0 in bs:
   ex,w=leading_xy(b0,order)
   small_octant_sign(w)
   for i in range(2):
    power[i]-=ex[i]
   score/=w
  assert power[0]>=-1
  if power[0]==-1:
   assert power[1]>=-1
   if power[1]==-1:
    selected+=1
    out+=score
 assert selected==10
 return out

out=ridge((0,1))
assert out==ridge((1,0))
norm=out*54067200000000000*a*b*c
delta=norm-1
den=bottom(delta.denom)
num=bottom(delta.numer)
assert den.as_expr()==(2703360825*3**4*(3*a+c)*(3*b+c)*(9*a+9*b+4*c)).as_expr().expand()
assert min(map(sum,den))==3 and min(map(sum,num))==4
assert covers(delta.numer,den)
assert all(i>0 for i in delta.denom.values())
assert (num % den)!=0  # homogeneous degree-one correction is not linear
assert all(v<0 for v in num.values())
print("Physical ridge coefficient agrees in both normal orders on 0<D_i<10^-8.")
print("Unit fusion leading term with uniform O(max D_i) relative error.")
print("First homogeneous correction is strictly negative and nonlinear.")
