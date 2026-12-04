"""Double-gap feasibility and the normalized quadrilateral cone."""
from itertools import combinations
from math import comb
import sympy as s

q=s.Rational
D,E,J=s.symbols("D E J")
assert s.cancel(E/(J*(E-J))-D/(J*(J+D))-(D+E)/((E-J)*(J+D)))==0
K=s.Matrix([(-1)**i*comb(8,i) for i in range(9)])
Z=s.eye(8).col_join(-K[:8,0].T)
m=(1,2,3,4,1)
for g,h,f in ((0,0,0),(0,q(1,100),q(1,3)),(q(1,100),0,q(1,3)),
              (q(1,100),q(1,100),0),(q(1,100),q(1,100),1),
              (q(1,100),q(1,100),q(1,3))):
    g,h,f=map(q,(g,h,f))
    x=(0,q(1,2),q(1,2)+g,q(1,2)+g+h,1)
    k=[K[i]/m[i]-(1-x[i])*K[0]-x[i]*K[4] for i in range(5)]
    a0,b0=k[2]-k[1],k[2]-k[3]
    G=1-x[3]
    b=b0-h*k[3]/G
    A=a0+g*k[3]/G
    assert min(a0,b0,A,b)>0
    y2=-q(1,4)
    q1=y2/x[1]
    y3=y2+g*q1
    # J=z Delta; q4=(J-y3)/(G+h), Delta=q4-q1.
    z=f*h-(1-f)*b*g/A
    JJ=s.cancel(z*(-y3/(G+h)-q1)/(1-z/(G+h)))
    y4=(y3-JJ)/(1+h/G)
    delta=-y4/G-q1
    assert delta>0
    t=max(0,-JJ/b)
    assert -b*g/A*delta<=JJ<=h*delta
    yy=(0,y2,y3,y4,0)
    rho=q(3,2)
    C=s.Matrix([(M*(1-X),M*X,rho*M*Y,-M*Y) for X,Y,M in zip(x,yy,m)]
                  +[(0,0,1,0),(0,0,2,1),(0,0,1,2),(0,0,0,1)]).T
    C+=s.Matrix([0,0,rho,-1])*t*K.T
    Ms=[C[:,I].det() for I in combinations(range(9),4)]
    assert min(Ms)==0 and C.rank()==(C*Z).rank()==4
    if g==0:
        assert C[:,1]*m[2]==C[:,2]*m[1]
    if h==0:
        assert C[:,2]*m[3]==C[:,3]*m[2]
    if g*h>0 and f==0:
        assert C[:,1:5].rank()==2
    if g*h>0 and f==1:
        assert C[:,0:4].rank()==2
print("Triple fusion, all four open normals, all minors, and normalized switch cancellation verified.")
