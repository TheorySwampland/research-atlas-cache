"""Exact finite checks of event comparison, thinning and odd-based magnetic replay."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from check_root_hit_supply import close, graph, graphs, reach, rho

b=2*rho-rho*rho
def subsets(s):
    t=s
    while True:
        yield t
        if not t:break
        t=(t-1)&s

@lru_cache(None)
def law(o,p):
    outside=15^o
    return tuple((o|t,p**t.bit_count()*(1-p)**((outside^t).bit_count())) for t in subsets(outside))

def finite_comparison():
    # Every monotone event on four bonds, independently of any connectivity reduction.
    count=0
    for event in range(1<<16):
        if any(event>>k&1 and not (event>>(k|1<<e)&1) for k in range(16) for e in range(4)):continue
        count+=1
        h=lambda p: sum(w for mask,w in law(0,p) if event>>mask&1)
        assert h(b*b)<=h(b)**2
    assert count==168
    print('168 monotone four-edge events satisfy h(b^2) <= h(b)^2 exactly')

def mixed_deletion(vac,reports,G):
    # Two different probabilities, on opposite sides of the physical rate.
    # A common odd graph is retained in both trials.
    from collections import Counter
    vacuum=Counter()
    for (odd,_),w in vac.items():vacuum[odd]+=w
    ps=(rho/2,b)
    @lru_cache(None)
    def hitlaw(o,p,S):
        out=Counter()
        for s,w in law(o,p):out[close(s,S)]+=w
        return out
    @lru_cache(None)
    def nohit(x,o,p,S):
        return sum(w for K,w in hitlaw(o,p,S).items() if not K>>x&1)
    def deleted(o,S,T):
        return sum(w*z*graphs[K|L][2] for K,w in hitlaw(o,ps[0],S).items()
                             for L,z in hitlaw(o,ps[1],T).items())/G
    for S,T in product(range(16),repeat=2):
        gold=sum(w*nohit(x,o,ps[0],S)*nohit(x,o,ps[1],T) for (x,o),w in reports.items())
        rhs=sum(w*deleted(o,S,T) for o,w in vacuum.items())
        assert gold==rhs
    left=sum(w*z*nohit(y,o|v,ps[0],1<<x)*nohit(y,o|v,ps[1],1<<x)
             for (x,o),w in reports.items() for (y,v),z in reports.items())
    right=sum(w*z*deleted(o|v,1<<x,1<<x) for (x,o),w in reports.items() for v,z in vacuum.items())
    assert left==right
    print('256 mixed-site single-vacuum voids and joint complete-four-terminal void exact')

def run():
    finite_comparison()
    for k in (1,2,4):
        q=1-(1-b)**k
        for odds in range(16):
            measure=defaultdict(F)
            for expanded,w in law(odds,q):
                extra=expanded^odds
                for kept in subsets(extra):
                    p=(rho/q)**kept.bit_count()*(1-rho/q)**((extra^kept).bit_count())
                    measure[kept|odds]+=w*p
            assert measure==dict(law(odds,rho))
    print('48 coloured replay-union and thinning identities for K=1,2,4')
    vac,src,G=graph()
    reports=defaultdict(F)
    native=defaultdict(F)
    for (x,o,s),mass in src.items():
        reports[x,o]+=mass/G
        native[x,s]+=mass/G
    mixed_deletion(vac,reports,G)
    truth=sum(wa*wb for (x,s),wa in native.items() for (y,t),wb in native.items() if reach[s|t][x]>>y&1)
    zero=mass=second=credit=0
    for (x,o),wa in reports.items():
        for (y,v),wb in reports.items():
            q=wa*wb
            odd=o|v
            if reach[odd][x]>>y&1:
                zero+=q;credit+=q;continue
            low=sum(w for mask,w in law(odd,b*b) if reach[mask][x]>>y&1)
            mass+=q*low;second+=q*low*low
            upper=1-(1-b)**2
            for mask,w in law(odd,upper):
                if not reach[mask][x]>>y&1:continue
                steps=min(t.bit_count() for t in subsets(odd^mask) if reach[odd|t][x]>>y&1)
                credit+=q*w*(b/upper)**steps
    # theta=1/2 for this independently chosen low rate b^2.
    assert (truth-zero)**2*second>=mass**3 and credit<=truth
    print('native magnetic Q(C)=',truth,'odd=',zero,'union path lower=',credit)
    print('quenched entropy moment bound at low=b^2:',float(zero+(mass**3/second)**.5),'<=',float(truth))
if __name__=='__main__':run()
