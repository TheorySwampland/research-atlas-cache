"""Probe the opposite root-angle order under imaginary shifts."""
import numpy as np
rng=np.random.default_rng(845)
for n in range(2,9):
 X=2*(np.arange(2**n)[:,None]>>np.arange(n)&1)-1.
 for step in range(5000):
    J=np.triu((rng.random((n,n))<rng.uniform(.1,1))*rng.exponential(.6,(n,n)),1)
    v=rng.integers(1,4,n)
    u=rng.uniform(-np.pi/2,np.pi/2,n)
    p=np.exp((X @ J*X).sum(1))
    q=p*np.exp(1j*(X@u))
    j=((X+1)@v/2).astype(int)
    def root(P):
        coef=np.bincount(j,P.real)+1j*np.bincount(j,P.imag)
        return np.sort((np.angle(np.roots(coef))%(2*np.pi))/2)
    a,b=root(p),root(q)
    diff=np.cumsum((b[::-1]-b)-(a[::-1]-a))
    if min(diff)<-1.e-6:
       print("bad",n,step,diff,a,b,u,v,J,flush=True);exit()
 print("pass",n,flush=True)
