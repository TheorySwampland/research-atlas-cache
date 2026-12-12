"""Check Pauli-Lubanski identities for the explicit angular kernel, in pi/2 units."""
from fractions import Fraction as Q
from itertools import product
from four import kernel

D=101
def partial(p,q,t):
    a,b,k=abs(p),abs(q),abs(t)
    l=a+b
    h=l+k
    m=a*b+p*q
    e=b/q
    return D*k**2*((a*e+p)-m*e*(1/l+2/h))/(l*h**2)+k**2*(2*(q-p+t)-3*(q-p+t)**2*e/h)/h**3

def H(p,q,r,s):
    a,b=sorted([abs(p),abs(q)],reverse=True)
    d=p-q
    U=D*d*b/(2*a**2) if p*q>0 else 0
    return U/(r*s)-d*(kernel(p,q,-r)+kernel(p,q,s)-kernel(p,q,d))/(r*s)**2

def proj(x,t,r,p,c):
    v=r+p
    m=(c-2*r)/(v+r)**2
    n=-(c+2*p)/r**2
    d=-v*(c+2*v)/(r*(v+r))
    return (m+n)*kernel(x,v,t)-m*kernel(x,-r,t)-n*kernel(x,p,t)-d*partial(x,v,t)

def C(p,q,r,s):
    c=(p-q)/2
    return proj(p,-r,s,q,c)/r**2-proj(s,-q,p,r,c)/q**2

def test(p,q,r):
    p,q,r=map(Q,(p,q,r))
    s=p+r-q
    if not all([p,q,r,s]):return
    try:
        L=H(p,q,r,s)+H(r,s,p,q)
        R=C(p,q,r,s)+C(p,q,-s,-r)
        return L==R
    except ZeroDivisionError: return
if __name__=='__main__':
    para=list(product(range(-5,6),repeat=3))
    cases=[test(*x) for x in para]
    print(cases.count(True),cases.count(False))
    if False in cases:print(para[cases.index(False)])
