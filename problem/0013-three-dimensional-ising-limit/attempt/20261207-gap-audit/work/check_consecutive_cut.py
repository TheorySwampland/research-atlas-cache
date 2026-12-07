"""Certify the consecutive-pair identity via direct ordered terminal enumeration."""
from itertools import combinations, permutations, product
from random import Random

def blocks(n,edges,keep):
    unseen=set(keep); result=[]
    while unseen:
        v=unseen.pop(); stack=[v]; seen={v}
        while stack:
            v=stack.pop()
            for w in edges[v]:
                if w in unseen:
                    unseen.remove(w);seen.add(w);stack.append(w)
        result.append(seen)
    return result

def prepare(n,pairs):
    edges=[set() for _ in range(n)]
    for x,y in pairs:
        edges[x].add(y);edges[y].add(x)
    whole=set(range(n))
    groups=blocks(n,edges,whole)
    parent={x:frozenset(g) for g in groups for x in g}
    branch={}
    for d in whole:
        for i,k in enumerate(blocks(n,edges,parent[d]-{d})):
            for x in k:branch[d,x]=i
    def between(d,x,y):
        return d!=x and d!=y and y in parent[x] and d in parent[x] and branch[d,x]!=branch[d,y]
    return parent,between

def run(n,g1,g2,sites,weights):
    p1,b1=prepare(n,g1);p2,b2=prepare(n,g2)
    actual=0
    for x,y in product(range(n),repeat=2):
        if y not in p1[x]:continue
        all1=[d for d in sites if b1(d,x,y)]
        for s,t in product(range(n),repeat=2):
            if t in p2[s] and any(b2(d,s,t) for d in all1):
                actual+=weights[x]*weights[y]*weights[s]*weights[t]
    def single(d,parent,between):
        return sum(weights[x]*weights[y] for x in parent[d] for y in parent[d] if between(d,x,y))
    total=sum(single(d,p1,b1)*single(d,p2,b2) for d in sites)
    candidate_lower=total
    def outer(parent,between,d,e,forbid=()):
        return sum(weights[x] for x in parent[d]
                   if between(d,x,e) and all(not between(v,x,d) for v in forbid))
    for d,e in combinations(sites,2):
        if e not in p1[d] or e not in p2[d]:continue
        prefix1=2*outer(p1,b1,d,e)*outer(p1,b1,e,d)
        intervening=[v for v in sites if b1(v,d,e)]
        if any(b2(v,d,e) for v in intervening):continue
        candidate_lower-=prefix1*2*outer(p2,b2,d,e)*outer(p2,b2,e,d)
        total-=prefix1*2*outer(p2,b2,d,e,intervening)*outer(p2,b2,e,d,intervening)
    assert candidate_lower<=actual==total,(n,sites,actual,total,candidate_lower)

def check():
    n=7;first=list(zip(range(n-1),range(1,n)));weights=tuple(range(1,n+1));rng=Random(5333)
    for perm in permutations(range(1,6)):
        path=(0,)+perm+(6,)
        run(n,first,zip(path,path[1:]),set(range(1,6)),weights)
    count=120
    for n in (5,6,7,8):
        edges=list(combinations(range(n),2))
        for _ in range(40):
            e1=[e for e in edges if rng.random()<.3]
            e2=[e for e in edges if rng.random()<.3]
            a={i for i in range(n) if rng.random()<.8}
            run(n,e1,e2,a,[rng.randrange(1,7) for _ in range(n)])
            count+=1
    print(f"Verified all terminal quadruples in {count} pairs of graphs and marker subsets.")

if __name__=='__main__':check()
