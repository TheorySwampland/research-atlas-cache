"""Check a two-point increment conjecture for phases at positive real background."""
import numpy as np
rng=np.random.default_rng(1234)
for n in range(2,9):
 X=2*(np.arange(2**n)[:,None]>>np.arange(n)&1)-1.
 for step in range(4000):
    J=np.triu((rng.random((n,n))<rng.uniform(.1,1))*rng.exponential(.6,(n,n)),1)
    h=rng.exponential(.5,n)
    u=rng.uniform(-np.pi/2,np.pi/2,n)
    v=rng.exponential(.5,n);v*=rng.uniform(.1,3)/v.sum()
    p=np.exp((X @ J*X).sum(1)+X@h)
    S=X@v
    D=X@u
    a=np.angle(p@np.exp(1j*S))
    if a>=1.570796 or a<=0:continue
    b,c,d=[p@np.exp(1j*t) for t in (S+D,S-D,D)]
    if np.angle(b/d) <0 or np.angle(c/d.conjugate()) <0: continue
    diff=np.angle(b/d)+np.angle(c/d.conjugate())-2*a
    if diff<-1e-6:
        T=np.linspace(0,1,300)*S[:,None]
        Y=np.unwrap(np.angle(np.stack((p,p*np.exp(1j*D),p*np.exp(-1j*D)))@np.exp(1j*T)),axis=1)
        g=Y[:,-1]-Y[:,0]
        if g[0]<np.pi/2 and g[1]+g[2]<2*g[0]-1.e-6:print("bad",n,step,g,h,u,v,J);exit()
 print("pass",n,flush=True)
