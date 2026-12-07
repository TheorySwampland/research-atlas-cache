"""Exact one- and two-source escape and exposed-vacuum cavity on a 12-edge cube."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from check_ordered_bubble import edges, full, g, pair, paths, roots, subsets, z, component_mask

F={0:Q(1,10),1:Q(2,10),6:Q(3,10),7:Q(4,10)}
D=(2,3,4,5)

@lru_cache(None)
def field(edge_mask,x,deleted=0):
    if deleted&(1<<x): return Q()
    return sum(w*g(edge_mask,x,b) for b,w in F.items() if not deleted&(1<<b))

def vacuum_support():
    must=defaultdict(Q)
    for a,q in subsets[0]:
        for b,h in subsets[0]:
            must[a|b]+=q*h/z(full,0)**2
    result=defaultdict(Q)
    for base,prob in must.items():
        available=full^base
        extra=available
        while True:
            result[extra|base]+=prob*Q(8**(available.bit_count()-extra.bit_count()),9**available.bit_count())
            if extra==0:break
            extra=(extra-1)&available
    assert sum(result.values())==1
    return result

noise=vacuum_support()

@lru_cache(None)
def deleted_law(S):
    result=defaultdict(Q)
    for graph,prob in noise.items():
        deleted=0
        for bit in range(8):
            if (S>>bit)&1 and not (deleted>>bit)&1:
                deleted|=component_mask(graph,bit)
        domain=full
        for e,(u,v) in enumerate(edges):
            if deleted & ((1<<u)|(1<<v)):
                domain^=1<<e
        result[domain,deleted]+=prob
    return tuple(result.items())

@lru_cache(None)
def avoid(S,x):
    f=field(full,x)
    q1=q2=Q()
    for a,fa in F.items():
        w=fa*g(full,x,a)/f
        q1+=w*sum(u for root,u in roots(pair(x,a),0,full,x) if not root&S)
        for b,fb in F.items():
            v=fb*g(full,x,b)/f
            q2+=w*v*sum(u for root,u in roots(pair(x,a),pair(x,b),full,x) if not root&S)
    vals=[(w,field(graph,x,deleted)/f) for (graph,deleted),w in deleted_law(S)]
    assert q1==sum(w*h for w,h in vals)
    assert q2==sum(w*h*h for w,h in vals)
    assert q1*q1<=q2<=q1
    return q1,q2

def main():
    totals=defaultdict(Q)
    seen=set()
    for x in D:
        f=field(full,x)
        for a,fa in F.items():
            for (trail,rem),h in paths(full,a,x):
                S=sum(1<<v for v in set(trail[:-1]))
                w=fa*h*f**3
                q1,q2=avoid(S,x);seen.add((S,x))
                s=sum(fb*g(rem,x,b) for b,fb in F.items() if not (S>>b)&1)/f
                assert s>=q1
                for name,val in [('T',1),('q1',q1),('q2',q2),('single_cube',q1**3),
                                 ('two_square',q2*q2),('paid',s*q2)]:
                    totals[name]+=w*val
    u=sum(fa*fb*fc*fd*(g(full,a,b)*g(full,c,d)+g(full,a,c)*g(full,b,d)+g(full,a,d)*g(full,b,c)
                          -z(full,pair(a,b)^pair(c,d))/z(full,0))
          for a,fa in F.items() for b,fb in F.items() for c,fc in F.items() for d,fd in F.items())
    assert u>=totals['paid']>=max(totals['two_square'],totals['single_cube'])
    print('prefix cavity identities verified',len(seen),sep='\t')
    for name in ('q1','q2','single_cube','two_square','paid'):
        v=totals[name]/totals['T'];print(name,v,float(v),sep='\t')
    for q in (Q(1,10),Q(1,2),Q(2,3)):
        t=Q(1,3)
        one=q*(1-t*t);two=q*q*(1-t*t);trans=q
        assert trans*two==one**3/(1-t*t)**2
        assert trans*two>=max(one**3,two**2)
    print('fixed-coupling two-branch Ising tree, conditional cubic exponent checked')
    for par in product((Q(1,11),Q(2,3),Q(9,10)),repeat=3):
        allhit=Q();m=[Q()]*3
        for flags in product((0,1),repeat=3):
            w=Q(1)
            for p,b in zip(par,flags): w*=p if b else 1-p
            pairhit=[flags[0] or flags[1],flags[0] or flags[2],flags[1] or flags[2]]
            allhit+=w*all(pairhit)
            for i,val in enumerate(pairhit): m[i]+=w*val
        assert allhit**2<=m[0]*m[1]*m[2]
    print('dependent three-pair Finner bounds checked for 27 edge laws')
if __name__=='__main__':
    main()
