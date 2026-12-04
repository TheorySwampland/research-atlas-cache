"""Exact two-dimensional source contour on the three anchored fusion faces."""
from itertools import combinations
from runpy import run_path
from pathlib import Path
p=str(Path(__file__).with_name('check-common-triple-octant.py'))
zz=run_path(p)
K, a,b,c,H,E,k,det = (zz[n] for n in ('K','a','b','c','norm','E','k','det'))
def set0(p,i):
 return K(p.ring.from_dict({m:q for m,q in p.items() if m[i]==0}))
targets=[set0(H.numer,i)/set0(H.denom,i) for i in range(3)]
s=zz['s']; dirs=(E[0],E[5],[u-s*v for u,v in zip(E[0],E[1])])
eta=k[3:]
Sc=[]
for d in dirs:
 shifted=[[e_j-eta[i]*v for e_j,v in zip(e,d)] for i,e in enumerate(E)]
 Sc.append([K(det(shifted[j:j+3]))/det(E[j:j+3])-1 for j in range(4)])

vars=[a,b,c]
def sign(value):
 z=K(value)
 if not z:return 0
 a0=list(z.numer.values()); b0=list(z.denom.values())
 assert all(x*a0[0]>0 for x in a0) and all(y*b0[0]>0 for y in b0), value
 return 1 if a0[0]*b0[0]>0 else -1
def cross(a,b):
 return a[0]*b[1]-a[1]*b[0]
for missing in range(3):
 inds=[i for i in (0,2,1) if i!=missing]
 i,j=inds
 # triangle U=x_i, V=(1+g)(x_j-x_i)
 g=-eta[0]*a if missing in (1,2) else (s*eta[1]-eta[0])*c
 rows=[(K(1),K(0),K(0)),(K(0),K(1),K(0)),(K(-1),K(-1),K(1))]
 for l in range(4):
  rows.append((vars[i]*Sc[i][l]+vars[j]*Sc[j][l],vars[j]*Sc[j][l]/(1+g),K(1)))
 pairs={}
 for i,j in combinations(range(7),2):
  x,y,s1=rows[i]; z,w,s2=rows[j]; d=x*w-y*z
  if not d:continue
  u=(-w*s1+y*s2)/d; v=(z*s1-x*s2)/d
  vals=[x*u+y*v+z for r,(x,y,z) in enumerate(rows) if r not in (i,j)]
  assert all(vals), (missing,i,j)
  rat=1/(d*sign(d))
  for v in vals:rat/=v
  pairs[(i,j)]=rat

 picked=[]
 for i,j in pairs:
  d=sign(cross(rows[i],rows[j]))
  if sign(cross((1,1),rows[j]))==sign(cross(rows[i],(1,1)))==d:
   picked.append((i,j))
 assert picked==[(0,1),(1,3),(1,5),(3,4),(3,6),(5,6)]
 assert sum(pairs[ij] for ij in picked)==targets[missing]
 print(f'Face {missing+1}: six oriented triangle-pencil residues equal the physical face coefficient.')
