"""Exact rational checks for the rooted two-point defect and an ordinary FK cut."""
import itertools
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache


# e**J=a/b. Different edge couplings, one four-cycle, and two pendant sites.
EDGES = ((0,1,5,4),(1,2,4,3),(2,3,3,2),(3,4,7,5),(4,5,6,5),(1,4,5,3))
N = 6
FULL = (1<<N)-1
X = {0:Q(1,3),5:Q(2,3)}
Y = {1:Q(2,5),4:Q(3,5)}
F = {i:X.get(i,0)+Y.get(i,0) for i in range(N)}


def mask_points(mask):
    return [i for i in range(N) if mask >> i & 1]


@cache
def components(open_edges, sites=FULL):
    remaining = set(mask_points(sites))
    neighbors = {i:set() for i in remaining}
    for j,(u,v,_,_) in enumerate(EDGES):
        if open_edges >> j & 1 and u in remaining and v in remaining:
            neighbors[u].add(v)
            neighbors[v].add(u)
    parts = []
    while remaining:
        start = remaining.pop()
        stack, part = [start], 1<<start
        while stack:
            adjacent = neighbors[stack.pop()].intersection(remaining)
            for v in adjacent: part |= 1<<v
            stack.extend(adjacent)
            remaining.difference_update(adjacent)
        parts.append(part)
    return tuple(parts)


@cache
def spin_fourier(sites):
    # All normalized spin moments, using integer Boltzmann weights and a Walsh transform.
    weights = []
    for spin in range(1<<N):
        value=1
        for u,v,a,b in EDGES:
            if sites>>u&1 and sites>>v&1:
                value *= b*b if ((spin>>u)^(spin>>v))&1 else a*a
        weights.append(value)
    for i in range(N):
        for spin in range(1<<N):
            if spin>>i&1: continue
            other=spin^(1<<i)
            left,right=weights[spin],weights[other]
            weights[spin],weights[other]=left+right,left-right
    return tuple(Q(x,weights[0]) for x in weights)


def moment(*sites):
    parity=0
    for i in sites: parity ^= 1<<i
    return spin_fourier(FULL)[parity]


@cache
def g(domain,z,w):
    # An endpoint in the deleted set gives zero, even if z==w.
    if not (domain>>z&1 and domain>>w&1): return Q(0)
    return spin_fourier(domain)[(1<<z)^(1<<w)]


def four_defect(x,y,z,w):
    return (moment(x,y)*moment(z,w)+moment(x,z)*moment(y,w)
            +moment(x,w)*moment(y,z)-moment(x,y,z,w))


def single_current():
    cases=defaultdict(lambda:defaultdict(int))
    for status in itertools.product(range(3),repeat=len(EDGES)):
        odd=opened=0
        value=1
        for j,((u,v,a,b),state) in enumerate(zip(EDGES,status)):
            # Empty, strictly positive even, and odd current weights; common denominator 2ab.
            value *= (2*a*b,(a-b)**2,a*a-b*b)[state]
            if state: opened |= 1<<j
            if state==2: odd ^= (1<<u)^(1<<v)
        cases[odd][opened] += value
    return cases


def root_laws():
    one=single_current()
    laws={}
    tested=0
    for x,y in itertools.combinations_with_replacement(range(N),2):
        totals=defaultdict(int)
        for red,rw in one[(1<<x)^(1<<y)].items():
            for blue,bw in one[0].items():
                root=next(part for part in components(red|blue) if part>>x&1)
                assert root>>y&1
                totals[root]+=rw*bw
        norm=sum(totals.values())
        law={k:Q(v,norm) for k,v in totals.items()}
        laws[x,y]=laws[y,x]=law
        for z,w in itertools.combinations_with_replacement(range(N),2):
            base=moment(z,w)
            mean=sum(p*(base-g(FULL^k,z,w)) for k,p in law.items())
            second=sum(p*(base-g(FULL^k,z,w))**2 for k,p in law.items())
            both=sum(p for k,p in law.items() if k>>z&1 and k>>w&1)
            assert 2*moment(x,y)*mean==four_defect(x,y,z,w)
            assert moment(x,y)*(both+second)==base*(
                moment(x,z)*moment(y,w)+moment(x,w)*moment(y,z))
            tested+=1
    print("exact singleton source/root identities:",tested,"including coincident endpoints")
    return laws


