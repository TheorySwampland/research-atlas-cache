from test_hull import spins, np
from scipy.optimize import nnls
def examine(n,trials):
    rng=np.random.default_rng(37); x=spins(n)
    for k in range(trials):
        g=np.triu(rng.exponential(.45,size=(n,n)),1);g+=g.T
        b=rng.exponential(.35,size=n)
        z=(x@g*x).sum(1)*.5; h=rng.normal(size=n)*rng.exponential()
        def cov(t):
            u=np.exp(z+x@t);u/=u.sum(); m=u@x; y=x-m
            return m,(y*u[:,None]).T@y
        m0,G=cov(b);mp,P=cov(b+h);mm,M=cov(b-h)
        d=m0-.5*(mp+mm)
        v,res=nnls(np.column_stack((P,M)),d,maxiter=20*n)
        if res>1e-7:
            print('fail cone',n,k,res)
            if n<=4: print(g,b,h,d,P,M)
            break
    else: print('pass cone',n)
if __name__=='__main__':
    for n in range(2,9): examine(n,5000)
