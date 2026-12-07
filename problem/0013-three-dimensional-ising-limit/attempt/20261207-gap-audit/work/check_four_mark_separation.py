"""Exact four-spin and current checks for positive mixed quartic and marked pairs."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import prod

edges=((0,1),(0,2),(1,3),(2,3))
V=range(4);quart=list(product(V,repeat=4));spins=list(product((-1,1),repeat=4))
weights=[prod(25 if s[a]==s[b] else 16 for a,b in edges) for s in spins];Z=sum(weights)
t=F(9,41);p=t*t
def expectation(m):return F(sum(w*prod(s[i] for i in m) for s,w in zip(spins,weights)),Z)
g=[[expectation((a,b)) for b in V] for a in V]
def defect(a,b,c,d):
    return g[a][b]*g[c][d]+g[a][c]*g[b][d]+g[a][d]*g[b][c]-expectation((a,b,c,d))
kernel={q:defect(*q) for q in quart}
family=[(1,0,0,0),(0,1,0,0),(1,1,0,0),(0,0,1,1),(1,0,1,0),(0,1,0,1),(1,1,1,1),(1,2,3,1)]
def D(a,b,c,d):
    return sum(kernel[m]*a[m[0]]*b[m[1]]*c[m[2]]*d[m[3]] for m in quart)
def boundary(m):
    s=0
    for i,(a,b) in enumerate(edges):
        if m>>i&1:s^=(1<<a)^(1<<b)
    return s
def reach(m,a):
    pts={a}
    for _ in V:
        for i,(x,y) in enumerate(edges):
            if m>>i&1 and (x in pts or y in pts):pts.update((x,y))
    return pts
def check():
    assert min(kernel.values())>=0
    moments=[D(x,x,x,x) for x in family];n=0
    for ind in combinations_with_replacement(range(len(family)),4):
        assert D(*(family[i] for i in ind))**4<=prod(moments[i] for i in ind);n+=1
    print(n,'exact quartic Holder checks using direct spin sums')
    f=family[-1];v=sum(f[i]*f[j]*g[i][j] for i,j in product(V,repeat=2))
    o=[boundary(m) for m in range(16)];z=sum(t**m.bit_count() for m in range(16) if o[m]==0)
    masks=list(range(16));prob=[p**m.bit_count()*(1-p)**(4-m.bit_count()) for m in masks]
    hit={(O,a,b):sum(q for m,q in zip(masks,prob) if b in reach(O|m,a)) for O in masks for a,b in product(V,repeat=2)}
    total=[F() for _ in (0,1)];signed=[F() for _ in total]
    for m in quart:
        a,b,c,d=m;current=sum(t**(r.bit_count()+s.bit_count())*hit[r|s,a,c]
            for r,s in product(masks,repeat=2) if o[r]==((1<<a)^(1<<b)) and o[s]==((1<<c)^(1<<d)))
        assert 2*current==kernel[m]*z*z
        for j in range(2):
            if j and len(set(m))!=4:continue
            w=prod(f[i] for i in m);total[j]+=w*current/(z*z*v*v);signed[j]+=w*kernel[m]/(2*v*v)
    assert total==signed
    print('256 exact fixed-label identities, with unscreened and all-distinct magnetic currents:',*total)
    cells=(family[2],family[3]);one=family[6]
    same_cell=sum(kernel[m] for m in quart if any(u[m[0]]*u[m[1]] for u in cells))
    per_cell=sum(D(u,u,one,one) for u in cells)
    assert same_cell==per_cell and per_cell**2<=4*D(one,one,one,one)*max(D(u,u,u,u) for u in cells)
    print('covered-pair upper bound verified after retaining all repeated marks')
if __name__=='__main__':check()
