"""Enumerate all source parities, spanning trees and nonterminal red sets on four labelled vertices."""
from itertools import combinations
from fractions import Fraction

def component(n, edges, mask, x, blocked=0):
    if blocked>>x&1:
        return 0
    seen=1<<x
    while True:
        old=seen
        for i,(u,v) in enumerate(edges):
            if mask>>i&1 and not (blocked>>u&1 or blocked>>v&1) and (seen>>u&1 or seen>>v&1):
                seen|=1<<u|1<<v
        if seen==old:return seen

def source_masks(n,edges,x,y):
    target=(1<<x)^(1<<y)
    for s in range(1<<len(edges)):
        p=0
        for i,(u,v) in enumerate(edges):
            if s>>i&1:p^=1<<u|1<<v
        if p==target:yield s

def check_graph(n,edges,x,y,a,tree,masks):
    full=(1<<len(edges))-1
    chords=full^tree
    observations={s&chords for s in masks}
    assert len(observations)==len(masks)==2**chords.bit_count()
    tree_cut=actual_cut=hit=0
    for s in masks:
        c=not (component(n,edges,tree|s,x,a)>>y&1)
        b=not (component(n,edges,s,x,a)>>y&1)
        h=bool(component(n,edges,s,x)&a)
        assert int(c)<=int(b)<=int(h)
        tree_cut+=c;actual_cut+=b;hit+=h
    # Build H=(G-A)/(T-A) with each residual chord once per direction.
    rep=[component(n,edges,tree,u,a) for u in range(n)]
    k=rep[x];end=rep[y]
    if k==end:return tree_cut,actual_cut,hit
    adj={}
    for i,(u,v) in enumerate(edges):
        if not (chords>>i&1) or not rep[u] or not rep[v] or rep[u]==rep[v]:continue
        adj.setdefault(rep[u],[]).append(rep[v]);adj.setdefault(rep[v],[]).append(rep[u])
    q=[k];d={k:0}
    for u in q:
        for v in adj.get(u,[]):
            if v not in d:d[v]=d[u]+1;q.append(v)
    if end not in d:assert tree_cut==len(masks)
    else:
        fail=Fraction(1)
        for j in range(d[end]):
            width=sum(d.get(v)==j+1 for u in q if d[u]==j for v in adj.get(u,[]))
            fail*=1-Fraction(1,2**width)
        assert 1-fail<=Fraction(tree_cut,len(masks))
    return tree_cut,actual_cut,hit

def rank(bits):
    basis={}
    for v in bits:
        while v:
            i=v.bit_length()
            if i not in basis:basis[i]=v;break
            v^=basis[i]
    return len(basis)

def main():
    n=4;complete=list(combinations(range(n),2));cases=0
    for g in range(1<<len(complete)):
        edges=[e for i,e in enumerate(complete) if g>>i&1];full=(1<<len(edges))-1
        if component(n,edges,full,0)!=(1<<n)-1:continue
        trees=[t for t in range(full+1) if t.bit_count()==n-1 and component(n,edges,t,0)==(1<<n)-1]
        for x,y in combinations(range(n),2):
            masks=list(source_masks(n,edges,x,y))
            for closed in range(full+1):
                retained=full^closed
                seen=0;count=0
                for u in range(n):
                    if not seen>>u&1:
                        seen|=component(n,edges,retained,u);count+=1
                feasible=bool(component(n,edges,retained,x)>>y&1)
                rank_cut=closed.bit_count()+1-count
                price=Fraction(int(feasible),2**rank_cut)
                assert price==Fraction(sum(not (s&closed) for s in masks),len(masks))
            for a in range(1,1<<n):
                if a&(1<<x|1<<y):continue
                for t in trees:
                    check_graph(n,edges,x,y,a,t,masks);cases+=1
    # Path 0-2-4-3-1 through the target. The other four edges are chords.
    edges=[(0,2),(2,4),(4,3),(3,1),(0,1),(2,1),(3,0),(2,3)]
    masks=list(source_masks(5,edges,0,1));a=1<<4;tree=15
    avoid=[s for s in masks if not component(5,edges,s,0)&a]
    assert rank(s^avoid[0] for s in avoid)==4
    cut,actual,hit=check_graph(5,edges,0,1,a,tree,masks)
    assert cut>0
    print(f'{cases} graph/source/target/tree cases; gadget: forest {cut}/16, punctured {actual}/16, hit {hit}/16, avoidance affine rank 4/4')
if __name__=='__main__':main()
