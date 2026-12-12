"""折叠图上的反实场相位导数数值探测。"""
import argparse
import numpy as np

def trial(n, extra, repeat, seed, cross):
    rng=np.random.default_rng(seed)
    s=((np.arange(1<<(2*n+extra))[:,None]>>np.arange(2*n+extra))&1)*2.-1
    t=s[:,:n]-s[:,n:2*n]
    for step in range(repeat):
        j=np.triu(rng.exponential(.45,(n,n))*rng.integers(2,size=(n,n)),1)
        k=np.diag(rng.exponential(.55,n)*rng.integers(2,size=n))
        if cross:
            x=j*rng.random((n,n))
            k+=x+x.T
        e=rng.exponential(.5,(n,extra))*rng.integers(2,size=(n,extra))
        J=np.block([[j+j.T,k,e],[k,j+j.T,e],[e.T,e.T,np.zeros((extra,extra))]])
        w=((s@J)*s).sum(1)/2
        p=np.exp(w-w.max())
        p/=p.sum()
        batch=16
        v=rng.exponential(1.,(len(J),batch))*rng.integers(2,size=(len(J),batch))
        v[:n]+=v[n:2*n]
        phi=s@v
        l=np.zeros(batch)
        r=np.pi/2/np.maximum(1e-6,v.max(0))
        for _ in range(11):
            m=(l+r)/2
            yes=p@np.cos(phi*m)>0
            l,r=np.where(yes,m,l),np.where(yes,r,m)
        v*=l*rng.uniform(.1,1.,batch)**.23
        H=rng.exponential(2.,(n,batch))*rng.integers(2,size=(n,batch))
        q=(w[:,None]+t@H)+1j*(s@v)
        Z=np.exp(q-q.real.max(0))
        T=(t.T@Z)/Z.sum(0)
        bad=np.flatnonzero(T.real.min(0)<-1.e-8)
        for x in bad:
            if min(p@np.cos(np.cumsum(s*v[:,x],axis=1)))<1.e-6:
                continue
            print('bad',n,extra,step,'\n',J,'\n',v[:,x],H[:,x],T[:,x],flush=True)
            return False
    print('pass',n,extra,repeat,flush=True)
    return True

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('repeat',type=int,nargs='?',default=2000)
    p.add_argument('--cross',action='store_true')
    p.add_argument('--seed',type=int,default=11)
    p.add_argument('--n',type=int,default=4)
    a=p.parse_args()
    for n in range(2,a.n+1):
        for extra in range(2):
            if not trial(n,extra,a.repeat,a.seed,a.cross):
                raise SystemExit(1)
