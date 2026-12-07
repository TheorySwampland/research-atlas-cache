"""Rational checks for a wired ball bound and for the paired parity alternatives."""
from fractions import Fraction
from itertools import combinations, product

def parts(n, edges, opened, identified=()):
    parent=list(range(n))
    def root(u):
        while parent[u]!=u: u=parent[u]
        return u
    def join(u,v):
        i,j=root(u),root(v)
        if i!=j: parent[i]=j
    for u in identified: join(u,identified[0])
    for i,(u,v) in enumerate(edges):
        if opened>>i & 1: join(u,v)
    return tuple(root(v) for v in range(n))

def wired_check():
    n=6
    edges=[(0,1),(1,2),(2,0),(0,3),(1,4),(2,5),(3,4),(4,5)]
    weights=[1,2,3,2,1,2,1,3]
    ball=(0,1,2)
    internal=7
    outside=sum(1<<i for i,(u,v) in enumerate(edges) if u not in ball and v not in ball)
    def fk(mask,labels):
        weight=2**len(set(labels))
        for i,v in enumerate(weights):
            if mask>>i&1: weight*=v
        return weight
    free=[0]*(n*n)
    wired=[0]*n
    z=zw=0
    actual=[[0]*(n*n) for _ in range(8)]
    partition=[0]*8
    for mask in range(1<<len(edges)):
        labels=parts(n,edges,mask); hole=parts(n,edges,mask&outside)
        w=fk(mask,labels);z+=w;record=mask&internal;partition[record]+=w
        identified=parts(n,edges,mask,ball); ww=fk(mask,identified);zw+=ww
        for u in range(n):
            if identified[u]==identified[0]:wired[u]+=ww
            for v in range(n):
                if labels[u]!=labels[v]:continue
                free[n*u+v]+=w
                if u in ball or v in ball or hole[u]!=hole[v]:
                    actual[record][n*u+v]+=w
    m=[Fraction(t,zw) for t in wired]
    for u in range(n):
        if u not in ball: assert m[u]<=sum(Fraction(free[n*u+v],z) for v in ball)
    for r in range(8):
        for u,v in product(range(n),repeat=2):
            assert Fraction(actual[r][n*u+v],partition[r])<=m[u]*m[v]
    print('Wired magnetic bound and pin sum: 8 internal records x 36 ordered pairs.')

def route_check():
    n=4;edges=list(combinations(range(n),2));size=1<<len(edges)
    labels=[parts(n,edges,mask) for mask in range(size)]
    boundary=[0]*size
    for mask in range(size):
        for e,(u,v) in enumerate(edges):
            if mask>>e & 1: boundary[mask]^=(1<<u)^(1<<v)
    tested=0
    for graph in range(size):
        evens=[mask for mask in range(size) if not mask&~graph and not boundary[mask]]
        for x,y in product(range(n),repeat=2):
            odds=[mask for mask in range(size) if not mask&~graph and boundary[mask]==(1<<x)^(1<<y)]
            if not odds:continue
            for e,f in combinations(range(len(edges)),2):
                i,j=1<<e,1<<f
                if graph&(i|j)!=i|j:continue
                minimal=(labels[graph^i][x]==labels[graph^i][y] and
                         labels[graph^j][x]==labels[graph^j][y] and
                         labels[graph^i^j][x]!=labels[graph^i^j][y])
                signature=tuple(bool(mask&i) for mask in evens)
                same=(any(signature) and signature==tuple(bool(mask&j) for mask in evens))
                opposite=bool(odds[0]&i)!=bool(odds[0]&j)
                assert minimal==(same and opposite)
                if minimal:
                    tested+=1
                    assert 2*sum(bool(mask&i) for mask in odds)==len(odds)
                    for mask in odds:
                        assert bool(mask&i)!=bool(mask&j)
                        u,v=edges[e if mask&i else f]
                        assert labels[mask][u]==labels[mask][v]==labels[mask][x]
    print('Exact cut-pair / affine-signature equivalence and fair routing:',tested,'positive instances.')

if __name__=='__main__': wired_check();route_check()
