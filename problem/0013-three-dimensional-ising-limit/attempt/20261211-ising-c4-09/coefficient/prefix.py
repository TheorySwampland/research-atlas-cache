"""Second derivatives of ordered positive root-angle prefix sums at zero real field."""
import numpy as np


def prefix(J, integer, X, w):
    i = np.argmax(integer)
    p = np.exp((X @ J*X).sum(1))
    p /= p.sum()
    hist = np.bincount(((X+1)@integer/2).astype(int), weights=p)
    roots = np.roots(hist)
    r = np.sort((np.angle(roots)%(2*np.pi))/2)
    r = r[:sum(integer)//2]
    if len(r)<2 or np.min(np.diff(r))<1.e-3:
        return
    Y = X@integer
    E = np.exp(1j*r[:,None]*Y[None,:]) * p[None,:]
    denom = E.imag @ Y
    if np.min(np.abs(denom)) < 3.e-4:
        return
    grad = (E.imag @ X) / denom[:,None]
    cov = (E.real @ w).reshape(len(r), len(J), len(J))
    proj = np.eye(len(J))[None,:,:] - integer[None,:,None] * grad[:,None,:]
    acc = np.einsum('nji,njk,nkl->nil',proj,cov,proj)/denom[:,None,None]
    H = np.cumsum(acc,axis=0)
    T = np.linalg.eigh(H[:,np.arange(len(J))!=i,:][:,:,np.arange(len(J))!=i])
    pos = np.argmin(T[0][:,0])
    if T[0][pos,0] < -1.e-6:
        return pos, r, T[0][:,0], np.insert(T[1][pos,:,0],i,0)


def run():
    rng = np.random.default_rng(82367)
    for n in range(3,11):
        X = 2*(np.arange(2**n)[:,None] >> np.arange(n)&1)-1.
        w = (X[:,:,None]*X[:,None,:]).reshape(len(X),-1)
        for step in range(10000):
            J = np.triu(0.005+(rng.random((n,n))<rng.uniform(.25,1))*rng.exponential(.6,(n,n)),1)
            integer = rng.integers(0,5,n)
            if sum(integer)<5:
                continue
            bad = prefix(J, integer, X, w)
            if bad:
                print("bad",n,step,bad,integer,J,flush=True)
                return
        print("passed",n,flush=True)


if __name__=="__main__":
    run()
