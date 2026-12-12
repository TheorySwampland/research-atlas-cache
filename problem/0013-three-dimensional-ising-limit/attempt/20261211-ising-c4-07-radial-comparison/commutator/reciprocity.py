"""Polynomial check of the covariance identity in units A=pi D/4."""
from itertools import permutations
import sympy as sp

p,q,v=sp.symbols('p q v')
r,s=v-p,v-q

def sg(z):
    z=sp.expand(z).subs(valuation)
    return 1 if z>0 else (-1 if z<0 else 0)

def ab(z):
    return z*sg(z)

def kernel(x,y,t):
    a,b,k=ab(x),ab(y),ab(t)
    if not sg(x)*sg(y)>0:return 0
    return 4*a*b*t**2/((a+b)*(a+b+k)**2)

def partial(x,y,t):
    a,b,k=ab(x),ab(y),ab(t)
    if not sg(x)*sg(y)>0:return 0
    return kernel(x,y,t)*sg(y)*(1/b-1/(a+b)-2/(a+b+k))

def proj(x,y,z,w):
    F=kernel(x,v,-z)
    return ((F-kernel(x,-w,-z))/(v+w)**2
            -(F-kernel(x,y,-z))/w**2
            +v*partial(x,v,-z)/(w*(v+w)))/z**2

def D(x,y,z,w):
    return (kernel(x,y,-z)+kernel(x,y,w)-kernel(x,y,x-y))/(z*w)**2

def diag(x,y):
    if not sg(x)*sg(y)>0:return 0
    a,b=ab(x),ab(y)
    return a**2/b if sg(a-b)<0 else b**2/a

def gram(a,b):
    if sg(a)*sg(b)<=0:return 0
    x,y=ab(a),ab(b)
    return 3*(x if sg(x-y)<0 else y)-diag(a,b)

def HH(x,y):
    return x*y/((v-x)*(v-y))*(gram(x,y)-gram(v,y)-gram(x,v)+gram(v,v))

def cv(x):
    h=0
    if sg(x)*sg(v)>0:
        h=(ab(x)**2/v**2 if sg(ab(x)-ab(v))<0 else 3-2*ab(v)/ab(x))*sg(v)
    return -x*v/(v-x)*(h-sg(v))-diag(v,x)

for order in permutations((0,p,q,v)):
    vals=dict(zip(order,(0,1,4,13)))
    valuation={t:vals[t]-vals[0] for t in (p,q,v)}
    test=(proj(p,q,r,s)-proj(s,r,q,p)
          -D(p,q,r,s)+D(r,s,p,q))*(p*q*r*s)+diag(p,q)-diag(r,s)
    assert sp.expand(sp.together(test).as_numer_denom()[0])==0, order
    raw=HH(p,q)-HH(r,s)-diag(p,q)+diag(r,s)-cv(p)-cv(q)+ab(v)
    assert sp.expand(sp.together(raw).as_numer_denom()[0])==0, order
print('Verified 24 open chambers.')
