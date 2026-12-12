"""Rational tests for the four-transfer energy identity. Units pi/2."""
from fractions import Fraction as Q

def kernel(p,q,t,D=101):
    k=abs(t)
    a,b=abs(p),abs(q)
    l=a+b
    if not k:
        return Q(0)
    if not l:
        return k
    return k**2/(l+k)+D*(a*b+p*q)*k**2/(l*(l+k)**2)-2*k**2*(a*b+p*q)/(l+k)**3+2*k**2*(-k*l+t*(q-p))/(l+k)**3

def W(r,p):
    v=r+p
    return [(v,2*v*v/(r*(v+r))),(-r,p/(v+r)),(p,-(v+p)/r)]

def contact(p,q,r,s):
    assert p+r==q+s
    A=-sum(c*kernel(p,t,-r) for t,c in W(s,q))/r**2
    B=-sum(c*kernel(t,s,q) for t,c in W(p,r))/q**2
    return A-B

def energy(p,q,r,s):
    return 2*(kernel(p,q,-r)+kernel(p,q,s)-kernel(p,q,s-r))/(r*s)

def test(p,q,r):
    p,q,r=map(Q,(p,q,r))
    s=p+r-q
    if not all([p,q,r,s]):return
    try:
        L=energy(p,q,r,s)-energy(r,s,p,q)
        R=contact(p,q,r,s)+contact(p,q,-s,-r)
        if L!=R:
            print((p,q,r,s),L,R,L-R)
            return False
        return True
    except ZeroDivisionError: return
if __name__=='__main__':
    from itertools import product
    cases=[test(*x) for x in product(range(-5,6),repeat=3)]
    print(cases.count(True),cases.count(False))
