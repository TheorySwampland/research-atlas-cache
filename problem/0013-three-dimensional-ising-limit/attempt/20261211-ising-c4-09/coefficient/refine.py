"""Recheck one nearly degenerate disconnected root calculation in high precision."""
from itertools import product

import mpmath as mp

mp.mp.dps = 60
v = mp.matrix([4,3,1,1,0,4,0,4])
J = [(0,6,'.01010506'),(1,6,'.83608101'),(2,3,'.20315165'),(4,5,'.28471222'),(6,7,'.3722144')]
r = ['.3096074','.39269908','.39415501','.59933079','1.14988742','1.15021074','1.17809725','1.1847081']
X = list(product((-1,1),repeat=8))
p = [mp.exp(sum(mp.mpf(c)*x[i]*x[j] for i,j,c in J)) for x in X]
Y = [mp.fdot(v,x) for x in X]
P = mp.zeros(len(v))
for start in r:
    root = mp.findroot(lambda t: sum(a*mp.cos(t*y) for a,y in zip(p,Y)),mp.mpf(start),solver="newton")
    I = [a*mp.sin(y*root) for a,y in zip(p,Y)]
    D = mp.fdot(I,Y)
    b = mp.matrix([mp.fdot(I,col)/D for col in zip(*X)])
    for x,y,a in zip(X,Y,p):
        u = mp.matrix(x)-y*b
        P += (a*mp.cos(y*root)/D)*(u*u.T)
    print(mp.nstr(root,10), [mp.nstr(z,4) for z in mp.eigsy(P,eigvals_only=True)])