def linear_pair(a,b,domain=FULL):
    return sum(wa*wb*g(domain,i,j) for i,wa in a.items() for j,wb in b.items())


def inverse_times_one(indices):
    m=len(indices)
    a=[[moment(i,j) for j in indices]+[Q(1)] for i in indices]
    for k in range(m):
        divisor=a[k][k]
        assert divisor>0
        a[k]=[v/divisor for v in a[k]]
        for j in range(m):
            if j!=k:
                factor=a[j][k]
                a[j]=[x-factor*y for x,y in zip(a[j],a[k])]
    return [row[-1] for row in a]


@cache
def capacity(sites):
    # Maximize (sum h)^2/(h G h) over nonnegative charges on the site set.
    best=Q(0)
    face=sites
    while face:
        weights=inverse_times_one(mask_points(face))
        if all(v>=0 for v in weights): best=max(best,sum(weights))
        face=(face-1)&sites
    return best


def check_capacity(laws):
    var=linear_pair(F,F)
    gxy=linear_pair(X,Y)
    root=defaultdict(Q)
    for x,wx in X.items():
        for y,wy in Y.items():
            for k,p in laws[x,y].items():
                root[k]+=wx*wy*moment(x,y)*p/gxy
    assert sum(root.values())==1
    hit={s:sum(p for k,p in root.items() if k&s) for s in range(1<<N)}
    ax={i:linear_pair(X,{i:1}) for i in range(N)}
    by={i:linear_pair(Y,{i:1}) for i in range(N)}
    first=min(ax[i]*by[i]/gxy for i in range(N))
    second=max((ax[i]*by[j]+ax[j]*by[i])/gxy for i in range(N) for j in range(N))
    coeff=first**2/second
    for s in hit: assert hit[s]>=coeff*capacity(s)

    eps=Q(1,8)
    cap_tot=hit_tot=norm=Q(0)
    for mask in range(1<<len(EDGES)):
        parts=components(mask)
        weight=2**len(parts)
        for j,(_,_,a,b) in enumerate(EDGES):
            weight*=a*a-b*b if mask>>j&1 else b*b
        cuts=0
        for part in parts:
            for z in mask_points(part):
                daughters=components(mask,part^(1<<z))
                masses=[sum(X.get(i,0) for i in mask_points(c)) for c in daughters]
                if sum(m*m>=eps**2*var for m in masses)>=2: cuts|=1<<z
        hit_tot+=weight*hit[cuts];cap_tot+=weight*capacity(cuts);norm+=weight
    joint_hit=hit_tot/norm;mean_cap=cap_tot/norm
    defect=sum(p*(linear_pair(X,X)-linear_pair(X,X,FULL^k)) for k,p in root.items())
    mix=sum(wx*wy*wz*ww*four_defect(x,y,z,w) for x,wx in X.items()
            for y,wy in Y.items() for z,wz in X.items() for w,ww in X.items())
    assert mean_cap>0 and joint_hit>=coeff*mean_cap
    assert defect==mix/(2*gxy) and defect>=2*eps**2*var*joint_hit
    print("weighted G(X,Y), V(X+Y), expected cap, joint hit:",
          *(f"{float(q):.10f}" for q in (gxy,var,mean_cap,joint_hit)))
    print("root variance loss >= FK cut lower bound:",
          f"{float(defect):.10f} >= {float(2*eps**2*var*joint_hit):.10f}")
    print("joint hit >= capacity lower bound:",
          f"{float(joint_hit):.10f} >= {float(coeff*mean_cap):.10f}")


if __name__=="__main__":
    check_capacity(root_laws())
