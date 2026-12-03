"""Exact two-chart angular contour replay."""
import sympy as s

r,x,y,a,b=s.symbols('r x y alpha beta')
K={7:28,8:-8,9:1,6:-56}
def factors(e):
    columns={j:s.Matrix([1,j-6])-K[j]*r*e for j in range(6,10)}
    return [s.expand(s.det(s.Matrix.hstack(columns[i],columns[j])))
            for i,j in ((7,8),(6,7),(8,9))]
X=factors(s.Matrix([x-1,-3]))
Y=factors(s.Matrix([1-y,-3*y]))
Q=44+64*x;U=196+56*x;V=1+26*x
assert X==[s.expand(1-Q*r),s.expand(1+U*r),s.expand(1+V*r)]
assert Y==[s.expand(1-(64+44*y)*r),s.expand(1+(56+196*y)*r),
           s.expand(1+(26+y)*r)]

def exterior(q,u,v):
    return -u**4/((u+q)*(u-v)*(1+u*a)*(1+u*b))-v**4/((v+q)*(v-u)*(1+v*a)*(1+v*b))
for (q,u,v),tail,all_left in (
    ((44,196,1),-s.Rational(21285419,675),s.Rational(234256,675)),
    ((64,56,26),-s.Rational(1729724,675),s.Rational(1048576,675)),
):
    f=1/(r*(a-r)*(b-r)*(1-q*r)*(1+u*r)*(1+v*r))
    l=[s.residue(f,r,-s.Rational(1,j)) for j in (u,v)]
    assert s.cancel(sum(l)-exterior(q,u,v))==0
    assert sum(l).subs({a:0,b:0})==tail
    assert s.residue(f.subs({a:0,b:0}),r,0)+tail==all_left
    assert -s.residue(f.subs({a:0,b:0}),r,s.Rational(1,q))==all_left
    assert s.residue(f,r,0)==1/(a*b)
    print((q,u,v),tail,all_left)

assert s.cancel(exterior(Q/x,U/x,V/x).subs({a:x*a,b:x*b})-exterior(Q,U,V)/x**2)==0
