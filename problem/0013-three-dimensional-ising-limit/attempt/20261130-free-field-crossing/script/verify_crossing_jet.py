"""Exact symmetric crossing-jet and finite-cone verification.

Run: uv run --no-project python script/verify_crossing_jet.py
SymPy/stdlib only. The matrix is derived from coordinate cross-ratios,
including separate bra/ket midpoint derivatives, before comparison with
the compact formula. No numerical optimization is used.
"""
import sympy as s
import json,time
q,c,r,b,k=s.symbols('q c r b k',real=True)
G0,Gu,Gv,Guu,Guv,Gvv=s.symbols('G0 Gu Gv Guu Guv Gvv')
jet=s.Matrix([G0,Gu,Gv,Guu,Guv,Gvv])
a=1+q*q+2*q*c; z=1+q*q-2*q*c
U=16*q*q/a**2; V=z*z/a**2
u0,v0=s.symbols('u0 v0')
F=G0+Gu*(U-u0)+Gv*(V-v0)+(Guu*(U-u0)**2+2*Guv*(U-u0)*(V-v0)+Gvv*(V-v0)**2)/2
QU=U*4*q*q*(4*(c+q)**2-a)/a**2
QV=4*q*q*((z-4*(c-q)**2)/a**2+z*z*(4*(c+q)**2-a)/a**4)
QF=QU*(Gu+Guu*(U-u0)+Guv*(V-v0))+QV*(Gv+Guv*(U-u0)+Gvv*(V-v0))
D=lambda f:q*s.diff(f,q)
J=lambda f:2*c*s.diff(f,c)-(1-c*c)*s.diff(f,c,2)
qstar=3-2*s.sqrt(2)
def ev(f):
    val=f.subs({u0:s.Rational(1,4),v0:s.Rational(1,4),c:1})
    return s.simplify(s.expand(val).subs(q,qstar))
H=s.zeros(4)
H[0,0]=G0-1
H[0,1]=H[1,0]=ev(D(F))
H[0,2]=H[2,0]=ev(QF)
H[0,3]=H[3,0]=ev(J(F))
H[1,1]=ev(D(D(F)))
H[1,2]=H[2,1]=ev(D(QF))
H[1,3]=H[3,1]=ev(D(J(F)))
H[2,3]=H[3,2]=ev(J(QF))
H[3,3]=ev(J(J(F)))
axis=[s.Matrix([1,0,0]),s.Matrix([0,1,0]),s.Matrix([0,0,1])]
y=r*axis[2]
h=lambda p,v:1-2*p.dot(v)+p.dot(p)*v.dot(v)
signs=[-1,-1,1]
Q2=s.Integer(0)
for i in range(3):
    for j in range(3):
        p1=b*axis[i]+y; p2=b*axis[i]-y
        v1=k*axis[j]+y; v2=k*axis[j]-y
        den=s.expand(h(p1,v2)*h(p2,v1))
        num=s.expand(h(p1,v1)*h(p2,v2))
        # Only need b^<=2 k^<=2 expansion, and all first derivatives vanish.
        den0=den.subs({b:0,k:0}); num0=num.subs({b:0,k:0})
        d=s.Poly(s.expand(den/den0-1),b,k)
        eps=sum(coef*b**ij[0]*k**ij[1] for ij,coef in d.terms() if ij[0]<=2 and ij[1]<=2)
        inv=s.Poly(s.expand(1-eps+eps**2),b,k)
        inv=sum(coef*b**ij[0]*k**ij[1] for ij,coef in inv.terms() if ij[0]<=2 and ij[1]<=2)/den0
        uv=[s.Poly(s.expand(16*r**4*inv),b,k),s.Poly(s.expand(num*inv),b,k)]
        W=[]
        for P in uv:
            W.append([2*P.coeff_monomial(b**2),2*P.coeff_monomial(k**2),P.coeff_monomial(b*k),4*P.coeff_monomial(b*b*k*k)])
        second=Gu*W[0][3]+Gv*W[1][3]
        for l in range(2):
            for m in range(2):
                gij=[[Guu,Guv],[Guv,Gvv]][l][m]
                second+=gij*(W[l][0]*W[m][1]+2*W[l][2]*W[m][2])
        term=s.factor(r**4*signs[i]*signs[j]*second)
        Q2+=term
