from test_hull import *
def run(n,N,seed):
    rng=np.random.default_rng(seed); x=spins(n)
    for k in range(N):
        g=np.triu(rng.exponential(.35,size=(n,n)),1);g+=g.T
        b=rng.exponential(.35,size=n)
        z=(x@g*x).sum(1)*.5;h=rng.normal(size=n)
        q,hull,mat=evaluate(g,b)
        T=.5*(x[:,None,:]+x[None,:,:]);S=.5*(x[:,None,:]-x[None,:,:])
        U=np.exp(z[:,None]+z[None,:]+2*S@b+2*T@h);U/=U.sum()
        normals=hull.equations[:,:-1];M=-hull.equations[:,-1]
        B=np.einsum('ij,ijk,ijl->kl',U,T,T)
        D=np.einsum('ij,ijk,ijl,ijm->mkl',U,T,T,S)
        A=M[:,None,None]*B[None]-np.einsum('ij,jkl->ikl',normals,D)
        w,v=np.linalg.eigh(A)
        if w.min()<-1e-6:
            j=w[:,0].argmin(); f=normals[j]
            print('fail',n,k,w.min())
            print('g=',g,'b=',b,'h=',h,'f=',f,'d=',v[j,:,0])
            return
    print('pass',n,N)
if __name__=='__main__':
    for n in range(2,6): run(n,500,23)
