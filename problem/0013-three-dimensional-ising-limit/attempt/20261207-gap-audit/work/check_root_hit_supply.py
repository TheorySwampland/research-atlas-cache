"""Exact labelled current sums, including partial even reveals, on a four-site free square."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb,prod

edges=[(0,1),(0,2),(1,3),(2,3)]
V=range(4);full=15;sites=[1,2,3,1]
rho=F(1,41) # e^J=5/4

def root(e,a):
    s=1<<a
    while True:
        old=s
        for i,(u,v) in enumerate(edges):
            pair=(1<<u)|(1<<v)
            if e>>i&1 and s&pair:s|=pair
        if s==old:return s
def close(e,S):
    return sum(1<<v for v in V if root(e,v)&S)
reach=[[root(e,a) for a in V] for e in range(16)]

def graph(remove=0):
    free=[i for i,(v,w) in enumerate(edges) if not remove>>v&1 and not remove>>w&1]
    state=defaultdict(list)
    for labels in product((0,1,2),repeat=len(free)):
        snd=odd=s=0;weight=1
        for i,z in zip(free,labels):
            u,v=edges[i];weight*=(40,1,9)[z]
            if z:s|=1<<i
            if z==2:odd|=1<<i;snd^=(1<<u)|(1<<v)
        state[snd].append((odd,s,weight))
    z=sum(w for _,_,w in state[0]);vac=defaultdict(F);source=defaultdict(F)
    for odd,s,w in state[0]:vac[odd,s]+=F(w,z)
    for a,b in product(V,repeat=2):
        if remove&(1<<a|1<<b):continue
        for odd,s,w in state[(1<<a)^(1<<b)]:
            source[a,odd,s]+=F(sites[a]*sites[b]*w,z)
    return vac,source,sum(source.values())
vac,src,G=graph()
graphs=[graph(i) for i in range(16)]

def thinning(odd,s,l):
    E=s^odd;t=E
    while True:
        yield odd|t,l**t.bit_count()*(1-l)**((t^E).bit_count())
        if not t:break
        t=(t-1)&E

def law(l):
    source=defaultdict(F);vacuum=defaultdict(F)
    for (a,odd,s),w in src.items():
        for g,p in thinning(odd,s,l):
            if p:source[a,reach[g][a],s]+=w*p/G
    for (odd,s),w in vac.items():
        for g,p in thinning(odd,s,l):vacuum[g]+=w*p
    assert sum(source.values())==sum(vacuum.values())==1
    return source,vacuum

def tests(l):
    source,vacuum=law(l)
    roots=defaultdict(F)
    for (a,A,s),w in source.items():roots[A]+=w
    psi=[]
    for S in range(16):
        avoided=sum(w for A,w in roots.items() if A&S==0)
        erased=sum(w*graphs[close(g,S)][2] for g,w in vacuum.items())/G
        assert avoided==erased
        psi.append(erased)
    for S in range(16):
        # Inclusion/exclusion on independent Bernoulli traps: all size coefficients.
        for k in range(5):
            coefficient=sum(psi[S|R]*comb(R.bit_count(),k+R.bit_count()-4)*(-1)**(k+R.bit_count()-4)
                for R in range(16) if 0<=k+R.bit_count()-4<=R.bit_count())
            assert coefficient==sum(w for A,w in roots.items() if A.bit_count()==k and not A&S)
    # Reconstruct size-weighted moments from the void polynomial, without using source supports.
    cells=(3,12)
    def weighted_void(S,j):
        value=F()
        for k in range(5):
            coefficient=sum(psi[S|R]*comb(R.bit_count(),k+R.bit_count()-4)*(-1)**(k+R.bit_count()-4)
                for R in range(16) if 0<=k+R.bit_count()-4<=R.bit_count())
            value+=coefficient/F(1+k)**j
        return value
    for m in (1,2):
        b1,b2=weighted_void(0,1),weighted_void(0,2)
        one=sum((b1-weighted_void(D,1))**2 for D in cells) -(m-1)*b1*b1
        two=sum((b2-weighted_void(D,2)-weighted_void(E,2)+weighted_void(D|E,2))**2
                for D in cells for E in cells)
        two+= -2*(m-1)*sum((b2-weighted_void(D,2))**2 for D in cells)+(m-1)**2*b2*b2
        target=first=second=F()
        for A,wa in roots.items():
            for B,wb in roots.items():
                count=sum(bool(A&D) and bool(B&D) for D in cells)
                v=F(count-m+1,(1+A.bit_count())*(1+B.bit_count()))
                first+=wa*wb*v;second+=wa*wb*v*v;target+=wa*wb*(count>=m)
        assert first==one and second==two and max(0,one)**2<=target*two
    tau=(1-l)*rho/(1-l*rho)
    tally=defaultdict(lambda:[0,0,0])
    for (a,A,s),wa in source.items():
        for (b,B,t),wb in source.items():
            p=wa*wb;v=tally[A,B];v[0]+=p
            if reach[s|t][a]&(1<<b):v[1]+=p
            if reach[s][a]&reach[t][b]:v[2]+=p
    total=credit=0
    for (A,B),(w,c,d) in tally.items():
        # Two disjoint row cells, shortest internal walk of length 0 or 1.
        fu=fd=F(1)
        for cell in (3,12):
            if A&B&cell:fu=fd=0
            elif A&cell and B&cell:fu*=1-(2*tau-tau*tau);fd*=1-(2*tau-tau*tau)
        assert c>=w*(1-fu) and d>=w*(1-fd)
        # Whole square as one cell allows a two-edge corridor.
        ell=min((x%2!=y%2)+(x//2!=y//2) for x in V if A>>x&1 for y in V if B>>y&1)
        assert c>=w*(2*tau-tau*tau)**ell
        assert d>=w*(1+ell*(1-tau))*tau**ell
        total+=c;credit+=w*(1-fu)
    print(f'lambda={l}: 16 voids, 80 size-coefficients, {len(tally)} paired reports, row-price={credit}, Q(C)={total}')
    if l==1:
        for A,wa in roots.items():
            ext=graphs[A][0]
            cumulative=sum(u*v*graphs[close(g|t,A)][2]
                for (_,g),u in vac.items() for (_,t),v in ext.items())
            true=sum(c for (a,b),(_,c,_) in tally.items() if a==A)
            assert true==wa*(1-cumulative/G)
        print(f'{len(roots)} fixed-first-root full deficit identities, without enumerating any integer cutoff')
def heat_test():
    spins=list(product((-1,1),repeat=4))
    weights=[prod(25 if s[a]==s[b] else 16 for a,b in edges) for s in spins]
    z=sum(weights)
    for e,(a,b) in enumerate(edges):
        corr=F(sum(w*s[a]*s[b] for s,w in zip(spins,weights)),z)
        mixed=F(sum(w*s[a]*s[b]*sum(f*v for f,v in zip(sites,s))**2
                    for s,w in zip(spins,weights)),z)
        p=sum(w for (x,odd,s),w in src.items() if (s>>e)&1 and (reach[s][x]>>a)&1)/G
        assert 0<=(mixed/G-corr)<=(9-corr)*p
    print('4 single-edge thermal bounds verified by independent spin and current sums')
if __name__=='__main__':
    heat_test()
    for x in (F(0),F(1,2),F(1)):tests(x)
