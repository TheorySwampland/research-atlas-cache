"""Verify the FK-to-current law, including equal source labels, on a free plaquette."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod

E = [(0, 1), (0, 2), (1, 3), (2, 3)]
sites = range(4)
masks = list(range(16))
full = 15


def reach(mask, start):
    s = 1 << start
    while True:
        last=s
        for i, (a,b) in enumerate(E):
            pair=(1 << a)|(1 << b)
            if mask & (1 << i) and s & pair:
                s |= pair
        if s==last:
            return s


def boundary(mask):
    out=0
    for i,(a,b) in enumerate(E):
        if mask >> i & 1:
            out ^= (1 << a) ^ (1 << b)
    return out


def main():
    actual = defaultdict(lambda: defaultdict(int))
    for state in product((0,1,2), repeat=4):
        s=sum((v>0) << i for i,v in enumerate(state))
        odd=sum((v==2) << i for i,v in enumerate(state))
        actual[boundary(odd)][s]+=prod((40,1,9)[v] for v in state)
    z0=sum(actual[0].values())
    mass = {m: 2**len({reach(m,a) for a in sites}) * F(9,16)**m.bit_count() for m in masks}
    z=sum(mass.values())
    h=[1,2,3,1]
    with_labels = defaultdict(F)
    checked=0
    for a,b in product(sites,repeat=2):
        src=(1 << a) ^ (1 << b); law=defaultdict(F)
        for fk,fkweight in mass.items():
            if not reach(fk,a) & (1 << b):continue
            odd=[m for m in masks if m & ~fk == 0 and boundary(m)==src]
            for m in odd:
                for s in masks:
                    if m & ~s or s & ~fk:continue
                    law[s] += fkweight/z/len(odd)*F(1,9)**((s^m).bit_count())*F(8,9)**((fk^s).bit_count())
        for s in masks:
            assert law[s] == F(actual[src][s],z0)
            with_labels[(a,b,s)] = law[s]*h[a]*h[b]
            checked+=1
    g=sum(with_labels.values())
    cscore=0; intersect=0
    for (a,b,s),p in with_labels.items():
        for (c,d,t),q in with_labels.items():
            cscore+=p*q*bool(reach(s|t,a)&(1 << c))
            intersect+=p*q*bool(reach(s,a)&reach(t,c))
    spins=[(prod(25 if s[a]==s[b] else 16 for a,b in E),sum(h[a]*s[a] for a in sites)) for s in product((-1,1),repeat=4)]
    zspin=sum(w for w,_ in spins)
    gspin=F(sum(w*f*f for w,f in spins),zspin)
    h4=F(sum(w*f**4 for w,f in spins),zspin)
    assert g==gspin and 2*cscore==3*g*g-h4
    print(f'4-site plaquette, {checked} labelled magnetic support weights verified exactly')
    print(f'four-spin switching Q(C)={cscore/g**2}, direct source intersection={intersect/g**2}')


if __name__=='__main__':
    main()
