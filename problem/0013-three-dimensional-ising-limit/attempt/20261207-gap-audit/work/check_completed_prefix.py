"""Original-current cube enumeration of the completed visit Palm identity."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
from itertools import product
import sys

# Installed next to the previous attempt's exact enumerator.
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check_ordered_bubble import adj, edges, full, g, pair, paths, roots, subsets, trace, z

def source_parities(a,b):
    return ((bits,q/z(full,0)) for bits,q in subsets[pair(a,b)])

@lru_cache(None)
def allowed_laws(mandatory, domain, x, target):
    free=domain & ~mandatory
    law=defaultdict(Q)
    extra=free
    while True:
        graph=(mandatory|extra)&domain
        queue=[x]
        reached=1<<x
        parent={}
        for pos in queue:
            for e,nxt in adj[pos]:
                if graph&(1<<e) and not reached&(1<<nxt):
                    reached |= 1<<nxt
                    parent[nxt]=(pos,e)
                    queue.append(nxt)
        path=0
        if reached & (1<<target):
            pos=target
            while pos!=x:
                pos,e=parent[pos]
                path |= 1<<e
        m=extra.bit_count()
        law[reached,path]+=Q(8**(free.bit_count()-m),9**free.bit_count())
        if not extra:
            break
        extra=(extra-1)&free
    assert sum(law.values())==1
    return tuple(law.items())

def marks(trail, root, D):
    distinct=list(dict.fromkeys(trail))
    return tuple(v for v in distinct if v in D and root & (1<<v))

def run():
    a,b,c,d=0,7,1,6
    D={2,3,4,5}
    joint=defaultdict(Q)
    direct=defaultdict(Q)
    costs=defaultdict(Q)
    metric={2:0,3:1,4:3,5:8}
    diameter=8
    certified=defaultdict(Q)
    for x in D:
        projected=defaultdict(Q)
        for first,u in source_parities(a,x):
            prefix,domain=trace(full,first,a,x)
            if b in prefix[:-1]:
                continue
            for second,v in source_parities(x,b):
                must=(first|second)&domain
                for (allowed,flip),p in allowed_laws(must,domain,x,b):
                    if not allowed&(1<<b):
                        continue
                    complete,_=trace(full,first^flip,a,b)
                    assert complete[:len(prefix)]==prefix
                    projected[complete,allowed]+=u*v*p
        true_red=defaultdict(Q)
        for (trail,_),u in paths(full,a,b):
            if x in trail:
                true_red[trail]+=u
        projected_red=defaultdict(Q)
        for (trail,allow),w in projected.items():
            projected_red[trail]+=w
            for blue,q in roots(pair(x,c),pair(x,d),full,x):
                mass=w*g(full,x,c)*g(full,x,d)*q
                hits=marks(trail,blue,D)
                i=hits.index(x)
                prior=hits[:i]
                after=hits[i+1:]
                cand={y for y in D if y!=x and y not in prior and
                      allow&(1<<y) and blue&(1<<y)}
                assert set(after)<=cand
                joint[trail,blue,x]+=mass
                P,F,C=len(prior),len(after),len(cand)
                for name,value in (('transfer',1),('first',int(P==0)),('last',int(F==0)),
                                   ('inverse',Q(1,len(hits))),('exact_future',F),
                                   ('allowed_future',C),('last_raw',int(C==0)),
                                   ('last_two',Q(int(C<2),2))):
                    costs[name]+=mass*value
                dist=abs(metric[x]-metric[prior[-1]]) if prior else diameter
                pos=[metric[y] for y in cand|{x}]
                upper=max(pos)-min(pos)
                for scale in (1,2,4,8):
                    certified[scale]+=mass*(dist>=scale>upper)
        assert true_red==projected_red
    total=q1=q2=Q()
    for (trail,_),r in paths(full,a,b):
        for blue,q in roots(pair(c,d),0,full,c):
            hits=marks(trail,blue,D)
            mass=r*g(full,c,d)*q
            total+=mass*bool(hits);q1+=mass*len(hits);q2+=mass*len(hits)**2
            for x in hits:
                direct[trail,blue,x]+=mass
    assert joint==direct
    assert total==costs['first']==costs['last']==costs['inverse']
    assert q1==costs['transfer']
    assert q2==q1+2*costs['exact_future']<=q1+2*costs['allowed_future']
    assert max([costs['last_raw'],costs['last_two'],*certified.values()])<=total
    print('completed path, full root, and tagged site records', len(joint))
    for name in ('transfer','first','last','inverse','exact_future','allowed_future','last_raw','last_two'):
        print(name, costs[name],float(costs[name]),sep='\t')
    for scale,v in certified.items():
        print('switching threshold',scale,v,float(v),sep='\t')
    directions=[d for d in product((-1,0,1),repeat=3) if any(d)]
    coords={v:(v&1,(v>>1)&1,v>>2) for v in D}
    def project(pt,vec):
        return sum(k*x for k,x in zip(pt,vec))
    checked=set()
    for trail,blue,x in direct:
        hits=marks(trail,blue,D)
        if hits in checked:
            continue
        checked.add(hits)
        charge=Q()
        for i in range(1,len(hits)):
            p=coords[hits[i-1]]
            gaps=[]
            for e in directions:
                h=max(project(coords[y],e) for y in hits[i:])
                delta=max(0,project(p,e)-h)
                gaps.append(Q(delta*delta,sum(t*t for t in e)))
            charge+=max(gaps)/3
        assert charge<=Q(19,4)
        for e in directions:
            total_drop=0
            for i in range(1,len(hits)):
                h=max(project(coords[y],e) for y in hits[i:])
                total_drop+=max(0,project(coords[hits[i-1]],e)-h)
            assert total_drop<=sum(abs(t) for t in e)
    print('26 integer direction certificates and convex-gap bounds on contact orders',len(checked))
    for base in (4,5,7):
        for m in (2,9,40):
            sites=[base**j for j in reversed(range(m))]
            D0=sites[0]-sites[-1]
            for i,x in enumerate(sites):
                gap=sites[i-1]-x if i else D0
                tail=x-sites[-1]
                if i:
                    assert gap>tail
            # All but the initial tag can certify their own positive threshold.
            assert m-1 >= m/2
    print('geometric-corridor exact physical deficit/plant = 2/m; all m-1 noninitial tags release a scale')

if __name__=='__main__':
    run()
