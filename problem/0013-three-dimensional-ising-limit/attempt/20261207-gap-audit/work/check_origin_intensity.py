"""Exact Palm projection and joint cut ranks on unit-identified finite reports."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product


def gather():
    edges=[(0,4),(1,4),(2,5),(3,5),(4,6),(6,5),(4,7),(7,5),(6,7),(6,7)]
    domain=(1<<6)|(1<<7)
    all_units=(1<<len(edges))-1
    boundary=[0]*(all_units+1)
    component=[]
    for mask in range(all_units+1):
        nb=[set() for _ in range(8)]
        for i,(u,v) in enumerate(edges):
            if mask>>i&1:
                nb[u].add(v);nb[v].add(u)
                boundary[mask]^=(1<<u)|(1<<v)
        root=[0]*8
        for v in range(8):
            if root[v]:continue
            seen,stack={v},[v]
            while stack:
                fresh=nb[stack.pop()]-seen;seen.update(fresh);stack.extend(fresh)
            for x in seen:root[x]=sum(1<<y for y in seen)
        component.append(root)

    counter=defaultdict(Counter)
    for s in range(all_units+1):
        if boundary[s]!=15 or component[s][0]&15!=15:continue
        v=all_units^s
        if boundary[v]:continue
        for j in (1,2,3):
            other=2 if j==1 else 1
            b=s
            while True:
                if boundary[b]==(1|(1<<j)):
                    a=v
                    while True:
                        if boundary[a]==0:
                            r,b2=b|a,(s^b)|(v^a)
                            visible=component[r][0]&component[b2][other]&domain
                            counter[s][j,visible]+=1
                        if a==0:break
                        a=(a-1)&v
                if b==0:break
                b=(b-1)&s

    for s,counts in counter.items():
        total=sum(counts.values())
        assert all(sum(v for (j,_),v in counts.items() if j==k)*3==total for k in (1,2,3))
        masks=Counter()
        for (_,m),n in counts.items():masks[m]+=n
        h={x:F(sum(n for m,n in masks.items() if m>>x&1),total) for x in (6,7)}
        mu=sum(h.values());p=1-F(masks[0],total)
        planted=sum(m.bit_count()*n for m,n in masks.items())
        assert planted==total*mu
        if not mu:
            assert not p
            continue
        for x in (6,7):
            rooted=sum(n for m,n in masks.items() if m>>x&1)
            assert F(rooted,planted)==h[x]/mu
            # Joint visits by the original root and an independently re-split set.
            for y in (6,7):
                pair=sum(n1*n2 for m1,n1 in masks.items() for m2,n2 in masks.items()
                         if (m1>>x)&(m2>>y)&1)
                assert F(pair,total**2)==h[x]*h[y]
        assert sum(F(n,planted*p) for m,n in masks.items() if m)==1/mu
    print('common joined reports',len(counter),'all root and independent-return Palm identities verified')


def rank_example(k):
    # A four-terminal K4 base connected via two links to one large biconnected strip.
    base=list(range(4));e=[(i,j) for i in base for j in base if i<j]
    terminals=list(range(4,8))
    e.extend(zip(base,terminals))
    columns=[(8+2*j,9+2*j) for j in range(k+1)]
    first=columns[0];e.extend([(0,first[0])]*2+[(1,first[1])]*2)
    cuts=[]
    for i,col in enumerate(columns):
        e.extend([col]*2)
        if i:
            lo=len(e)
            e.extend(product(columns[i-1],col))
            cuts.append(set(range(lo,len(e))))
    n=10+2*k
    def connected(removed=(),isolated=-1):
        ds=list(range(n))
        def root(i):
            while ds[i]!=i:i=ds[i]
            return i
        skip=set(removed)
        for j,(a,b) in enumerate(e):
            if j not in skip and a!=isolated and b!=isolated:ds[root(a)]=root(b)
        return [root(i) for i in range(n)]
    def circle_rank(chosen):
        return len(chosen)-len(set(connected(chosen)))+1
    assert all(circle_rank(c)==3 for c in cuts)
    assert circle_rank(set.union(*cuts))==3*k
    # The complete strip belongs to the K4 biconnected component, with/without any one vertex.
    interior=set(range(n))-set(terminals)
    for x in interior:
        comp=connected(isolated=x)
        assert len({comp[y] for y in interior-{x}})==1
    for c in cuts:assert len({connected(c)[a] for a in terminals})==1
    print('strip crossings',k,'joint rank',3*k,'upper bound per last site',F(3,4)**k)


if __name__=='__main__':
    gather()
    for k in (1,2,4,10,100):rank_example(k)
