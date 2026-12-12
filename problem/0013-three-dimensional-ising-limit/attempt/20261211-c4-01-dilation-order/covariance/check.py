"""Seek a violation of the Hessian condition. No random trial is a proof."""
import argparse

import numpy as np


def field_configuration(n):
    x = (((np.arange(2**n)[:, None] >> np.arange(n)) & 1) * 2.0 - 1)
    return x


def choose_direction(x, p, seed):
    rng = seed
    n = x.shape[1]
    v = rng.exponential(1, n)**rng.uniform(.3, 3.)
    v[:2] = 0.
    v[2:] *= rng.random(n-2) < rng.random()
    if v.max() == 0:
        v[rng.integers(2, n)] = 1.
    v /= v.max()
    # Smallest positive root via successive single-site increments.  This
    # construction always stays in the positive chamber, even with sparse J.
    z = p.astype(complex)
    w = np.zeros(n)
    for k in rng.permutation(n):
        if not v[k]:
            continue
        qk = (z.imag @ x[:, k])/z.real.sum()
        r = np.pi/2 - np.arctan(qk)
        w[k] = r*v[k]*rng.uniform(.04,.999)
        z *= np.exp(1j*w[k]*x[:, k])
    return w


def eig(x, p, v):
    w = p*np.exp(1j*(x@v))
    w /= np.real(w.sum())
    q = w.imag @ x
    C = (x.T*w.real)@x + np.outer(q,q)
    Q = C[0,1]-q[0]*q[1]
    D2 = (x.T*(w.real*x[:,0]*x[:,1]))@x
    D1 = (x.T*(w.imag*x[:,0]))@x
    D0 = (x.T*(w.imag*x[:,1]))@x
    Q3 = D1[:,1]
    F3 = Q3 - q*Q - q[0]*C[:,1] - q[1]*C[:,0]
    F4 = (D2+q[1]*D1+q[0]*D0
          +(np.outer(q,Q3)+np.outer(Q3,q))
          -q[0]*q[1]*(C-np.outer(q,q))-Q*np.outer(q,q))
    for i,j in [(0,1),(1,0)]:
        cc = q[i]*(C[:,j]-q*q[j])
        F4 -= np.outer(q,cc)+np.outer(cc,q)
    F4 -= 3*q[0]*q[1]*np.outer(q,q)
    F4 -= C[0,1]*C + np.outer(C[:,0],C[:,1])+np.outer(C[:,1],C[:,0])
    H = -F4/C[0,1] - np.outer(F3,F3)/C[0,1]**2
    assert max(abs(H[0]-2*C[0])) < 1.e-6*(1.+C[0,0])
    return np.linalg.eigvalsh(H)[0], C


def run(n, steps, rng):
    x = field_configuration(n)
    record = 1.
    count = 0
    for i in range(steps):
        J = np.triu((rng.random((n,n))<rng.uniform(.2,1))*rng.exponential(rng.uniform(.05,1.8),(n,n)),1)
        e = ((x@J)*x).sum(1)
        p = np.exp(e-e.max())
        p /= p.sum()
        if p@(x[:,0]*x[:,1]) < 1.e-5:
            continue
        v = choose_direction(x,p,rng)
        val,C = eig(x,p,v)
        count += 1
        record = min(val,record)
        if val < -1.e-7*(1+np.max(C)):
            print("check",n,i,val,dict(J=J.tolist(),v=v.tolist()),flush=True)
            return False
    print(n,count,record,flush=True)
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--steps',type=int,default=3000)
    parser.add_argument('--seed',type=int,default=18691)
    parser.add_argument('--size',type=int,default=10)
    args = parser.parse_args()
    rng = np.random.default_rng(args.seed)
    for n in range(4,args.size+1):
        if not run(n,args.steps,rng):
            break
