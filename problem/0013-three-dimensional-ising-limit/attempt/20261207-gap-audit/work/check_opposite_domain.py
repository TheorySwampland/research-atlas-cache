"""Rational checks for complete odd graphs and rooted source-removal reports."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

N=4
E=((0,1),(1,2),(2,3),(0,3),(0,2))
M=len(E)
VE=(1<<M)-1
VV=(1<<N)-1
T=F(5,13)
DOUBLE=2*T/(1+T*T)
f=tuple(F(j,11) for j in (1,2,3,5))


def src(a,b):
    return (1<<a)^(1<<b)


def sub_edges(vertices):
    return sum(1<<i for i,(x,y) in enumerate(E) if vertices>>x&1 and vertices>>y&1)


@lru_cache(None)
def boundary(bits):
    p=0
    for i,(x,y) in enumerate(E):
        if bits>>i&1:p ^= src(x,y)
    return p


@lru_cache(None)
def parity(vertices,defects,parameter):
    edges=sub_edges(vertices)
    return tuple((bits,parameter**bits.bit_count()) for bits in range(1<<M)
                 if not (bits & ~edges) and boundary(bits)==defects)


@lru_cache(None)
def z(vertices,defects,parameter):
    return sum(v for _,v in parity(vertices,defects,parameter))


@lru_cache(None)
def corr(vertices,a,b):
    if not(vertices>>a&1 and vertices>>b&1):return F(0)
    return z(vertices,src(a,b),T)/z(vertices,0,T)


@lru_cache(None)
def cluster(edges,x):
    used = 1<<x
    while True:
        old=used
        for i,(u,v) in enumerate(E):
            if edges>>i&1 and (used>>u&1 or used>>v&1):used |= (1<<u)|(1<<v)
        if used==old:return used


@lru_cache(None)
def sprinkled(mask):
    # Conditional on the odd graphs, an edge even in both colors is physically open
    # with probability tanh(J)^2 in the union.
    missing=VE^mask
    result=[]
    for extra in range(1<<M):
        if extra & ~missing:continue
        p=(T*T)**extra.bit_count()*(1-T*T)**(missing.bit_count()-extra.bit_count())
        result.append((mask|extra,p))
    return result


def environment():
    # Enumerate the original TWO independent zero-field spin configurations.
    freq=Counter()
    for spin in product((-1,1),repeat=N):
        p=F(1)
        for u,v in E:p*=1+T*spin[u]*spin[v]
        for other in product((-1,1),repeat=N):
            q=F(1)
            for u,v in E:q*=1+T*other[u]*other[v]
            plus=sum(1<<u for u in range(N) if spin[u]==other[u])
            freq[plus]+=p*q
    den=sum(freq.values())
    return {v:x/den for v,x in freq.items()}


def main():
    vacuum=z(VV,0,T)
    variance=sum(f[a]*f[b]*corr(VV,a,b) for a,b in product(range(N),repeat=2))
    real_o,real_k,generated_o,decoupled_k=Counter(),Counter(),Counter(),Counter()
    cross_total=F(0)
    for a,b,c,d in product(range(N),repeat=4):
        p=f[a]*f[b]*f[c]*f[d]/(variance*variance*vacuum*vacuum)
        for (r,wr),(s,ws) in product(parity(VV,src(a,b),T),parity(VV,src(c,d),T)):
            odd=r^s
            for material,wm in sprinkled(r|s):
                mass=p*wr*ws*wm
                k=cluster(material,a)
                if k>>c&1:
                    cross_total+=mass
                else:
                    real_o[a,b,c,d,odd]+=mass
                    real_k[a,b,c,d,k,cluster(odd,a)]+=mass
    for a,b in product(range(N),repeat=2):
        p=f[a]*f[b]/(variance*vacuum*vacuum)
        for (r,wr),(v,wv) in product(parity(VV,src(a,b),T),parity(VV,0,T)):
            for material,wm in sprinkled(r|v):
                k=cluster(material,a)
                s=cluster(r^v,a)
                for c,d in product(range(N),repeat=2):
                    g=corr(VV^k,c,d)
                    if g:
                        decoupled_k[a,b,c,d,k,s]+=p*wr*wv*wm*f[c]*f[d]*g/variance
    assert real_k==decoupled_k
    env=environment()
    mass_w=F(0)
    for plus,p_eta in env.items():
        minus=VV^plus
        zg=z(plus,0,DOUBLE)*z(minus,0,DOUBLE)
        for a,b,c,d in product(range(N),repeat=4):
            if not all(plus>>u&1 for u in (a,b)) or not all(minus>>u&1 for u in (c,d)):continue
            coeff=4*p_eta*f[a]*f[b]*f[c]*f[d]/(variance*variance*zg)
            for (r,wr),(s,ws) in product(parity(plus,src(a,b),DOUBLE),parity(minus,src(c,d),DOUBLE)):
                generated_o[a,b,c,d,r|s]+=coeff*wr*ws
                mass_w+=coeff*wr*ws
    assert generated_o==real_o
    assert sum(real_k.values())==mass_w==1-cross_total
    print('metric\tvalue')
    print('overlap_environments',len(env),sep='\t')
    print('source_removal_nonzero_rooted_reports',len(real_k),sep='\t')
    print('opposite_domain_nonzero_marked_odd_reports',len(real_o),sep='\t')
    print('original_variance',variance,sep='\t')
    print('original_full_connection',cross_total,sep='\t')
    print('opposite_domain_weight',mass_w,sep='\t')


if __name__=='__main__':
    main()
