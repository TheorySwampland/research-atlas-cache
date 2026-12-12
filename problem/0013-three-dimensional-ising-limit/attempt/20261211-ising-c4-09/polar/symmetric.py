from test_hull import *
def try_cases(seed,n,repeat):
    rng=np.random.default_rng(seed);N=n*2+1
    idx=np.array(list(itertools.chain(*[(2*j+1,2*j) for j in range(n)]))+[2*n])
    x=spins(N)
    proj=(np.eye(N)+np.eye(N)[idx])*.5
    for k in range(repeat):
        g=np.triu(rng.exponential(.4,size=(N,N)),1);g+=g.T
        g=.5*(g+g[idx][:,idx])
        b=proj@rng.exponential(.5,size=N)
        mask=(x+1)/2; xx=x[None,:,:]*mask[:,None,:]
        z=(xx@g*xx).sum(-1)*.5+xx@b
        p=np.exp(z-z.max(axis=1,keepdims=True)); p/=p.sum(axis=1,keepdims=True)
        mat=np.einsum('ij,ijk->ik',p,xx)
        hmat=(mat@proj)[:,::2]
        hull=ConvexHull(hmat)
        qmat=hull.equations[(hull.simplices==len(x)-1).any(axis=1),:-1]
        y=x-mat[-1]
        B=np.eye(N)[::2][:-1]-np.eye(N)[1::2]
        yy=y@B.T
        H=np.einsum('i,ij,ik,il->jkl',p[-1],(y@proj)[:,::2],yy,yy)
        w,v=np.linalg.eigh(np.einsum('ij,jkl->ikl',qmat,H))
        if w.max()>1e-8:
            j=w[:,-1].argmax();f=qmat[j]
            print('fail',n,k,w.max())
            print(g,b,f,v[j,:,-1])
            return
    print('pass',n,repeat)
if __name__=='__main__':
    for n,r in [(2,3000),(3,2000)]:try_cases(73,n,r)
