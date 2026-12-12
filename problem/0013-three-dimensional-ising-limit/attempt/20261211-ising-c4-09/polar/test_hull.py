import itertools
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import minimize

def spins(n):
    return np.array(list(itertools.product([-1.,1.], repeat=n)))

def evaluate(G,b):
    n=len(G); x=spins(n)
    y=(x@G*x).sum(1)*.5
    def m(h,mask=np.ones(n)):
        xs=x*mask
        l=(xs@G*xs).sum(1)*.5+xs@h
        p=np.exp(l-l.max());p/=p.sum()
        return p@xs
    def q(h):
        return .5*(m(b+h)+m(b-h))
    mat=np.array([m(b,(mask+1)/2) for mask in x])
    hull=ConvexHull(mat)
    return q,hull,mat

def search(seed,n,tries):
    rng=np.random.default_rng(seed)
    for k in range(tries):
        g=np.triu(rng.exponential(.6,size=(n,n)),1);g+=g.T
        b=rng.exponential(.4,size=n)
        q,hull,mat=evaluate(g,b)
        offsets=hull.equations[:,-1];normals=hull.equations[:,:-1]
        for _ in range(40):
            h=rng.normal(size=n)*rng.exponential()
            u=q(h)
            scores=normals@u+offsets
            if scores.max()>1e-8:
                i=scores.argmax(); f=normals[i]
                r=minimize(lambda h:-q(h)@f,h)
                print('outside',n,k,scores.max(),'-optimized gap',-r.fun+offsets[i])
                print('g=',g,'b=',b,'f=',f,'h=',r.x,'s=',q(r.x))
                print(mat@f)
                return
    print('no sample',n,tries)

if __name__=="__main__":
    for n in range(2,7):
        search(11,n,500)

def local_search(seed,n,tries):
    rng=np.random.default_rng(seed)
    for k in range(tries):
        g=np.triu(rng.exponential(.35,size=(n,n)),1);g+=g.T
        b=rng.exponential(.3,size=n)
        q,hull,mat=evaluate(g,b)
        x=spins(n); l=(x@g*x).sum(1)*.5+x@b
        u=np.exp(l-l.max());u/=u.sum(); x=x-u@x
        normals=hull.equations[(hull.simplices==len(x)-1).any(axis=1),:-1]
        third=np.einsum('i,ij,ik,il->jkl',u,x,x,x)
        w,v=np.linalg.eigh(np.einsum('ij,jkl->ikl',normals,third))
        if w.max()>1e-7:
            j=w[:,-1].argmax(); f=normals[j]
            print('failure',n,k,w.max())
            print('g=',g,'b=',b,'f=',f,'h=',v[j,:,-1], 'delta=',q(v[j,:,-1]*.01)@f-np.max(mat@f))
            print(mat@f)
            return
    print('no failure',n,tries)
