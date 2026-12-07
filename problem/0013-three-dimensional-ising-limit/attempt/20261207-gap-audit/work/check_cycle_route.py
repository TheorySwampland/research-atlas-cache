"""Exact cographic route/cut prices and finite-tree magnetic formulas."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial


class Group:
    def __init__(self, edges):
        self.edges=tuple(edges)
        self.vertices=set(v for edge in edges for v in edge)
        self.full=(1<<len(edges))-1
        self.vac=[]
        for mask in range(self.full+1):
            boundary=0
            for i,(a,b) in enumerate(self.edges):
                if mask&(1<<i):
                    boundary^=(1<<a)|(1<<b)
            if not boundary:
                self.vac.append(mask)

    @lru_cache(None)
    def components(self, kept):
        parts=[{v} for v in self.vertices]
        for i,(a,b) in enumerate(self.edges):
            if kept&(1<<i):
                left=next(h for h in parts if a in h)
                right=next(h for h in parts if b in h)
                if left is not right:
                    left.update(right)
                    parts.remove(right)
        return len(parts)

    @lru_cache(None)
    def rank(self, removed):
        return removed.bit_count()-self.components(self.full^removed)+self.components(self.full)

    def validate(self):
        hits=0
        for f in range(self.full+1):
            rank=self.rank(f)
            zero=sum(not v&f for v in self.vac)
            one=sum((v&f)==f for v in self.vac)
            assert Q(zero,len(self.vac))==Q(1,1<<rank)
            assert one in (0,zero)
            hits+=1
        return hits


def route_union(groups, routes):
    total=Q()
    for n in range(1,len(routes)+1):
        for chosen in combinations(routes,n):
            union=[0]*len(groups)
            for row in chosen:
                for j,mark in enumerate(row):
                    union[j]|=mark
            rank=sum(g.rank(f) for g,f in zip(groups,union))
            total+=(-1)**(n+1)*Q(1,1<<rank)
    return total


def exact_rungs():
    # Three two-edge rungs; each of their two steps has two labelled units.
    n=3
    top=tuple(range(n));middle=tuple(range(n,2*n));bottom=tuple(range(2*n,3*n))
    red_edges=list(zip(top,top[1:]))
    blue_edges=list(zip(bottom,bottom[1:]))
    routes=[]
    for high,mid,low in zip(top,middle,bottom):
        routes.append((1<<len(red_edges),1<<len(blue_edges)))
        red_edges.extend([(high,mid)]*2)
        blue_edges.extend([(mid,low)]*2)
    red,blue=Group(red_edges),Group(blue_edges)
    all_pairs=list(product(red.vac,blue.vac))
    obs=sum(any(not(r&mr or b&mb) for mr,mb in routes) for r,b in all_pairs)
    direct=Q(obs,len(all_pairs))
    assert direct==route_union([red,blue],routes)==1-Q(3,4)**n
    print("paired_rung_cycle_reports",len(all_pairs),sep="\t")
    print("single_rung",Q(1,4),"second_moment",Q(n,n+3),"exact_union",direct,sep="\t")
    return red.validate()+blue.validate()


def test_overlap():
    red=Group([(0,1),(1,2),(2,0),(2,3),(3,0),(1,3),(2,3)])
    # First group alone suffices to check dependencies between overlapping tests.
    tests=(1,3,17,37)
    count=0
    for n in range(1,len(tests)+1):
        for pick in combinations(tests,n):
            direct=sum(any(not(v&f) for f in pick) for v in red.vac)
            assert route_union([red],[(f,) for f in pick])==Q(direct,len(red.vac))
            count+=1
    return count,red.validate()


def projected_states(group, kept):
    # Complement components transport odd ends; they do not count as occupied.
    index={v:v for v in group.vertices}
    for e,(u,v) in enumerate(group.edges):
        if not kept & (1<<e):
            a,b=index[u],index[v]
            if a!=b:
                index={w:(a if k==b else k) for w,k in index.items()}
    result=[]
    bits=kept
    while True:
        boundary=0
        for e,(u,v) in enumerate(group.edges):
            if bits&(1<<e):
                boundary^=1<<index[u]
                boundary^=1<<index[v]
        if not boundary: result.append(bits)
        if not bits: break
        bits=(bits-1)&kept
    assert len(result)==1<<group.rank(kept)
    for b in result:
        assert sum((v&kept)==b for v in group.vac)==len(group.vac)//len(result)
    return result


def test_splices():
    red=Group([(0,1),(0,4),(0,4),(1,4),(1,4)])
    blue=Group([(2,3),(2,4),(2,4),(3,4),(3,4)])
    first=(1<<1)|(1<<3)
    both=first|(1<<2)|(1<<4)
    aligned=route_union([red,blue],[(1<<1,1<<1),(1<<3,1<<3)])
    assert aligned==Q(7,16)
    for chosen,expected in [(first,Q(9,16)),(both,Q(49,64))]:
        left=projected_states(red,chosen);right=projected_states(blue,chosen)
        connects=sum(r!=chosen and b!=chosen for r,b in product(left,right))
        actual=Q(connects,len(left)*len(right))
        assert actual==expected
        print('spliced_kept_units',2*chosen.bit_count(),'joint',actual,sep='\t')


def tree_price():
    # e^J=3/2 gives all closed formulas as rationals.
    ex=Q(3,2);ch=(ex+1/ex)/2;t=(ex-1/ex)/(ex+1/ex)
    same=1-1/(ch*(1+ch))
    for m,h in ((3,1),(7,2),(25,1)):
        b=t**(4*h)
        inv=sum(Q(comb(m,k),k+1)*b**k*(1-b)**(m-k) for k in range(m+1))
        assert inv==(1-(1-b)**(m+1))/((m+1)*b)
        # Four explicit leaf-to-root distances on the tree, and the spin four-point.
        T=sum(t**((2*(m+i+h))+(2*(2*m-i+h))) for i in range(m+1))
        u=t**(4*m)+2*t**(6*m)-t**(4*m)
        assert u/T==Q(2,m+1)/b
        assert 2*inv==(u/T)*(1-(1-b)**(m+1))
        print("tree",m,h,"same_source_reconnection",same**m,"u_over_T",u/T,sep="\t")
    # Independent integer-current sum audits the odd+odd zero probability.
    from math import log
    J=log(float(ex))
    odd=[(k,J**k/factorial(k)) for k in range(1,34,2)]
    avg=sum(a*b*2.**(1-k-l) for k,a in odd for l,b in odd)/sum(a for k,a in odd)**2
    assert abs(avg-float(1/(1+ch)))<1e-14
    print("tree_per_bond_true_connection",same,sep="\t")


if __name__=='__main__':
    tested=exact_rungs()
    overlap,additional=test_overlap()
    print("labelled_unit_zero_one_rank_checks",tested+additional,sep="\t")
    print("overlapping_family_union_checks",overlap,sep="\t")
    test_splices()
    tree_price()
