"""Physical edge contours under a symbolic exterior-column rescaling."""
from itertools import combinations
from math import comb
from sys import argv
edge=int(argv[1])
assert edge in (0,1,2)
from sympy.polys.rings import ring
from sympy import QQ
from sympy.polys.fields import field
K,w,q=field('w,q',QQ)
R,x,y,t,z=ring('x,y,t,z',K)
def det(rows):
 n=len(rows)
 if n==1:return rows[0][0]
 return sum((-1)**i*v*det([r[:i]+r[i+1:] for r in rows[1:]]) for i,v in enumerate(rows[0]) if v)
k=[(-1)**j*comb(8,j) for j in range(9)]
E=[[K(1),K(j),K(j*j)] for j in range(6)]
E[-1]=[(1+q)*v for v in E[-1]]
s=det([E[0],E[4],E[5]])/det([E[1],E[4],E[5]])
directions=(E[0],E[5],[u-s*v for u,v in zip(E[0],E[1])])
other=[d for j,d in enumerate(directions) if j!=edge]
D=[t*R(other[0][i])+z*R(other[1][i])+R(w*directions[edge][i]) for i in range(3)]
B=K(k[2])/3-K(k[1])/2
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

def lead(p,order):
 key=min(p,key=lambda i:tuple(i[j] for j in order))
 return tuple(key[j] for j in order),p[key]
def constant_sign(z):
 # q>0 small, then w>0 sufficiently small for this q.
 first=z.numer[min(z.numer)]
 second=z.denom[min(z.denom)]
 return 1 if first*second>0 else -1
def check(order):
 point=2
 poles=sorted(tuple(sorted(set(range(9))-f-{point})) for f in facets if point not in f)
 total=K.zero
 counts=[]
 for J in poles:
  aj,bs=terms(J)
  deg,v=lead(aj,order)
  power=[4*f for f in deg]
  val=constant_sign(v)*v**4
  for bj in bs:
   deg,f=lead(bj,order)
   constant_sign(f)
   for i in range(4):power[i]-=deg[i]
   val/=f
  assert power[0]>=-1
  if power[0]!=-1:continue
  assert power[1]>=-1
  if power[1]!=-1:continue
  assert power[2]>=-1
  if power[2]!=-1:continue
  assert power[3]>=-1
  if power[3]==-1:
   counts.append(J)
   total+=val
 assert len(counts)==3
 return total
F0=check((0,1,2,3))
for order in ((0,1,3,2),(1,0,2,3),(1,0,3,2)):
 assert F0 == check(order), order
G=w*F0
def at_w_zero(G):
 return K(K.ring.from_dict({ij:co for ij,co in G.numer.items() if ij[0]==0}))/K(K.ring.from_dict({ij:co for ij,co in G.denom.items() if ij[0]==0}))
base=at_w_zero(G)
assert base
actual=G/base
slopes=[]
for j in range(4):
 shifted=[[e_i-k[h+3]*v for e_i,v in zip(E[h],directions[edge])] for h in range(j,j+3)]
 slopes.append(det(shifted)/det(E[j:j+3])-1)
assert [constant_sign(K(z)) for z in slopes]==[1,-1,1,-1]
desired=K.one
for i,ell in enumerate(slopes):
 if constant_sign(K(ell))<0:continue
 root=-1/(w*ell)
 unit=K.one
 for j,v in enumerate(slopes):
  if j!=i:unit*=1+w*v*root
 desired += 1/(root*(1-root)*ell*w*unit)
assert actual==desired
print(f'Edge {edge+1}: all four orders agree with the two negative poles and the lower endpoint.')
