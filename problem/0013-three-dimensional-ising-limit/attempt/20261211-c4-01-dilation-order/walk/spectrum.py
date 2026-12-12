"""Finite checks of the response of all roots on an integer ray."""
from itertools import product
import numpy as np

def check(graph, p):
    n = len(graph)
    s = np.array(list(product((-1,1), repeat=n)), dtype=int)
    pm = np.exp(np.einsum('si,ij,sj->s',s,graph,s)/2)
    pm /= pm.sum()
    g = (s.T*pm) @ s
    w = s @ p
    c = np.bincount((p.sum()+w)//2,weights=pm)
    roots = np.roots(c)
    ts = np.angle(roots) / 2
    ts = np.sort(np.where(ts<0,ts+np.pi,ts))
    if np.min(np.diff(ts,append=ts[0]+np.pi)) < 1e-6:
        return
    if np.max(np.abs(np.abs(roots)-1)) > 1e-5:
        return
    h = ((np.sin(np.outer(ts,w))*pm) @ s)
    hp = h @ p
    if min(abs(hp)) < 1e-7:
        return
    l = (h.T/(np.sin(ts)*hp)) @ (h.T/(np.sin(ts)*hp)).T
    t = np.linalg.eigvalsh(g-l)
    if t[0] < -1e-6:
        print('Root test',t)
        print('g',g,'graph',graph,'p',p,'ls',l,sep='\n')
        return True
    if np.max(np.abs(g@p-l@p))>1e-5:
        raise ValueError('unreliable')
    return False

if __name__=='__main__':
    rng=np.random.default_rng(385)
    for n in range(2,11):
        nchecks=0
        for k in range(1000):
            g = np.triu(rng.random((n,n))**2*rng.random()/(n**.5),1)
            p = rng.integers(1,5,n)
            result = check(g+g.T,p)
            if result:
                raise SystemExit
            if result is not None:
                nchecks+=1
        print(n,nchecks,flush=True)
