"""Rational checks of all labelled magnetic and total-parity sectors of a square."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product

edges=((0,1),(1,3),(3,2),(2,0))
t=F(9,41);b=t*t;plan=((0,1,2,3),(0,2,1,3),(0,3,1,2))
def boundary(mask):
    q=0
    for e,(a,d) in enumerate(edges):
        if mask>>e&1:q^=(1<<a)^(1<<d)
    return q
def comp(mask):
    parts=list(range(4))
    for e,(a,d) in enumerate(edges):
        if mask>>e&1:
            lo,hi=sorted([parts[a],parts[d]]);parts=[lo if x==hi else x for x in parts]
    return parts
parts=[comp(e) for e in range(16)];bd=[boundary(e) for e in range(16)]
@lru_cache(None)
def physical(od,x,y):
    return sum(b**s.bit_count()*(1-b)**(4-s.bit_count()) for s in range(16) if parts[s|od][x]==parts[s|od][y])
def quotient(odd,x,y):
    P=parts[odd]
    states=defaultdict(F)
    for s in range(16):
        if s&odd:continue
        snd=0
        for i,(a,d) in enumerate(edges):
            if s>>i&1:snd^=(1<<P[a])^(1<<P[d])
        states[snd]+=b**s.bit_count()
    return states[(1<<P[x])^(1<<P[y])]/states[0]
def check():
    sectors=split_count=0;spin4=[1,2,3,1];sum_c=sum_t=sum_x=F()
    for m in product(range(4),repeat=4):
        store=defaultdict(lambda:[[F(0) for _ in range(4)] for _ in range(3)])
        for i,indices in enumerate(plan):
            x,y,z,w=(m[j] for j in indices)
            for r,u in product(range(16),repeat=2):
                if bd[r]!=(1<<x)^(1<<y) or bd[u]!=(1<<z)^(1<<w):continue
                O=r^u;v=t**(r.bit_count()+u.bit_count());q=store[O][i]
                q[0]+=v;q[1]+=v*physical(r|u,x,z);q[2]+=v*(parts[r|u][x]==parts[r|u][z])
                q[3]+=v*(parts[O][x]!=parts[O][y])
        for O,rows in store.items():
            sectors+=1
            W,C,E,X=[sum(v) for v in zip(*rows)]
            points={parts[O][i] for i in m};T=W if len(points)==1 else F()
            assert C==T+F(3,2)*X and 2*C<=3*E<=3*C
            if len(points)==2:
                split_count+=1
                s,u=sorted(points);g=quotient(O,s,u)
                assert C/W==3*g/(1+2*g)
                within=[r for r in rows if not r[3]]
                assert len(within)==1 and within[0][1]==g*within[0][0]
                for v in rows:assert v[0] == within[0][0]*(g if v[3] else 1)
            else:assert C==W
            from math import prod
            mu=prod(spin4[v] for v in m)
            sum_c+=mu*C;sum_t+=mu*T;sum_x+=mu*X
    print(f'{sectors} exact ordered-quartet/total-odd sectors, including {split_count} two-plus-two sectors')
    print('window weighted masses (common colour normalization omitted):',sum_c,sum_t,sum_x)
    assert sum_c==sum_t+F(3,2)*sum_x

def counterexample():
    # Common rung vertices index paths in the graph with the two ends of each rung contracted.
    m=9;p=[6,5,0,1,4,7,8,3,2]
    def root(G,x):
        pool=[x];seen={x}
        for v in pool:
            for w in G[v]-seen:seen.add(w);pool.append(w)
        return seen
    for variant in (0,1):
        colours=[[set() for _ in range(m+4)] for _ in range(2)]
        for side,order in enumerate([list(range(m)),p]):
            chain=[m+2*side]+order+[m+2*side+1]
            for k,(a,z) in enumerate(zip(chain,chain[1:])):
                G=colours[(k+(variant if side else 0))%2];G[a].add(z);G[z].add(a)
        R=root(colours[0],m);B=root(colours[1],m+1)
        assert m+2+variant in R and m+3-variant in B and not R&B
        print('two physical odd root sets on rungs, orientation',variant,sorted(v for v in R if v<m),sorted(v for v in B if v<m))
if __name__=='__main__':check();counterexample()
