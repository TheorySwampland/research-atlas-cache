import numpy as np
from scipy.optimize import brentq
rng=np.random.default_rng(13)
for n in range(3,11):
    S=np.arange(1<<n)[:,None]>>np.arange(n)&1
    S=S*2.-1
    for step in range(2500):
        J=np.triu((rng.random((n,n))<rng.random())*rng.exponential(0.45,(n,n)),1)
        J[range(n-1),range(1,n)]+=rng.exponential(0.22,n-1)
        v=rng.exponential(0.8,n)*(rng.random(n)<rng.random())
        if sum(v>0)<2: continue
        w=np.exp(((S@J)*S).sum(1))
        w/=w.sum()
        G=(S.T*w)@S
        s=S@v
        T=np.linspace(0,np.pi/(2*v.max()),50)
        z=np.cos(np.outer(T,s))@w
        ids=np.flatnonzero(z<0)
        if len(ids)==0: continue
        tid=ids[0]
        r=brentq(lambda t:w@np.cos(s*t),T[tid-1],T[tid],xtol=1e-15)
        for sign,t in [("real",1),("imag",.7*r),("root",r)]:
            p=w*(np.cosh(s*t) if sign=="real" else np.cos(s*t))
            m=S.T@(w*(np.sinh(s*t) if sign=="real" else np.sin(s*t)))
            D=(((S.T*p)@S)-G*sum(p))*(1 if sign=="real" else -1)
            a=np.einsum('ij,k->ijk',D,m)
            B=a+a.transpose(2,1,0)-a.transpose(0,2,1)
            if np.min(B)<-1e-10*max(1.,np.max(a)):
                print(n,step,sign,B.min(),np.unravel_index(B.argmin(),B.shape),J,v,m,D,flush=True)
                exit(0)
    print(n,'pass',flush=True)
