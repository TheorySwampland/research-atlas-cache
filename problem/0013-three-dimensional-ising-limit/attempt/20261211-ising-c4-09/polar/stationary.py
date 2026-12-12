from test_hull import *
from scipy.optimize import root
def run(n,N,seed):
    rng=np.random.default_rng(seed); x=spins(n)
    succ=0
    for k in range(N):
        g=np.triu(rng.exponential(.3,size=(n,n)),1);g+=g.T
        b=rng.exponential(.35,size=n)
        z=(x@g*x).sum(1)*.5
        def stats(t,f):
            u=np.exp(z+x@t);u/=u.sum(); m=u@x; y=x-m
            w=y@f
            return m@f,y.T@(u*w),(y*(u*w)[:,None]).T@y
        def cov(t):
            u=np.exp(z+x@t);u/=u.sum(); y=x-u@x
            return (y*u[:,None]).T@y
        u=rng.exponential(size=n);f=np.linalg.solve(cov(b),u)
        def fun(h):
            s,P,H=stats(b+h,f);t,Q,K=stats(b-h,f)
            return -.5*(s+t),-.5*(P-Q),-.5*(H+K)
        r=minimize(lambda h:fun(h)[:2],rng.normal(size=n),method='L-BFGS-B',bounds=[(-12,12)]*n,jac=True)
        h=r.x
        if np.linalg.norm(h)>.001 and np.abs(h).max()<7.:
            r2=root(lambda h:fun(h)[1:],h,jac=True)
            h=r2.x
            if not r2.success or np.linalg.norm(h)<.001 or np.abs(h).max()>7.:continue
            _,d,H=fun(h)
            if np.linalg.eigvalsh(H).min()<1e-8 or np.linalg.norm(d)>1e-7:continue
            q,hull,mat=evaluate(g,b)
            gap=q(h)@f-np.max(mat@f)
            succ+=1;print('success',n,k,gap, np.linalg.eigvalsh(H)); print(g,b,h,f,q(h));break
    print(n,succ)
if __name__=='__main__':
    for n in range(2,7): run(n,600,90)
