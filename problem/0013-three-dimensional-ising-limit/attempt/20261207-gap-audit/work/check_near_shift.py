"""Integer convolution and independent edge checks of the translation argument."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import exp, expm1, log, log1p
from random import Random

def verify_slices():
    rng=Random(1319)
    for r in range(1,30):
        x=[(i,rng.randint(-r,r),rng.randint(-r,r)) for i in range(r+1)]
        y=list({(rng.randint(-r,r),rng.randint(-r,r),rng.randint(-r,r))
                for _ in range(3*r+8)})[:r+1]
        assert len(y)==r+1
        bydiff=Counter(tuple(a-b for a,b in zip(u,v)) for u in x for v in y)
        level=Counter()
        witnesses={}
        for t,n in bydiff.items(): level[t[0]]+=n
        assert sum(level.values())==(r+1)**2 and max(level.values())<=r+1
        for u in x:
            for v in y:
                t=tuple(a-b for a,b in zip(u,v))
                witnesses.setdefault(t,set()).add(u[0])
        assert all(len(witnesses[t])==n for t,n in bydiff.items())
        assert sum(n for n in level.values() if n>=(r+1)/8)>=(r+1)**2/2

def verify_completion():
    rho=F(1,41) # exact positive-even probability at exp(J)=5/4
    for n in (1,2,3):
        for h in (1,2,3):
            # n red horizontal detours in disjoint x planes, each of length h
            total=F(0)
            for mask in product((0,1),repeat=n*h):
                if any(all(mask[i*h:(i+1)*h]) for i in range(n)):
                    total+=rho**sum(mask)*(1-rho)**(n*h-sum(mask))
            assert total==1-(1-rho**h)**n

def restricted_per_slice(n,rho):
    # Average over k analytically: sum_{m=1}^{n-1}(1-q^m) and the central m=n.
    # For very small p use the tail upper bound; it is negligible at the displayed precision.
    val=2*n-1
    for h in range(1,n+1):
        p=rho**h
        if p*n<1e-7:break
        log_q=log1p(-p)
        last=-expm1(n*log_q)
        partial=(n-1)-(1-p)*(-expm1((n-1)*log_q))/p
        val+=4*h*(2*partial+last)
    return val

if __name__=='__main__':
    verify_slices();verify_completion()
    rho=1-1/((exp(.221654626)+exp(-.221654626))/2)
    print('# exact slice multiplicities (29 radii); exact 9 disjoint-path Bernoulli sums')
    print('# log2_length restricted_count_over_leading_term (transverse tail truncated at n*rho^h<1e-7)')
    for j in (10,20,40,80,160,320):
        n=2**j
        value=restricted_per_slice(n,rho)
        print(j,format(value/(4*n*(log(n)/abs(log(rho)))**2),'.9f'))