Q2=s.factor(Q2)
H[2,2]=s.simplify(Q2.subs(r,s.sqrt(2)-1))
H=H.applyfunc(s.expand)
# s-channel G(U,V)=(U/V)^delta G(V,U).
x,y,delta=s.symbols('x y delta')
f=G0+Gu*x+Gv*y+(Guu*x*x+2*Guv*x*y+Gvv*y*y)/2
cross=(1+4*x)**delta*(1+4*y)**(-delta)*f.xreplace({x:y,y:x})
relations=[]
for i,j in [(1,0),(0,1),(2,0),(1,1),(0,2)]:
    relations.append(s.factor(s.diff(f-cross,x,i,y,j).subs({x:0,y:0})))
sol=s.solve(relations,[Gu,Guu],dict=True)[0]
Hc=H.subs(sol).applyfunc(s.factor)
# Store sympy serializable expression for a follow-up exact SDP audit.

M,Y,Z,T=s.symbols('M Y Z T',real=True)
solution=s.solve([Hc[0,0]-M,Hc[0,3]-Y,Hc[1,1]-Z,Hc[3,3]-T],
                 [G0,Gv,Guv,Gvv],dict=True)[0]
Hm=Hc.subs(solution).applyfunc(s.simplify)
cstar=-3+9*s.sqrt(2)/4
change=s.eye(4); change[2,1]=-cstar
Hcompact=(change*Hm*change.T).applyfunc(s.simplify)
n=delta*(M+1)
BJ=s.sqrt(2)*(Z/2+(delta+s.Rational(1,2))*Y-(delta-s.Rational(1,4))*n)
expected=s.Matrix([
    [M,s.sqrt(2)*n,0,Y],
    [s.sqrt(2)*n,Z,3*s.sqrt(2)*n/8,BJ],
    [0,3*s.sqrt(2)*n/8,15*n/16+Y/2+3*Z/4,3*n/2+Y/2],
    [Y,BJ,3*n/2+Y/2,T],
])
assert (Hcompact-expected).applyfunc(s.simplify)==s.zeros(4)
assert s.simplify(6*qstar**2/(1-qstar**2)-cstar)==0

# Independent free kernel and Q^2 formula from direct Wick differentiation.
free_jet={G0:s.Rational(5,2),Gu:3,Gv:-2,Guu:-6,Guv:-4,Gvv:12}
Hfree=H.subs(free_jet).applyfunc(s.simplify)
q2_wick=32*r**6*(9*r**16+254*r**12+660*r**8+282*r**4+11)/((r-1)**6*(r+1)**6*(r*r+1)**6)
assert s.simplify(q2_wick.subs(r,s.sqrt(2)-1)-Hfree[2,2])==0
free_moment={M:s.Rational(3,2),Y:s.Rational(3,4),Z:s.Rational(21,8),T:6,delta:s.Rational(1,2)}
assert (Hcompact.subs(free_moment)-change*Hfree*change.T).applyfunc(s.simplify)==s.zeros(4)
minor=[s.simplify(Hfree[:i,:i].det()) for i in range(1,5)]
assert minor==[s.Rational(3,2),s.Rational(13,16),s.Rational(1125,512),s.Rational(4131,2048)]

# Positive false-atom witness for this finite cone before adding external null.
Delta=s.Rational(7,2)
v=s.Matrix([1,Delta,-cstar*Delta,6])
w=s.Rational(1,100)
residual=Hcompact.subs(free_moment)-w*v*v.T
residual_minor=[s.simplify(residual[:i,:i].det()) for i in range(1,5)]
assert all(bool(value>0) for value in residual_minor)
gap_residual=s.simplify(s.sqrt(2)/2*(s.Rational(3,2)+1)-s.Rational(3,2)-(Delta-1)*w)
assert gap_residual==-s.Rational(61,40)+5*s.sqrt(2)/4
assert bool(gap_residual>0)

