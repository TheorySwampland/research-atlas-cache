"""Probe root-angle partial sums and even cumulants on small Ising graphs."""
from math import factorial

import numpy as np


def cumulant(x, p, order):
    moment = (x[:, None] ** np.arange(order + 1)).T @ p
    moment /= np.array([factorial(i) for i in range(order + 1)])[:, None]
    derivative = np.empty_like(moment)
    derivative[0, :] = 0
    for i in range(1, order+1):
        derivative[i, :] = i*moment[i] - (moment[1:i] * derivative[i-1:0:-1]).sum(0)
    return derivative[2::2, :]


def angle(integer, p):
    weight = np.bincount(integer, weights=p)
    root = np.roots(weight)
    r = (np.angle(root) % (2*np.pi)) / 2
    return np.cumsum(np.sort(r))


def run():
    rng = np.random.default_rng(65925)
    bad_angle = False
    for n in range(3, 10):
        X = 2 * (np.arange(2**n)[:, None] >> np.arange(n) & 1) - 1.
        for step in range(4000):
            J = np.triu((rng.random((n,n))<rng.uniform(.3,1)) * rng.exponential(.5,(n,n)),1)
            h = rng.normal(0, rng.lognormal(-1,.9), n)
            field = np.stack((np.zeros(n),h), axis=1)
            logw = ((X @ J)*X).sum(1)[:,None] + X @ field
            p = np.exp(logw - logw.max(axis=0)[None,:])
            p /= p.sum(axis=0)
            if not bad_angle:
                integer = rng.integers(1,4,n)
                j = ((X+1)@integer/2).astype(int)
                a, b = (angle(j, pp) for pp in p.T)
                if min(b-a) < -1.e-6:
                    print("angle",n,step,a,b,integer,h,J,flush=True)
                    bad_angle = True
            v = rng.lognormal(.1,rng.uniform(.1,2),n)
            v /= v.sum()
            T = np.abs(cumulant(X@v,p,16))
            if np.any(T[:,1] > T[:,0]*(1+1.e-5) + 1.e-13):
                print("cumulant",n,step,T,v,h,J,flush=True)
                return
        print("passed",n,flush=True)


if __name__ == "__main__":
    run()
