"""Exact two-step erasure on a square with tails at opposite vertices."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product

edges=((0,1),(1,2),(2,3),(3,4),(4,1),(3,5))
sites=range(6)
full=(1<<6)-1
# The observed X pair 2,4 has two parallel routes via 1 and 3.
x={0:Q(1,4),2:Q(1,4),4:Q(1,4),5:Q(1,4)}
y={1:Q(1,2),3:Q(1,2)}
f={v:x.get(v,0)+y.get(v,0) for v in sites}

def joined(opened, start):
    mask=1<<start
    while True:
        saved=mask
        for i,(u,v) in enumerate(edges):
            edge=(1<<u)|(1<<v)
            if opened>>i&1 and mask&edge:
                mask|=edge
        if mask==saved: return mask

@cache
def moment(domain, entries):
    if any(not (domain>>v&1) for v in entries): return Q()
    z=num=0
    for spin in range(full+1):
        # exp(2J)=4; relative weights 4 and 1.
        weight=1
        for u,v in edges:
            if domain>>u&1 and domain>>v&1 and not ((spin>>u)^(spin>>v))&1:
                weight*=4
        z+=weight
        num+=weight*(-1)**sum((spin>>v)&1 for v in entries)
    return Q(num,z)

def mixed(domain,*windows):
    result=Q()
    for args in product(*(w.items() for w in windows)):
        coeff=1
        for _,a in args: coeff*=a
        result+=coeff*moment(domain,tuple(sorted(v for v,_ in args)))
    return result

def defect(d,a,b,c,e):
    return (mixed(d,a,b)*mixed(d,c,e)+mixed(d,a,c)*mixed(d,b,e)
            +mixed(d,a,e)*mixed(d,b,c)-mixed(d,a,b,c,e))

base=mixed(full,x,y)

@cache
def transition(domain):
    # Common edge denominator for current 0, positive even, odd at exp(J)=2.
    weights=defaultdict(lambda:defaultdict(int))
    for vals in product(range(3),repeat=len(edges)):
        parity=opened=0
        factor=1
        for i,((u,v),value) in enumerate(zip(edges,vals)):
            if value and not (domain>>u&1 and domain>>v&1):
                factor=0
                break
            if value: opened|=1<<i
            if value==2: parity^=(1<<u)^(1<<v)
            factor*=(4,1,3)[value]
        if factor: weights[parity][opened]+=factor
    vacuum=weights[0]
    norm=sum(vacuum.values())**2*base
    roots=defaultdict(Q)
    for u,fu in x.items():
        for v,fv in y.items():
            if not (domain>>u&1 and domain>>v&1): continue
            for red,rw in weights[(1<<u)^(1<<v)].items():
                for blue,bw in vacuum.items():
                    root=joined(red|blue,u)
                    assert root>>v&1
                    roots[domain^root]+=fu*fv*rw*bw/norm
    active=sum(roots.values())
    assert active==mixed(domain,x,y)/base
    roots[domain]=1-active
    return dict(roots)

def main():
    law={full:Q(1)}
    for step in range(2):
        more=defaultdict(Q)
        for d,pd in law.items():
            trans=transition(d)
            assert sum(trans.values())==1 and min(trans.values())>=0
            for e,p in trans.items(): more[e]+=pd*p
            for z in sites:
                atom={z:Q(1)}
                u=defect(d,f,f,f,atom)
                assert u>=0 and u*u<=3*defect(d,f,f,f,f)*mixed(d,f,atom)**2
                left=sum(p*(mixed(d,f,atom)-mixed(e,f,atom)) for e,p in trans.items())
                assert 2*base*left==defect(d,x,y,f,atom)
            left=sum(p*(mixed(d,x,x)-mixed(e,x,x)) for e,p in trans.items())
            assert 2*base*left==defect(d,x,y,x,x)
        law={d:p for d,p in more.items() if p}
    # Frozen observer with every edge open. Distinct nonempty roots must take 1 and 3;
    # neither root alone disconnects the surviving endpoints 2,4.
    cuts=(1<<1)|(1<<3)
    ends=(1<<2)|(1<<4)
    joint=Q()
    for d,p in transition(full).items():
        if not p or d&ends!=ends or (d&cuts).bit_count()!=1: continue
        for e,q in transition(d).items():
            if e&ends==ends and not e&cuts: joint+=p*q
    assert joint>0 and sum(law.values())==1
    print("two-step erasure identities and pointwise mixed bound pass")
    print("both surviving endpoints cut by distinct actual roots:",joint, float(joint))
if __name__=="__main__": main()
