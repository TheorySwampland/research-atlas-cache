"""Direct wedge and meromorphic rank-one descent for the full strict contour."""
import sympy as s
q0=s.Rational
x,h,k,v,q,r,al,be=s.symbols("x h k v q r al be")
u,p=(h-v)/x,(k-q)/x
f,g=s.eye(2)[:,0],s.eye(2)[:,1]
e=f-x*g
F=f+56*r*e
G=g-r*e
E7=u*f+v*g-28*r*e
E8=p*f+q*g+8*r*e
det=lambda a,b:a.row_join(b).det()
W,A,B,C=u*q-v*p,28*x+56*h,8*h+28*k,k+8
D=1+(56+x)*r
for observed,predicted in ((det(F,G),D),(det(F,E7),v+A*r),
                            (det(E7,E8),W-B*r),(det(E8,G),p+C*r)):
    assert s.cancel(observed-predicted)==0
theta7,theta8=det(F,E7)/(h*D),det(F,E8)/(k*D)
assert s.cancel(theta8-theta7-x*(W-B*r)/(h*k*D))==0
assert s.cancel(1-theta8-x*(p+C*r)/(k*D))==0
assert s.cancel(s.Matrix([theta7,theta8]).jacobian([v,q]).det()-1/(h*k*D**2))==0
assert s.cancel(s.diff(r/D,r)/(r/D)-1/(r*D))==0
assert s.Matrix([al,be,x*al]).jacobian([al,be,x]).det()==al
P=(al-r,r,be-r,v+A*r,W-B*r,p+C*r)
data={x:2,h:q0(17,8),k:q0(9,4),v:q0(1,8),q:q0(1,4),al:q0(1,10),be:q0(1,5)}
F=[s.cancel(j.subs(data)) for j in P]
roots=(0,s.solve(F[3],r)[0],s.solve(F[5],r)[0])
terms=[1/(s.diff(F[i],r)*s.prod(a.subs(r,z) for j,a in enumerate(F) if j!=i))
       for i,z in zip((1,3,5),roots)]
assert terms[-1]!=0
assert s.cancel(sum(terms)/2)==q0(4377281734624000,8656245401337)
print("Exact wedge factors, full three-term value, and intrinsic dualizing pullback verified.")
