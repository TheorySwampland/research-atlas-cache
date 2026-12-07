"""Exact finite certificates for local wiring, total parity given support, and ribbons."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from random import Random

T = F(5,13)


def spanning_trees_cube():
    # Search order and seed yield a small, deterministically checked certificate.
    v = 27
    edges = [(i,i+d) for i in range(v) for d in (1,3,9) if i//d%3<2]
    def tree(order):
        parent = list(range(v))
        ans = []
        def root(i):
            while parent[i] != i:
                i = parent[i]
            return i
        for u,w in order:
            a,b = root(u),root(w)
            if a != b:
                parent[a] = b
                ans.append((u,w))
        return ans
    rng=Random(73)
    for _ in range(128):
        rng.shuffle(edges)
        one=tree(edges)
        two=tree(e for e in edges if e not in one)
        if len(two) == v-1:
            assert not set(one) & set(two)
            print("3cube_tree_one", " ".join(f"{u}-{v}" for u,v in sorted(one)),sep="\t")
            print("3cube_tree_two", " ".join(f"{u}-{v}" for u,v in sorted(two)),sep="\t")
            return
    raise AssertionError("No double tree found")


EDGES=((0,1),(1,2),(2,3),(0,3),(0,2))
M = len(EDGES)
MASKS=range(1<<M)
ALL=(1<<M)-1


def boundary(mask):
    answer=0
    for i,(u,v) in enumerate(EDGES):
        if mask>>i&1: answer ^= (1<<u) ^ (1<<v)
    return answer


@lru_cache(None)
def connected(mask,x,y):
    visited={x}
    while True:
        old=len(visited)
        for k,(u,v) in enumerate(EDGES):
            if mask>>k&1 and (u in visited or v in visited): visited.update((u,v))
        if len(visited)==old:return y in visited


@lru_cache(None)
def paths(mask,u,v,seen=0):
    if u==v:return (0,)
    found=[]
    for i,(a,b) in enumerate(EDGES):
        w=b if u==a else a if u==b else -1
        if w>=0 and mask>>i&1 and not seen>>w&1:
            found.extend((1<<i)|rest for rest in paths(mask,w,v,seen | (1<<u)))
    return tuple(found)


@lru_cache(None)
def fan(mask,ends):
    def grow(x,i,used):
        if i==4:return True
        return any(grow(x,i+1,used|p) for p in paths(mask,x,ends[i]) if not p&used)
    return any(grow(x,0,0) for x in range(4))


def check_support():
    states=defaultdict(list)
    for m in MASKS: states[boundary(m)].append(m)
    occup=defaultdict(list)
    for even in MASKS:
        for extra in MASKS:
            if extra & ~even:continue
            p=(T*T)**extra.bit_count()*(1-T*T)**(even.bit_count()-extra.bit_count())
            occup[even].append((extra,p))
    reports=fanchecks=0
    for ends in combinations_with_replacement(range(4),4):
        for perm in set(permutations(ends)):
            a,b,c,d=perm
            sr=(1<<a)^(1<<b);sb=(1<<c)^(1<<d)
            weights=defaultdict(Counter)
            for red,blue in product(states[sr],states[sb]):
                rw=T**(red.bit_count()+blue.bit_count())
                either=red|blue
                for extra,p in occup[ALL^either]:
                    weights[either|extra][red^blue]+=rw*p
            for pos,table in weights.items():
                predicted={o:T**(pos.bit_count()-o.bit_count()) for o in states[sr^sb] if not o&~pos}
                actual_mass=sum(table.values());predict_mass=sum(predicted.values())
                assert set(predicted)==set(table)
                assert all(w*predict_mass==predicted[o]*actual_mass for o,w in table.items())
                reports+=1
                if all(connected(pos,a,z) for z in ends):
                    possible=any(all(connected(o,a,z) for z in ends) for o in table)
                    assert possible==fan(pos,ends)
                    fanchecks+=1
    print("positive_support_sector_checks",reports,sep="\t")
    print("four_fan_checks_on_connected_sectors",fanchecks,sep="\t")


def check_ribbons():
    for length in (1,2,5,16,64):
        red=(T**length,T**(length+2))
        raw=sum(red)
        p=(red[0]*red[1]+red[1]*red[0])/raw**2
        assert p==2*T*T/(1+T*T)**2
        q=red[1]/raw
        assert q==T**2/(1+T**2)
        print(f"ribbon_L={length}",p,q,sep="\t")
    for n in (1,2,4,7):
        total=F(0)
        joined=F(0)
        for bits in product((0,1),repeat=n):
            w=T**(2*sum(bits))
            total+=w
            if any(bits):joined+=w
        assert joined/total==1-(1+T**2)**(-n)
        print(f"independent_ribbons={n}",joined/total,sep="\t")
    for length in (2,4,9,32):
        values=[]
        sizes=(length,1,length,1,1)
        for o in MASKS:
            if boundary(o)!=15:continue
            weight=T**sum(k for i,k in enumerate(sizes) if not o>>i&1)
            values.append((all(connected(o,0,z) for z in range(4)),weight))
        odds=sum(w for ok,w in values if ok)/sum(w for ok,w in values if not ok)
        assert odds==2*T**(length-2)/(1+T**(2*length-2))
        print(f"conditioned_positive_L={length}",f"{float(odds):.10g}",sep="\t")


if __name__=="__main__":
    spanning_trees_cube()
    check_support()
    check_ribbons()
