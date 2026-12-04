"""All physical normal orders and a reached octant at the exterior cap fixture."""
from sympy import QQ
from sympy.polys.rings import ring
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb
from pathlib import Path
from runpy import run_path
R,x,y,w=ring('x,y,w',QQ)
def det(rows):
    if len(rows)==1:return rows[0][0]
    return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in rows[1:]]) for j,v in enumerate(rows[0]) if v)
q=F(1,10**6); S=F(11,7)
D=[q*(2+1-S),q*(5-S),9*q] # e_1+e_6+v, with e_2=(1,1,0)
Z=[[i**j for j in range(8)] for i in range(1,10)]
k=[(-1)**i*comb(8,i) for i in range(9)]
I=(0,6,7,8)
JJ=[J for J in combinations(sorted(set(range(9))-set(I)),4)]
def source(e):
    E=[[1,i,h] for i,h in enumerate([0,0,e,2,5,9])]
    return [[1,0,0,0],[2,0,0,0],[3,*[40*u for u in D]]]+[[x if i==0 else -y if i==5 else 0,*v] for i,v in enumerate(E)]
def bracket(C,I):
    return sum(det([C[j] for j in J])*det([Z[j] for j in (*J,*I)])
               for J in combinations(sorted(set(range(9))-set(I)),4))
# First regard w as epsilon; solve physical third bracket w in a positive unit.
p=bracket(source(w),I)
assert set(p)=={(0,0,0),(1,0,0),(0,0,1),(1,0,1)}
N=p.get((0,0,1),0)+x*p.get((1,0,1),0)
scale=p.get((0,0,1),0)
N=N/scale
eps_num=w-(p.get((0,0,0),0)+x*p.get((1,0,0),0))/scale
C=source(0)
C[5][-1]=eps_num
for i in range(9):
    if i!=5: C[i][-1]*=N
# Clearing a common bottom-row denominator leaves physical coefficient up to N^5:
# 9 factors linear in four rows; projecting affine fiber, bottom scaling vector etc; factor is smooth.
assert bracket(C,I)==w*scale*N
outer=bracket(C,(0,1,2,3))/y
assert bracket(C,(0,1,2,8))==x*outer
assert outer.get((0,0,0))>0
h=[]
for j in range(9):
    J=sorted((j+d)%9 for d in range(4))
    grad=[det([C[i][:d]+[k[i]]+C[i][d+1:] for i in J]) for d in range(4)]
    h.append(grad+[det([C[i] for i in J])])
def lead(poly,order):
    poly=R(poly)
    assert poly
    key=min(poly,key=lambda key:tuple(key[i] for i in order))
    return [key[i] for i in order],poly[key]
edges=[(j,(j+1)%9) for j in range(9)]
facets={frozenset(a+b) for a,b in combinations(edges,2) if len(set(a+b))==4}
poles=[tuple(sorted(set(range(9))-f-{2})) for f in facets if 2 not in f]
terms=[]
for J in poles:
    A=det([h[j][:4] for j in J])
    Bs=[det([h[j] for j in (*J,i)]) for i in range(9) if i not in J]
    if not A or not all(Bs):print('singular term',J,flush=True)
    assert A and all(Bs)
    terms.append((J,A,Bs))
common=None
for order in permutations(range(3)):
    picked=[]
    for J,A,bs in terms:
        power,val=lead(A,order)
        power=[4*u for u in power]; val=val**4 if val>0 else -val**4
        for b in bs:
            p,c=lead(b,order)
            power=[u-v for u,v in zip(power,p)]; val/=c
        for po in power:
            if po == -1:continue
            assert po>=-1,(order,J,power)
            break
        if power==[-1,-1,-1]:picked.append((J,val))
    assert len(picked)==6
    total=sum(v for J,v in picked)
    if common is None: common=total
    assert common==total>0
eps=QQ(1,10**24)
def octantsign(z):
    # Nonminimal monomials have an extra factor bounded by eps.
    if not z:return 0
    z=R(z); terms0={k:v for k,v in z.items() if not any(l!=k and all(a<=b for a,b in zip(l,k)) for l in z)}
    signs={1 if v>0 else -1 for v in terms0.values()}
    if len(signs)>1:return None
    hi=sum(abs(v) for k,v in z.items() if k not in terms0)
    lo=min(abs(v) for v in terms0.values())
    assert hi*eps<lo
    return signs.pop()
faces3={L:[det([C[i][:d]+[k[i]]+C[i][d+1:] for i in L]) for d in range(4)]+[det([C[i] for i in L])] for L in combinations(range(9),4)}

J=(0,1,4,7)
rr=[h[i] for i in J]
au=det([r[:4] for r in rr])
assert au.get((0,0,0)) and octantsign(au)==1
assert all(octantsign(det(rr+[V])) in (0,1) for V in faces3.values())

d=run_path(str(Path(__file__).with_name("check-common-triple-exterior-cut.py")))
tri=F(str(d['result']))
EE=d['exterior'](d['eps0'])
eta=d['eta']
rho=abs(det([[eta[i],*EE[i]] for i in range(1,5)]))
basis=EE[0],EE[-1],[u-S*v for u,v in zip(EE[0],EE[1])]
V=abs(det(basis))
dd=det([EE[i] for i in (0,4,5)])*det([EE[i] for i in (0,1,5)])
scale0=2**4*3**4*F(200,3)**3*dd*V*q**3
assert tri/scale0/rho/(1+d['B']-574*q)==F(str(common))
print("Full closed physical octant reached; all six ambient orders match the normalized cap triangle.")
