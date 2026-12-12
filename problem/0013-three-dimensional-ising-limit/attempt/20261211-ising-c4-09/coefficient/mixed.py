"""Probe an additional fixed positive slot in the repeated-window Hessian."""
from math import factorial

import numpy as np


def hessian(X, p, v, order):
    M = ((X@v)[:,None]**np.arange(order+1)) * p[:,None]
    M /= np.array([factorial(i) for i in range(order+1)])[None,:]
    A = (M.T @ (X[:, :, None] * X[:, None, :]).reshape(len(X), -1)).reshape(order+1,len(v),len(v))
    B = (M.T @ X)
    D = M.sum(axis=0)
    W = (X[:,:,None]*X[:,None,:]).reshape(len(X),-1)
    T = ((M[:,1::2,None]*X[:,None,:]).reshape(len(X),-1).T @ W).reshape((order+1)//2,len(v),len(v),len(v))
    D[1::2] = 0.0
    for k in range(1,order+1):
        if k%2:
            B[k] -= D[2:k:2] @ B[k-2:0:-2] if k>1 else 0.0
            if k>1:
                T[k//2] -= np.einsum('a,aijk->ijk',D[2:k:2],T[k//2-1::-1])
        else:
            A[k]-=np.einsum('a,aij->ij',D[2:k+1:2],A[k-2::-2])
    C = A[::2].copy()
    for k in range(1,len(C)):
        C[k] -= B[1:2*k:2].T @ B[2*k-1:0:-2]
    for k in range(1,len(T)):
        H = np.einsum('ai,ajk->ijk',B[1:2*k+2:2],C[k::-1])
        H += np.einsum('aj,aik->ijk',B[1:2*k+2:2],C[k::-1])
        H += np.einsum('ak,aij->ijk',B[1:2*k+2:2],A[2*k::-2])
        H = (-1)**(k+1)*(T[k]-H)
        e = np.linalg.eigvalsh(H)
        if np.min(e) < -1.e-9:
            b = np.argmin(e[:,0])
            return k,b,np.linalg.eigh(H[b])


def run():
    rng=np.random.default_rng(567)
    for n in range(3,10):
        X = 2*(np.arange(2**(n-1))[:,None]>>np.arange(n)&1) - 1.
        for step in range(3000):
            J = np.triu((rng.random((n,n))<rng.uniform(.2,1))*rng.exponential(.7,(n,n)),1)
            p = np.exp((X @ J*X).sum(1))
            p /= p.sum()
            v = rng.exponential(1,n)**rng.uniform(.3,4)
            v /= v.sum()
            bad = hessian(X,p,v,9)
            if bad:
                print("bad",n,step,bad,v,J,flush=True)
                return
        print("passed",n,flush=True)


if __name__=="__main__":
    run()
