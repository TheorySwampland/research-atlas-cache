"""有限铁磁 Ising 图的磁荷五次项、实响应立方根与虚场版本试探。"""
import numpy as np

def test(seed=13):
    rng=np.random.default_rng(seed)
    for n in range(2,12):
        S=(np.arange(1<<n)[:,None]>>np.arange(n)&1)*2.-1
        upper=0
        for step in range(4000):
            J=np.triu((rng.random((n,n))<rng.random())*rng.exponential(0.45,(n,n)),1)
            J[range(n-1),range(1,n)]+=rng.uniform(0.05,0.45,n-1)
            h=rng.exponential(0.8,n)*(rng.random(n)<rng.random())
            if sum(h>0)<2: continue
            h/=h.sum()
            w=np.exp(((S@J)*S).sum(1))
            w/=w.sum()
            G=(S.T*w)@S
            x=S@h
            v=w@x**2
            m1=G@h
            A=m1*v/2-S.T@(w*x**3)/6
            B=S.T@(w*x**5)/120-m1*(w@x**4)/24+A*v/2
            R=v/2+np.outer(m1,m1)/G-((S.T*(w*x*x))@S)/(2*G)
            limit=(G*R**2)@h/6
            upper=max(upper,max(B/limit))
            for sign,t in [('cubic',0),('real',2),('real',5),('imag',1.3)]:
                if sign=='cubic':
                    delta=limit-B
                else:
                    c,s=(np.cosh(t*x),np.sinh(t*x)) if sign=='real' else (np.cos(t*x),np.sin(t*x))
                    m=S.T@(w*s)/(w@c)
                    H=(S.T*(w*c))@S/(w@c)+(-1 if sign=='real' else 1)*np.outer(m,m)
                    delta=m-t*(G*np.cbrt(np.maximum(H/G,0)))@h
                if min(delta)<-1e-9:
                    print('failure',n,step,sign,delta,t,J,h,G,A,B,limit,flush=True)
                    return
        print(n,'max-ratio',upper,flush=True)

if __name__=='__main__': test()
