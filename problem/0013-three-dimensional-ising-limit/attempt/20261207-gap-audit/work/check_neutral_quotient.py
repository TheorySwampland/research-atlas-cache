"""Exact FK and separated-current checks on two finite free graphs."""
from fractions import Fraction as F
from itertools import product
from math import prod
from collections import defaultdict
from check_root_hit_supply import graph, reach, sites

b=F(81,1681)
p=2*b/(1+b)
edges=((0,1),(1,2),(2,3),(3,4),(4,1),(3,5))
force=sum(1<<i for i in (1,2,3,4))
M=len(edges)
def parts(mask):
    P=list(range(6))
    for e,(a,v) in enumerate(edges):
        if mask>>e&1:
            x,y=P[a],P[v];P=[x if z==y else z for z in P]
    return P
comp=[parts(i) for i in range(1<<M)]
def norm(w):
    Z=sum(w);return [v/Z for v in w]
def law(wire):
    return norm([2**len(set(comp[m|wire]))*p**m.bit_count()*(1-p)**(M-m.bit_count()) for m in range(1<<M)])
def hit(mu,wire=0):
    return sum(v for k,v in enumerate(mu) if comp[k|wire][0]==comp[k|wire][5])
def update(mu,e,wire):
    target=[F() for _ in mu];a,v=edges[e]
    for k,w in enumerate(mu):
        off=k&~(1<<e);P=comp[off|wire]
        chance=p if P[a]==P[v] else b
        target[off|(1<<e)]+=w*chance;target[off]+=w*(1-chance)
    return target
def box():
    low=[F(int(i==0)) for i in range(1<<M)];high=law(force);full=high[:];stationary=law(0)
    true =hit(full,force);only=hit(stationary)
    assert 0<only<true
    for j in range(3):
        for e in range(M):
            low=update(low,e,0);high=update(high,e,0);full=update(full,e,force)
        assert full==law(force)
        assert hit(low)<=only<=hit(high)<=true
        print('pass',j+1,'exact reduced',float(only),'lower',float(hit(low)),'upper',float(hit(high)),'full',float(true))
def occupancy():
    _,src,G=graph()
    t=F(9,41);es=((0,1),(0,2),(1,3),(2,3))
    sums=defaultdict(F)
    for m in range(16):
        z=0
        for e,(a,b) in enumerate(es):
            if m>>e&1:z^=(1<<a)^(1<<b)
        sums[z]+=t**m.bit_count()
    L=[sum(sites[a]*sums[(1<<a)^(1<<x)]/sums[0] for a in range(4)) for x in range(4)]
    values=[[F() for _ in L] for _ in L]
    for (a,_,s),w in src.items():
        for (c,_,v),q in src.items():
            A=reach[s|v][a];B=reach[s|v][c]
            if A&B:continue
            for x,y in product(range(4),repeat=2):
                if A>>x&1 and B>>y&1:values[x][y]+=w*q/G**2
    for x,y in product(range(4),repeat=2):
        assert values[x][y]<=(L[x]*L[y]/G)**2
    print('16 disjoint physical colour-source component occupation bounds, including coincident marks in each source')
if __name__=='__main__':box();occupancy()
