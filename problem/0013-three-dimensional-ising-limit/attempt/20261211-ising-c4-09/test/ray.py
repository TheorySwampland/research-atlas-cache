"""Numerical falsification attempts for two even-cumulant comparisons."""
import argparse
import numpy as np
from math import factorial


def cumulant(y,p,jmax):
    y=y-p@y
    m=np.array([p@(y**j) for j in range(jmax+1)])
    m/=np.array([float(factorial(j)) for j in range(jmax+1)])
    d=np.zeros(jmax+1)
    for i in range(2,jmax+1):
        d[i]=i*m[i]-d[1:i]@m[i-1:0:-1]
    return d[2::2] * (-1)**np.arange(jmax//2)


def check(n,rng,steps,order):
    x = (((np.arange(2**n)[:,None] >> np.arange(n)) & 1)*2.-1.)
    worst=0.
    for i in range(steps):
        J=np.triu((rng.random((n,n))<rng.uniform(.2,1))*rng.exponential(.4,(n,n)),1)
        u=((x@J)*x).sum(1)
        p=np.exp(u-u.max())
        p/=p.sum()
        h=rng.standard_normal(n)*10.**rng.uniform(-1.5,.8)
        q=p*np.exp(x@h)
        q/=q.sum()
        f=rng.exponential(1,n)**rng.uniform(.2,2.)
        f*=rng.choice([.0,1.],n,p=[.25,.75])
        if f.sum()<=0: continue
        f/=np.linalg.norm(f)
        y=x@f
        c0=cumulant(y,p,order)
        ch=cumulant(y,q,order)
        ratio=abs(ch)/(c0+1.e-14)
        worst=max(worst,ratio.max())
        if np.any(abs(ch)>c0*(1+1.e-7)+1.e-12):
            print("Recheck", n,i,c0,ch,dict(J=J.tolist(),h=h.tolist(),f=f.tolist()),flush=True)
            return False
    print("no flag", n,steps,worst,flush=True)
    return True


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument('--seed',type=int,default=9076189)
    parser.add_argument('--steps',type=int,default=1000)
    parser.add_argument('--size',type=int,default=8)
    parser.add_argument('--order',type=int,default=12)
    args=parser.parse_args()
    rng=np.random.default_rng(args.seed)
    for n in range(2,args.size+1):
        if not check(n,rng,args.steps,args.order): break
