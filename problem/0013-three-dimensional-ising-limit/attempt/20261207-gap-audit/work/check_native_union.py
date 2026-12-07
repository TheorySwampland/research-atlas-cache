"""Exact four-source check on each of the 81 unlabelled FK multiplicity reports."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import prod, sqrt
from pathlib import Path
import sys

edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
fugacity = [1, 2, 1, 3]  # exp(2J)-1
mass = [1, 3, 2, 4]
points = range(4)
masks = range(16)

def part(edgeset):
    blocks = [1 << x for x in points]
    for i, (u, v) in enumerate(edges):
        if edgeset >> i & 1:
            joined = blocks[u] | blocks[v]
            for x in points:
                if joined >> x & 1:
                    blocks[x] = joined
    return tuple(blocks)

blocks = [part(s) for s in masks]
parity = [0] * 16
for s in masks:
    for i, (u, v) in enumerate(edges):
        if s >> i & 1:
            parity[s] ^= (1 << u) ^ (1 << v)
def agrees(spin, edge):
    u, v = edges[edge]
    return ((spin >> u) & 1) == ((spin >> v) & 1)


def flat(w, sources):
    return [a for a in masks if a & ~w == 0 and parity[a] == sources]

def check():
    # Each graph pair is weighted by its FK weight. Cluster-sign averages use
    # all assignments. A factor four clears the two cycle-space denominators.
    terms = defaultdict(int)
    bound = defaultdict(int)
    norm = defaultdict(int)
    twice_gain = defaultdict(int)
    strict = 0
    q = lambda block: sum(mass[z] for z in points if block >> z & 1) ** 2
    for a, b in product(masks, repeat=2):
        A, B = blocks[a], blocks[b]
        m = (a | b, a & b)
        edgewt = prod(v ** ((a>>i & 1)+(b>>i & 1)) for i, v in enumerate(fugacity))
        weight = edgewt * 2 ** (len(set(A)) + len(set(B)))
        norm[m] += weight
        for x,y,z,t in product(points, repeat=4):
            src1=(1<<x)^(1<<y)
            src2=(1<<z)^(1<<t)
            pair=lambda u,v,j,k: int(A[u]==A[v] and B[j]==B[k])
            four=int(all(((src1^src2)&block).bit_count()%2==0 for block in set(A)))
            d=pair(x,y,z,t)+pair(x,z,y,t)+pair(x,t,y,z)-four
            both=pair(x,y,z,t)
            connect=0
            if both:
                aa,bb=flat(a,src1),flat(b,src2)
                for i,j in product(aa,bb):
                    connected=blocks[i|j|(a&b)][x]==blocks[i|j|(a&b)][z]
                    only_odd=blocks[i|j][x]==blocks[i|j][z]
                    strict+=int(connected and not only_odd)
                    connect+=int(connected)
                connect *= 4//(len(aa)*len(bb))
            terms[m,x,y,z,t]+=weight*(4*d-2*connect)
            twice_gain[m]+=weight*d*mass[x]*mass[y]*mass[z]*mass[t]
        Q=prod(sum(q(c) for c in set(g)) for g in (A,B))
        for s,t in product(masks,repeat=2):
            if any((s&c not in (0,c)) for c in set(A)): continue
            if any((t&c not in (0,c)) for c in set(B)): continue
            blue=0
            for i,(u,v) in enumerate(edges):
                if (a|b)>>i & 1 and agrees(s,i) and agrees(t,i):
                    blue |= 1<<i
            ks=set(blocks[blue])
            R=sum(q(k)*q(l) for k in ks for l in ks if k!=l)
            pure=0
            for k in ks:
                halo=k
                for i,(u,v) in enumerate(edges):
                    if a>>i & 1:
                        if k>>u & 1: halo|=1<<v
                        if k>>v & 1: halo|=1<<u
                pure+=sum(q(k)*q(c) for c in set(B) if not (halo & c))
            bound[m]+=edgewt*(Q-2*R+pure)
    assert len(norm)==81 and len(terms)==81*4**4 and not any(terms.values())
    assert all(twice_gain[k]>=max(0,2*bound[k]) for k in norm)
    # Independent direct pure-credit comparison. Once a K is fixed, draw new
    # interior layer-2 bonds, integrate each eligible vertical edge exactly.
    sewn=Fraction(0)
    totalR=Fraction(0)
    for s,t in product(masks,repeat=2):
        eligible=sum(1<<i for i in points if agrees(s,i) and agrees(t,i))
        tedges=sum(1<<i for i in points if agrees(t,i))
        spinwt=prod((1+v)**(int(agrees(s,i))+int(agrees(t,i))) for i,v in enumerate(fugacity))
        for blue in masks:
            if blue & ~eligible: continue
            bluewt=prod(Fraction((1+v)**2-1 if blue>>i&1 else 1,(1+v)**2)
                        for i,v in enumerate(fugacity) if eligible>>i&1)
            clusters=set(blocks[blue])
            totalR+=spinwt*bluewt*sum(q(k)*q(l) for k in clusters for l in clusters if k!=l)
            for k in clusters:
                inside=sum(1<<i for i,(u,v) in enumerate(edges)
                           if not (k&(1<<u|1<<v)) and tedges>>i&1)
                for h in masks:
                    if h & ~inside: continue
                    hwt=prod(Fraction(v if h>>i&1 else 1,1+v)
                             for i,v in enumerate(fugacity) if inside>>i&1)
                    for c in set(blocks[h]):
                        if c&k: continue
                        survival=Fraction(1)
                        for i,(u,v) in enumerate(edges):
                            if agrees(s^t,i): continue
                            across = ((k>>u & 1) and (c>>v & 1)) or ((k>>v & 1) and (c>>u & 1))
                            if across:
                                survival/=1+fugacity[i]
                        sewn+=spinwt*bluewt*hwt*q(k)*q(c)*survival
    # Separately reconstitute the pure mass from bound = Q-2R+pure under
    # original spins (R depends only on their blue partition).
    single=sum(prod(v for i,v in enumerate(fugacity) if a>>i&1)*2**len(set(blocks[a]))
               *sum(q(k) for k in set(blocks[a])) for a in masks)
    assert sewn == sum(bound.values()) - single**2 + 2*totalR
    assert strict>0
    print("81 reports x 256 ordered quadruples, exact connected weight; conditional lower bounds verified.")
    print("Direct sewn pure credit =",sewn/single**2,"; strict double-edge completions =",strict)

def estimates(rows):
    avg=lambda i: sum(r[i]/r[3] for r in rows)/len(rows)
    den=avg(8)  # Q1 Q2, same-configuration unbiased estimator of G^2
    return [(2*avg(5)-avg(7))/den, (2*avg(5)-avg(11))/den, avg(6)/den,
            (avg(7)-avg(11))/den, avg(7)/den]

if __name__=="__main__":
    check()
    if len(sys.argv)>1:
        rows=[list(map(float,line.split())) for line in Path(sys.argv[1]).read_text().splitlines()
              if line.strip() and not line.startswith("#")]
        for w in sorted({r[0] for r in rows}):
            group=[r for r in rows if r[0]==w]
            leave=[estimates(group[:i]+group[i+1:]) for i in range(len(group))]
            errs=[sqrt((len(c)-1)/len(c)*sum((x-sum(c)/len(c))**2 for x in c)) for c in zip(*leave)]
            print(int(w)," ".join(f"{v:.5f}({e:.5f})" for v,e in zip(estimates(group),errs)))
