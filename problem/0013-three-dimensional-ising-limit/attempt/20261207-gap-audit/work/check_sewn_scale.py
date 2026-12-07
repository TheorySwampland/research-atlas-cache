"""Exact two-sheet marginalization and sequential edited FK tracing, rational five-site fixture."""
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache

edges=[(0,1),(1,2),(2,3),(3,4),(0,3),(1,4)]
n=5
# unit high-temperature v=e^(2J)-1; two unequal vertical strengths mimic a real cut.
physical=[(u,v,1) for u,v in edges]
second=[(u+n,v+n,1) for u,v in edges]
vertical=[(0,5,1),(2,7,3),(4,9,1)]
partial=second+vertical+[physical[0]]
rest=physical[1:]
root=tuple(range(2*n))

def join(d,u,v):
    a,b=d[u],d[v]
    if a==b:return d
    a,b=min(a,b),max(a,b)
    return tuple(a if x==b else x for x in d)

def activation(d,links,mask):
    weight=1
    for j,(u,v,vv) in enumerate(links):
        if mask>>j&1:
            d=join(d,u,v)
            weight*=vv
    return d,weight

def partition(d):
    total=hit=0
    for mask in range(1<<len(rest)):
        group,w=activation(d,rest,mask)
        w*=2**len(set(group))
        total+=w
        if group[0]==group[4]:hit+=w
    return total,hit

@lru_cache(maxsize=None)
def score(d,j,mode):
    if j==len(rest):return Q(d[0]==d[4])
    u,v,_=rest[j]
    if d[u]==d[v]:return score(d,j+1,mode)
    # Wiring the rest to the opposite endpoint separately bounds the cavity two-point.
    count=lambda i:sum((d[a]==d[i])+(d[b]==d[i]) for a,b,_ in rest[j+1:] if d[a]!=d[b])
    degree=min(count(u),count(v)); c=Q(2**degree-1,2**degree+1)
    if mode==2:
        vertices=set(d)
        def mult(a,b):
            if a==b:return 0
            return sum({d[x],d[y]}=={a,b} for x,y,_ in rest[j+1:])
        def th(n):return Q(2**n-1,2**n+1)
        a,b=d[u],d[v]
        sizes={x:sum(mult(x,y) for y in vertices) for x in vertices}
        direct=mult(a,b)
        factor=th(sizes[a]-direct)*th(sizes[b]-direct)
        wired=(th(direct)+factor)/(1+th(direct)*factor)
        def escape(x,y):
            return th(direct)+sum(th(mult(x,w))*th(sizes[w]-mult(x,w))
                                  for w in vertices-{x,y})
        c=min(wired,escape(a,b),escape(b,a))
        # Cavity spin correlation from exact FK on the remaining multigraph.
        total=hit=0
        for m in range(1<<len(rest[j+1:])):
            sub,weight=activation(d,rest[j+1:],m)
            weight*=2**len(set(sub))
            total+=weight
            if sub[u]==sub[v]:hit+=weight
        assert Q(hit,total)<=c<=th(degree)
    active=Q(1,2) if mode==0 else (1+c)/(3+c)
    return active*score(join(d,u,v),j+1,mode)+(1-active)*score(d,j+1,mode)

@lru_cache(maxsize=None)
def bridge_bound(d):
    """Wire the blocks on both sides of every obligatory edge. Other blocks are bounded by one."""
    all_edges=(1<<len(rest))-1
    full,_=activation(d,rest,all_edges)
    if full[0]!=full[4]:
        return Q(0)
    bound=Q(1)
    for j,(_,_,v) in enumerate(rest):
        without,_=activation(d,rest,all_edges^(1<<j))
        if without[0]!=without[4]:
            bound*=Q(v,v+2)
    return bound


def spin_pair():
    z=two=0
    for spins in product((-1,1),repeat=2*n):
        w=1
        for u,v,vv in partial+rest:
            if spins[u]==spins[v]:w*=1+vv
        z+=w;two+=w*spins[0]*spins[4]
    return Q(two,z)

