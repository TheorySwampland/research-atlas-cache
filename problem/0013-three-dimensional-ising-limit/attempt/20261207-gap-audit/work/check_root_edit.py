"""Exact rational rooted edits and cumulant budget on a cyclic ferromagnet."""
from fractions import Fraction as Q
from itertools import product
from math import prod

EDGES=((0,1),(1,2),(2,3),(3,0),(1,3),(3,4))
N=5
SPINS=list(product((-1,1),repeat=N))
RATIOS=(Q(3,2),Q(4,3),Q(5,3),Q(3,2),Q(7,4),Q(5,4)) # exp(2J)
F=[sum(Q(i+1,15)*s[i] for i in range(N)) for s in SPINS]
F2=[x*x for x in F]
WEIGHT=[prod(t if s[u]==s[v] else Q(1) for (u,v),t in zip(EDGES,RATIOS)) for s in SPINS]

def moment(prob,vals): return sum((p*x for p,x in zip(prob,vals)),Q())
def product_score(prob,F,root):
    return sum(p*x*s[root] for p,x,s in zip(prob,F,SPINS))
def fourth(prob):
    return 3*moment(prob,F2)**2-moment(prob,[x*x for x in F2])
def law0():
    return tuple(x/sum(WEIGHT) for x in WEIGHT)

def visit(prob,root,cluster,used,rates):
    # Finish one rooted cluster, including the partially tested edge after a soft failure.
    available=[i for i,(u,v) in enumerate(EDGES)
               if rates[i] and i not in used and ((u in cluster)!=(v in cluster))]
    a=product_score(prob,F,root)
    if not available:
        mass=sum(Q(i+1,15) for i in cluster)
        assert a==mass
        assert fourth(prob)>=2*a**4
        return (Q(0),Q(0),2*a**4,1)
    e=available[0];u,v=EDGES[e]
    y=v if u in cluster else u
    alpha=rates[e]
    # Split the first bond dose, making the negative child a genuinely softened live bond.
    if e==0 and rates[e]==1-1/RATIOS[e]: alpha/=2
    sign=[s[root]*s[y] for s in SPINS]
    m=moment(prob,sign); b=product_score(prob,F,y)
    d=b-m*a
    ell=moment(prob,[x*t for x,t in zip(F2,sign)])-moment(prob,F2)*m
    assert 0<=ell<=2*a*d
    q=alpha*(1+m)/2
    assert 0<q<=Q(1,2)
    ts=(1/(1+m),-alpha/(2-alpha*(1+m)))
    chances=(q,1-q)
    moments=[sum(pi*t**k for pi,t in zip(chances,ts)) for k in range(5)]
    cost=3*moments[2]*ell**2
    gain=3*moments[2]*(4*a*a*d*d-ell*ell)+2*(4*a*d**3*moments[3]+d**4*moments[4])
    assert gain>=0 and moments[3]>=0
    out_cost=cost; out_gain=gain; terminal=0; n=0
    child_expect=0
    for opened,(pi,t) in enumerate(zip(chances,ts)):
        yes=(opened==0)
        obs=[alpha*(1+s)/2 if yes else 1-alpha*(1+s)/2 for s in sign]
        child=tuple(w*v/pi for w,v in zip(prob,obs))
        assert product_score(child,F,root)==a+d*t
        assert moment(child,F2)==moment(prob,F2)+ell*t
        next_rate=list(rates)
        next_rate[e]=0 if yes else 1-(1-rates[e])/(1-alpha)
        c,g,mass,nleaf=visit(child,root,cluster|{y} if yes else cluster,
                             used|{e} if not next_rate[e] else used,tuple(next_rate))
        out_cost+=pi*c;out_gain+=pi*g;terminal+=pi*mass;n+=nleaf
        child_expect+=pi*fourth(child)
    assert fourth(prob)==child_expect-cost
    assert terminal-out_cost==2*a**4+out_gain
    return out_cost,out_gain,terminal,n
if __name__=='__main__':
    p=law0();r=0
    cost,gain,end,count=visit(p,r,{r},set(),tuple(1-1/t for t in RATIOS))
    assert fourth(p)>=end-cost
    print('root branches',count,'seed',float(2*product_score(p,F,r)**4),'net gain',float(gain),
          'cost',float(cost),'terminal rigid fourth',float(end),'original fourth',float(fourth(p)))
