"""Exact crossing-frame and conditional first-moment checks (SymPy only)."""
import json
import sympy as s

r=s.symbols('r',positive=True)
T=lambda t:(1-t)/(1+t)
z=lambda t:4*t*t/(1+t*t)**2
assert s.factor(T(T(r))-r)==0
assert s.factor(z(T(r))-(1-z(r)))==0
star=s.sqrt(2)-1
qstar=s.simplify(star**2)
assert s.simplify(T(star)-star)==0
assert s.simplify(z(star)-s.Rational(1,2))==0
assert s.simplify(s.diff(T(r),r).subs(r,star)+1)==0

x,y,w=s.symbols('x y w',real=True)
e=s.Matrix([1,0,0]); S=s.diag(1,-1,1)
X=s.Matrix([x,y,w]); V=X-e; v2=V.dot(V)
F=e+2*S*V/v2
omega=2/v2
J=F.jacobian(X)
assert (J.T*J-omega**2*s.eye(3)).applyfunc(s.factor)==s.zeros(3)
VF=F-e
FF=e+2*S*VF/s.factor(VF.dot(VF))
assert (FF-X).applyfunc(s.factor)==s.zeros(3,1)
axis_points=[-star,star,1/star,-1/star]
scales=[s.simplify(2/(p-1)**2) for p in axis_points]
expected=[s.Integer(1),s.simplify(star**-2),s.Integer(1),qstar]
assert all(s.simplify(a-b)==0 for a,b in zip(scales,expected))

delta=s.symbols('delta',positive=True)
logp=4*delta*(s.log(2)+s.log(r)-s.log(1-r*r))
assert s.simplify((r*s.diff(logp,r)).subs(r,star)-4*s.sqrt(2)*delta)==0

q=s.symbols('q',positive=True)
ss=4*q/(1-q)**2; tt=4*q/(1+q)**2
A=ss+tt; B=ss**2+tt**2+4*ss*tt
D=lambda f:s.factor(q*s.diff(f,q))
evaluate=lambda f:s.simplify(f.subs(q,qstar))
phi0=evaluate(A); phi1=evaluate(D(A))
eps0=evaluate(4*A+B); eps1=evaluate(D(4*A+B))
assert phi0==s.Rational(3,2)
assert phi1==5*s.sqrt(2)/4
assert eps0==s.Rational(37,4)
assert eps1==41*s.sqrt(2)/4
assert s.simplify(phi1-s.sqrt(2)/2*(1+phi0))==0
assert s.simplify(eps1-s.sqrt(2)*(1+eps0))==0
# Odd diagonal is written without a square root ambiguity for 0<q<1.
odd=2*s.sqrt(q)/(1-q)*(2+ss+2*tt)
odd0=evaluate(odd); odd1=evaluate(D(odd))
assert s.simplify(odd0-4)==0
assert s.simplify(odd1-7*s.sqrt(2)/2)==0
assert s.simplify(2*phi1+odd1-s.sqrt(2)*s.Rational(3,2)*(1+2*phi0))==0

R=1/s.sqrt(2)
assert s.simplify(T(R)-qstar)==0
beta_exp=s.simplify(R**2/qstar)
theta=s.simplify(1/beta_exp)
assert s.simplify(beta_exp-(3+2*s.sqrt(2))/2)==0
assert s.simplify(theta-(6-4*s.sqrt(2)))==0
# beta>1: exp(beta)>11/4, whereas e<8/3+5/96=87/32<11/4.
assert beta_exp>s.Rational(11,4)
assert s.Rational(8,3)+s.Rational(5,96)==s.Rational(87,32)<s.Rational(11,4)
a=s.sqrt(2)/2; g=s.Integer(1)
mass_bound=s.simplify(a/(g-a))
C=s.simplify(8*(1+star**(2*g)*mass_bound)-1)
assert s.simplify(mass_bound-(1+s.sqrt(2)))==0
assert s.simplify(C-(8*s.sqrt(2)-1))==0
assert s.simplify(A.subs(q,s.Rational(1,2)))==s.Rational(80,9)
assert C>s.Rational(80,9)

result={
  'status':'pass',
  'arithmetic':'exact SymPy algebra and differentiation',
  'selfdual_radius':str(star),
  'selfdual_rho':str(qstar),
  'conformal_involution_and_Jacobian':'pass',
  'selfdual_scale':[str(t) for t in scales],
  'phi_moment':[str(phi0),str(phi1)],
  'epsilon_moment':[str(eps0),str(eps1)],
  'mixed_crossed_norm_and_energy':[str(odd0),str(odd1)],
  'scalar_four_jet_parameter_count':sum(1 for i in range(5) for j in range(3) if i+2*j<=4),
  'gap_assumption':'g>sqrt(2)*delta; not implied by unitarity alone',
  'free_phi_mass_upper':str(mass_bound),
  'free_phi_larger_Gram_upper':str(C),
  'tail_geometric_ratio':str(theta),
  'minimum_tail_cutoff':3,
}
assert result['scalar_four_jet_parameter_count']==9
print(json.dumps(result,indent=2))