def main():
    z=t=0;upper=blind=sharp=Q()
    for m in range(1<<len(partial)):
        d,w=activation(root,partial,m)
        # Project to the first layer: discarded isolated second-layer components multiply both sums.
        den,num=partition(d)
        projected=d[:n]
        den1,num1=partition(projected)
        assert Q(num,den)==Q(num1,den1)<=bridge_bound(projected)
        strong,weak=score(projected,0,1),score(projected,0,0)
        precise=score(projected,0,2)
        assert Q(num1,den1)<=strong<=weak and Q(num1,den1)<=precise<=weak
        z+=w*den;t+=w*num
        upper+=w*den*strong;blind+=w*den*weak;sharp+=w*den*precise
    assert Q(t,z)==spin_pair() and Q(t,z)<upper/z<blind/z
    print('two-sheet trace, sharp, degree and blind:',*[float(v/z) for v in (t,sharp,upper,blind)])
    print('all',1<<len(partial),'partial configurations verified')


def check_original_palm():
    """Trace directly on both original spin replicas and all admissible blue-bond states."""
    links = [(0, 1, 1), (2, 3, 2), (0, 2, 1), (1, 3, 1), (1, 2, 2)]
    x = (Q(2,3), Q(1,3), 0, 0)
    y = (0, 0, Q(1,4), Q(3,4))
    nodes = tuple(range(4))

    def components(record):
        return tuple(tuple(i for i in nodes if record[i]==root) for root in sorted(set(record)))

    def magnetic(cluster):
        return sum(x[i] for i in cluster)*sum(y[i] for i in cluster)

    def projected_mass(groups, exterior):
        return sum(x[i]*y[j] for i in exterior for j in exterior if groups[i]==groups[j])

    @lru_cache(maxsize=None)
    def sampled_trace(a, b, cluster):
        domain = tuple(i for i in nodes if i not in cluster)
        color = a[cluster[0]]*b[cluster[0]]
        probabilities = []
        for u,v,vv in links:
            if u in domain and v in domain:
                if a[u]==a[v]:
                    probabilities.append((u,v,Q(vv,1+vv)))
                if b[u]==b[v]:
                    probabilities.append((u+4,v+4,Q(vv,1+vv)))
        for z in domain:
            factors=[1+vv for u,v,vv in links if (u==z and v in cluster) or (v==z and u in cluster)]
            if not factors or a[z]*b[z]==color:
                continue
            exp2j=1
            for f in factors:
                exp2j*=f
            probabilities.append((z,z+4,1-Q(1,exp2j)))
        result=Q()
        for flags in product((False,True),repeat=len(probabilities)):
            groups=tuple(range(8))
            weight=Q(1)
            for (u,v,p),flag in zip(probabilities,flags):
                if flag:
                    groups=join(groups,u,v)
                weight*=p if flag else 1-p
            result+=weight*projected_mass(groups,domain)
        return result

    z=g=b2=sewn=unweighted=Q()
    positive_weight=Q()
    for a in product((-1,1),repeat=4):
        for b in product((-1,1),repeat=4):
            possible=[]
            multiplicity=1
            for u,v,vv in links:
                matches=(a[u]==a[v])+(b[u]==b[v])
                if matches==2:
                    possible.append((u,v,(1+vv)**2-1))
                elif matches==1:
                    multiplicity*=1+vv
            for mask in range(1<<len(possible)):
                groups,weight=activation(nodes,possible,mask)
                weight*=multiplicity
                masses=[(cluster,magnetic(cluster)) for cluster in components(groups) if magnetic(cluster)]
                s=sum(mass for cluster,mass in masses)
                z+=weight
                if not s:
                    continue
                positive_weight+=weight
                g+=weight*s
                b2+=weight*(s*s-sum(mass**2 for cluster,mass in masses))
                # Selecting K with probability a_K/S gives this sample's mean Palm score divided by S.
                score=sum(mass*sampled_trace(a,b,cluster) for cluster,mass in masses)
                sewn+=weight*score
                unweighted+=weight*score/s
    assert b2==sewn
    assert unweighted/positive_weight!=sewn/g
    print('original Palm r, missing-S variant:',float(b2*z/g**2),float(unweighted/positive_weight*z/g))


if __name__=='__main__':
    main()
    check_original_palm()
