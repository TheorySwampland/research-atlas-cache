"""Finite exploratory search on positive root normals. Checks have no certifying role."""
from itertools import product
import argparse
import numpy as np


def sample_graph(rng, n):
    c = rng.exponential(rng.uniform(.03, 1.), (n, n))
    c *= rng.random((n,n)) < rng.random()
    c += .001 * rng.random((n,n))
    return np.tril(c, -1) + np.tril(c, -1).T


def normals(j, rng, batch, n):
    spin = np.array(list(product((-1,1),repeat=n-1)))
    pm = np.exp(.5*((spin@j[1:,1:])*spin).sum(axis=1) + spin @ j[0,1:])
    pm /= pm.sum()
    def lift(w):
        exp = np.exp(1j*w@spin.T)*pm
        a = exp.sum(axis=-1)
        t = np.mod(np.pi/2-np.angle(a),np.pi)
        b = exp@spin / a[...,None]
        s = np.concatenate((t[...,None], w),axis=-1)
        m = np.concatenate((np.ones_like(t)[...,None], b.real), axis=-1)
        return s, m, abs(a)
    v=np.zeros((batch,n))
    design=np.column_stack([np.ones(len(spin)),spin])
    order=rng.random((batch,n)).argsort(axis=1)
    ids=np.arange(batch)
    for i in range(n):
        k=order[:,i]
        phase=v@design.T
        rv=np.cos(phase)@pm
        iv=(np.sin(phase)*design.T[k])@pm
        extra=np.arctan2(rv,iv)
        if i+1<n:
            extra *= rng.uniform(.01,.85,batch) * (rng.random(batch)<.63)
        v[ids,k] += extra
    w = rng.random((batch,n-1))*np.pi
    w *= rng.random((batch,n-1)) < .85
    s,m,a = lift(w)
    ratio = (m @ v.T) / (s*m).sum(axis=1,keepdims=True)
    if ratio.max() > 1+1e-5:
        i,k = np.unravel_index(np.argmax(ratio), ratio.shape)
        print("bad", ratio[i,k], j, v[k], s[i], m[i], a[i],sep='\n')
        return False
    return True


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--count',type=int,default=400)
    parser.add_argument('--batch',type=int,default=100)
    parser.add_argument('--maxsite',type=int,default=7)
    args=parser.parse_args()
    rng=np.random.default_rng(113329)
    for n in range(3,args.maxsite+1):
        for step in range(args.count):
            if not normals(sample_graph(rng,n),rng,args.batch,n): raise SystemExit(1)
        print(n,"pass",args.count,flush=True)
