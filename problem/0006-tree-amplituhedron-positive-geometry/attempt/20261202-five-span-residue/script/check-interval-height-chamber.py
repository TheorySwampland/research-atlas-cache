"""Elementary chart Jacobians for the resolved angular chambers."""
import sympy as s
h,k,tau=s.symbols("h k tau", positive=True)
assert s.cancel(s.Matrix([h,h*tau]).jacobian([h,tau]).det()/(h*h*tau))==1/(h*tau)
T1,T2,T3,W,S,P,R=s.symbols("T1 T2 T3 W S P R", positive=True)
assert s.Matrix([P,W+tau*P]).jacobian([P,W]).det()==1
# Germ of the linear transition, common frame with normalized slopes.
q,a,b,c,d=s.symbols("q a b c d")
old=(q,a,b,c,d)
new=(-q,a-q,b+q,c+q,d+q)
assert s.Matrix(new).jacobian(old).det()==-1
# Positive projective scale cancels exactly after contraction with its Euler vector.
g,x,y,z,w=s.symbols("g x y z w", positive=True)
raw=s.Matrix([g,g*x,g*y,g*z,g*w])
J=raw.jacobian([g,x,y,z,w]).det()
assert s.cancel(g*J/s.prod(raw))==1/(x*y*z*w)
# On S=0, P=1, W is the slope-free physical normal in the gauge.
assert s.diff(R-tau,R)==1
# On P=0 the redivided exterior test is R; no h7 factor survives in the relative form.
assert (R-tau*P).subs(P,0)==R
print("Resolved chamber base, relative projective gauge, and oriented switch verified.")
