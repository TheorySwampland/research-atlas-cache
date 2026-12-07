"""Exhaust the affine current on five sites, then check a two-scale Ising circuit."""
from fractions import Fraction as Q
from itertools import combinations,product

def component(edges,mask,start,blocked=0):
    if (1<<start)&blocked:return 0
    seen=1<<start
    while True:
        before=seen
        for e,(u,v) in enumerate(edges):
            ends=(1<<u)|(1<<v)
            if mask&(1<<e) and not ends&blocked and seen&ends:seen |= ends
        if before==seen:return seen

def parts(edges,mask,n):
    left=(1<<n)-1
    count=0
    while left:
        root=(left&-left).bit_length()-1
        left &= ~component(edges,mask,root)
        count+=1
    return count

def parity(edges,mask):
    value=0
    for e,(u,v) in enumerate(edges):
        if mask>>e&1:value^=(1<<u)^(1<<v)
    return value

def exhaustive():
    n=5;edges=list(combinations(range(n),2));x,y=0,4;checks=0
    all_parity=[m for m in range(1<<len(edges)) if parity(edges,m)==(1<<x)^(1<<y)]
    factors=[Q(1,2),Q(1,3),Q(1,4)]
    for opened in range(1<<len(edges)):
        law=[m for m in all_parity if m&opened==m]
        if not law:continue
        for a in range(8):
            target=a<<1
            avoidance=[m for m in law if not component(edges,m,x)&target]
            if not component(edges,opened,x,target)&(1<<y):
                assert not avoidance
                continue
            gates=sum(1<<e for e in range(len(edges)) if opened>>e&1
                      and not component(edges,opened^(1<<e),x,target)&(1<<y))
            assert all(m&gates==gates for m in avoidance)
            rank=gates.bit_count()-parts(edges,opened^gates,n)+parts(edges,opened,n)
            final=[m for m in law if m&gates==gates]
            assert len(final)*(1<<rank)==len(law)
            # Greedy independent physical coordinates, with different real penalties.
            pivots=0; kept=1; scale_factors=[]
            for e in range(len(edges)):
                if not gates>>e&1:continue
                extended=pivots|(1<<e)
                patterns=len({m&extended for m in law})
                if patterns>kept:
                    pivots=extended;kept=patterns;scale_factors.append((e,factors[e%3]))
            assert pivots.bit_count()==rank
            def weight(m):
                value=Q(1)
                for e,lam in scale_factors:
                    if not m>>e&1:value*=lam
                return value
            ret=Q(1)
            for _,lam in scale_factors:ret*=(1+lam)/2
            z=sum(map(weight,law))
            assert z/len(law)==ret
            assert Q(len(avoidance),len(law))==ret*sum(map(weight,avoidance))/z
            checks+=1
    print("verified five-site gate laws:",checks)

def two_scales():
    # Unit squares in [0,2)^2 and across its upper corner; holes consist of
    # one internal vertex of each upper alternative. The two cycle bits are free.
    offsets=[(0,0),(1,0),(0,1),(1,1),(2,1),(1,2),(2,2)]
    edges=[(0,1),(1,3),(0,2),(2,3),(3,4),(4,6),(3,5),(5,6)]
    target=(1<<2)|(1<<5);full=(1<<len(edges))-1
    gates=sum(1<<e for e in range(len(edges)) if not component(edges,full^(1<<e),0,target)&(1<<6))
    ranks=[]
    for side in (1,2,4):
        def cell(v):return tuple(k//side for k in offsets[v])
        available=sum(1<<e for e,(u,v) in enumerate(edges) if cell(u)==cell(v))
        mask=available&gates
        ranks.append(mask.bit_count()-parts(edges,available^mask,7)+parts(edges,available,7))
    assert ranks==[0,1,2]
    law=[m for m in range(1<<len(edges)) if parity(edges,m)==1^(1<<6)]
    prob=Q(sum(bool(component(edges,m,0)&target) for m in law),len(law))
    assert prob==Q(3,4)
    print("two scale ranks",ranks,"exact hit",prob,"last-only certificate",Q(1,2))

if __name__=="__main__":
    exhaustive();two_scales()