# Exact dual identity and analytic recession-family limit.
a,g,E,wvar=s.symbols('a g E wvar',real=True)
Lgap=a*(M+1)-g*M-(E-g)*wvar
assert s.expand(Lgap+(g-a)*(M-wvar)-(a-(E-a)*wvar))==0
vgen=s.Matrix([1,E,-cstar*E,6])
large=Hcompact.subs({T:Z,Y:6*wvar+1})-wvar*vgen*vgen.T
Binf=large[1:,1:].diff(Z).applyfunc(s.simplify)
assert Binf==s.Matrix([[1,0,1/s.sqrt(2)],[0,s.Rational(3,4),0],[1/s.sqrt(2),0,1]])
assert s.factor(Binf.det())==s.Rational(3,8)
exact_sup=s.simplify((s.sqrt(2)/2)/(Delta-s.sqrt(2)/2))
assert s.simplify(exact_sup-(2+7*s.sqrt(2))/47)==0

# Algebraic checks for the outer-radius cap and strict primary bound.
C=s.symbols('C',positive=True)
B=(15*delta/s.Integer(16)+s.sqrt(2)*delta/2)*g/(g-s.sqrt(2)*delta)+5*C/7
free_C=8*s.sqrt(2)-1
free_B=s.simplify(B.subs({delta:s.Rational(1,2),g:1,C:free_C}))
assert s.simplify(free_B-(162+1497*s.sqrt(2))/224)==0
energy=s.symbols('energy',nonnegative=True)
assert s.expand(2*(energy**4+energy**2)-energy**2*(energy+1)**2-energy**2*(energy-1)**2)==0
# exp(2)>sum_{k=0}^4 2^k/k! = 7, with a strictly positive remaining series.
assert sum(s.Integer(2)**k/s.factorial(k) for k in range(5))==7

# Exact normalization-ray gap and the source formula's radial sign check.
K=8*q*(1+q*q)/(1-q*q)**2
DK=q*s.diff(K,q)
ray_slope=s.factor((DK-(K+1)/2).subs(q,s.Rational(1,64)))
assert ray_slope==-s.Rational(60054055423,137338314750)
ray_cap=s.factor(-s.Rational(1,2)/ray_slope)
assert ray_cap==s.Rational(68669157375,60054055423)
source_scalar=s.integrate(16*(4*c*c-2),(c,-1,1))/2
assert source_scalar==-s.Rational(32,3)

result={
    'status':'pass',
    'arithmetic':'exact SymPy differentiation and algebra; no numerical solver',
    'selfdual_radius':'sqrt(2)-1',
    'compact_variable':['M','Y','Z','T'],
    'compact_probe':['1','D','Q-c_star D','J^2'],
    'c_star':str(cstar),
    'matrix_derivation':'all entries from reduced jets; Q^2 uses independent midpoint variables',
    'free_gram':[[str(x) for x in row] for row in Hfree.tolist()],
    'free_leading_minor':[str(x) for x in minor],
    'false_atom_witness':{'energy':'7/2','mass':'1/100',
        'residual_leading_minor':[str(x) for x in residual_minor],
        'residual_gap':str(gap_residual),
        'scope':'finite cone before adding external-null constraint; not a physical atom'},
    'small_cone_supremum':str(exact_sup),
    'small_cone_limit_matrix':[[str(x) for x in row] for row in Binf.tolist()],
    'gap_assumption':'g>sqrt(2)*delta',
    'outer_cap_R_variance_free_parameter':str(free_B),
    'normalization_ray_cut_at_radius_1_over_8':str(ray_cap),
    'literal_source_candidate_E4_spin0_coefficient':str(source_scalar),
}
print(json.dumps(result,indent=2))
