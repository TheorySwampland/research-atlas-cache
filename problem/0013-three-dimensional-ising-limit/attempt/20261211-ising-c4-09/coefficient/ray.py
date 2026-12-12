"""Check a stronger off-diagonal version of the reciprocal-root contraction."""
import numpy as np
rng=np.random.default_rng(264)
for n in range(2,9):
 X=2*(np.arange(2**n)[:,None]>>np.arange(n)&1)-1.
 for step in range(3000):
    J=np.triu(rng.exponential(.6,(n,n)),1)
    v=rng.integers(1,4,n)
    p=np.exp((X @ J*X).sum(1))
    p/=p.sum()
    j=((X+1)@v/2).astype(int)
    r=np.sort((np.angle(np.roots(np.bincount(j,p)))%(2*np.pi))/2)
    H=(np.sin(r[:,None]*(X@v)[None,:])*p[None,:])@X
    if np.min(np.abs(H@v))<1.e-5:continue
    P=H/(np.sin(r)*(H@v))[:,None]
    diff=X.T@(p[:,None]*X)-P.T@P
    if np.max(diff-np.diag(np.diag(diff)))>1.e-6:
        print('bad',n,step,J,v,diff,np.linalg.eigvalsh(diff));exit()
 print('pass',n,flush=True)
