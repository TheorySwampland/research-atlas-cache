"""Signs of fourth derivatives of the inverse-cube root sum."""
import numpy as np

rng=np.random.default_rng(6271)
t,w=np.polynomial.legendre.leggauss(180)
w=2*w/(1-t)**2
t=(1+t)/(1-t)
for n in range(2,9):
    X=2*((np.arange(2**n)[:,None]>>np.arange(n))&1)-1.
    for step in range(700):
        J=np.triu((rng.random((n,n))<rng.uniform(.2,1))*rng.exponential(.6,(n,n)),1)
        v=rng.uniform(.1,1,n)
        u=rng.normal(0,1,n)
        V=X@v/v.min()
        L=t[:,None]*V[None,:]+(X@J*X).sum(1)[None,:]
        p=np.exp(L-L.max(axis=1)[:,None])
        p/=p.sum(axis=1)[:,None]
        U=X@u
        C=U[None,:]-(p@U)[:,None]
        M=(p*C**4).sum(1)-3*(p*C**2).sum(1)**2
        val=w@M/v.min()
        if val<-1.e-6:
           print("negative",n,step,val,J,v,u,flush=True)
           exit()
    print('pass',n,flush=True)
