"""Floating-point counterexample search for the extrapolated covariance estimate."""
import argparse
import numpy as np


def check(n, rng, steps):
    x = (((np.arange(2**n)[:,None] >> np.arange(n)) & 1)*2.-1.)
    worst = 0.
    for i in range(steps):
        J = np.triu((rng.random((n,n)) < rng.uniform(.1,1.)) * rng.exponential(.5,(n,n)),1)
        u = ((x@J)*x).sum(1)
        p = np.exp(u-u.max())
        p /= p.sum()
        g0 = (x.T*p)@x
        if g0.min()<1.e-8: continue
        h = rng.normal(0,1,n)*rng.uniform(.01,2.5)
        h *= (rng.random(n) < rng.uniform(.05,1))
        q = p*np.exp(x@h)
        q /= q.sum()
        y = x-q@x
        v = (y.T*q)@y
        t = ((y.T*q)@(y[:,:,None]*y[:,None,:]).reshape(len(y),-1)).reshape(n,n,n)
        lhs = t*t
        rhs = 4*v[:,:,None]*v[:,None,:]*(g0-v)
        err = (lhs-rhs)
        if err.max()>5.e-12 and np.max(err/(rhs+1.e-14))>1.e-5:
            k = np.unravel_index(err.argmax(),err.shape)
            print("Check separately",n,i,k,lhs[k],rhs[k],dict(J=J.tolist(),h=h.tolist()),flush=True)
            return False
        worst = max(worst,err.max())
    print("pass", n, steps, worst, flush=True)
    return True


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument('--seed',type=int,default=20261212)
    parser.add_argument('--steps',type=int,default=5000)
    parser.add_argument('--size',type=int,default=10)
    args=parser.parse_args()
    rng=np.random.default_rng(args.seed)
    for n in range(2,args.size+1):
        if not check(n,rng,args.steps): break
