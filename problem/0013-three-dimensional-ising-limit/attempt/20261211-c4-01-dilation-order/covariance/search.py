"""Small graph complex covariance falsification search."""
import argparse
import numpy as np
from scipy.optimize import minimize
from check import choose_direction,field_configuration

def optimize(x,J,v,h0):
    e=((x@J)*x).sum(1)
    p=np.exp(e-e.max())
    t=x[:,0]*x[:,1]
    def compute(h):
        a=x@h
        z=p*np.exp(a-a.max()+1j*(x@v))
        z/=z.sum()
        m=z@x
        q=z@t
        c=q-m[0]*m[1]
        d=(z*t)@x-q*m-((z*x[:,1])@x-m[1]*m)*m[0]-((z*x[:,0])@x-m[0]*m)*m[1]
        if abs(c) < 1.e-14:
            return -np.log(1.e-14),np.zeros_like(h)
        return -np.log(abs(c)),-np.real(d/c)
    return minimize(compute,h0,method='L-BFGS-B',jac=True,bounds=[(-8,8)]*x.shape[1],
                    options=dict(ftol=2.e-10,maxiter=45))

def run(n,steps,rng):
    x=field_configuration(n)
    record=-np.inf
    count=0
    complete=0
    for i in range(steps):
        K=np.triu(rng.exponential(rng.uniform(.08,1.4),(n,n))*(rng.random((n,n))<rng.random()),1)
        e=((x@K)*x).sum(1)
        p=np.exp(e-e.max())
        p/=p.sum()
        v=choose_direction(x,p,rng)
        z=p*np.exp(1j*(x@v))
        z/=z.real.sum()
        q=z.imag@x
        C=z.real@(x[:,0]*x[:,1])+q[0]*q[1]
        if C<1.e-4 or max(abs(q))>1.e4:continue
        J=K
        if i%4==0:J=K*np.where(rng.random((n,n))<rng.uniform(.05,.5),-1,1)
        w=v if i%3 else v*rng.choice([-1.,1.],n)
        h=rng.standard_normal(n)*rng.uniform(.02,2)
        fit=optimize(x,J,w,h)
        if not np.isfinite(fit.fun):
            continue
        complete+=int(fit.success)
        score=-fit.fun-np.log(C)
        record=max(record,score)
        count+=1
        if score>1.e-6:
            print('check',n,i,score,dict(J=J.tolist(),w=w.tolist(),h=fit.x.tolist()),flush=True)
            return False
    print(n,count,complete,record,flush=True)
    return True

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--steps',type=int,default=200)
    parser.add_argument('--seed',type=int,default=112483)
    parser.add_argument('--size',type=int,default=9)
    args=parser.parse_args()
    rng=np.random.default_rng(args.seed)
    for n in range(4,args.size+1):
        if not run(n,args.steps,rng):
            break
