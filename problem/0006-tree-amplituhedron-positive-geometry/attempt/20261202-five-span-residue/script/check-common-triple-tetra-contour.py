from itertools import combinations
from pathlib import Path
from runpy import run_path

p=str(Path(__file__).with_name('check-common-triple-octant.py'))
zz=run_path(p)
K,a,b,c,H,E,k,det=(zz[n] for n in ('K','a','b','c','norm','E','k','det'))
s=zz['s']; dirs=(E[0],E[5],[u-s*v for u,v in zip(E[0],E[1])]); eta=k[3:]
Sc=[]
for d in dirs:
 shifted=[[e_j-eta[i]*v for e_j,v in zip(e,d)] for i,e in enumerate(E)]
 Sc.append([K(det(shifted[j:j+3]))/det(E[j:j+3])-1 for j in range(4)])

U=-eta[0]*a
V=s*eta[1]*c-eta[0]*(a+c)
rows=[tuple(map(K,r)) for r in ((1,0,0,0),(0,1,0,0),(0,0,1,0),(-1,-1,-1,1))]
for j in range(4):
 rows.append((a*Sc[0][j]+b*Sc[1][j]+c*Sc[2][j],(b*Sc[1][j]+c*Sc[2][j])/(1+U),b*Sc[1][j]/(1+V),K.one))
selected=[(0,1,2),(0,4,5),(0,4,7),(0,6,7),(1,2,4),(1,2,6),(2,4,5),(2,4,7),(2,6,7),(4,5,6)]
def sign(z):
 if not z:return 0
 n, d = list(z.numer.values()), list(z.denom.values())
 assert all(q*n[0]>0 for q in n) and all(q*d[0]>0 for q in d)
 return 1 if n[0]*d[0]>0 else -1
total=K.zero
seen=[]
for ids in combinations(range(8),3):
 rr=[list(rows[i][:3]) for i in ids]
 dd=det(rr)
 if not dd:continue
 d=sign(dd)
 weights=[sign(det(rr[:j]+[[K.one]*3]+rr[j+1:])) for j in range(3)]
 if not all(v==d for v in weights):continue
 seen.append(ids)
 point=[det([r[:j]+[-rows[i][-1]]+r[j+1:] for r,i in zip(rr,ids)])/dd for j in range(3)]
 vals=[sum(x*y for x,y in zip(row,point))+row[-1] for j,row in enumerate(rows) if j not in ids]
 assert all(vals), ids
 residue=d/dd
 for v in vals:residue/=v
 total+=residue
 assert ids in selected, (ids,weights)
assert seen==selected
assert total==H
print("Ten tetrahedron-pencil residues equal the exact full anchored physical coefficient.")
