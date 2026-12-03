"""Exact reduced 6789 residue and interval endpoints; run with uv --with sympy."""
from itertools import combinations
from math import comb
import sympy as s
h=s.Symbol('h')
I=range(5);J=range(5,9)
K=[(-1)**j*comb(8,j) for j in range(9)]
E=s.Matrix([1,6,36,1]); V=s.Matrix([0,1,12,3])
C=[s.Matrix([1,i,i*i,-h*int(i==1)]) for i in range(1,6)]+[E+j*V for j in range(4)]
def minr(cols):return s.expand(s.Matrix.hstack(*cols).det())
def move(e): return [c+e*k for k,c in zip(K,C)]
aff={}
for i in [1,2,3,4,8,9]:
    S=sorted((i-1+j)%9 for j in range(4))
    a=minr([C[j] for j in S])
    aff[i]=(a,*(s.factor(minr([Z[j] for j in S])-a) for Z in [move(E),move(V)]))
# 7,8 in E,V frame: (1,1),(1,2); determinant after translations
q0=1
Qaff=(q0, 2*K[6]-K[7], K[7]-K[6])
pairs=[(1,2),(1,4),(2,8),(3,4),(4,8),(8,9)]
def val(a,t):return s.cancel(a[0]+a[1]*t[0]+a[2]*t[1])
ss=0
coefficients={}
roots={}
for i,j in pairs:
    M=s.Matrix([aff[i][1:],aff[j][1:]])
    D=s.factor(M.det())
    assert D != 0
    # The normal convention takes |D| on the h>0 side, then rationally continues.
    sign=s.sign(s.expand(D).as_leading_term(h).subs(h,1))
    t=[s.cancel(x) for x in M.inv()*s.Matrix([-aff[i][0],-aff[j][0]])]
    passives=[val(a,t) for k,a in aff.items() if k not in (i,j)]
    q=val(Qaff,t)
    assert q and all(passives)
    F=s.factor(1/(sign*D*q*s.prod(passives)))
    coefficients[i,j]=s.limit(h*F,h,0,dir='+')
    roots[i,j]=s.limit(t[0],h,0,dir='+')
    ss+=F
expected=s.Rational(931852691201,28379032139979480960000)
assert coefficients == {
    (1,2): s.Rational(54872,1482030727051875),
    (1,4): -s.Rational(7,1627971510000),
    (2,8): s.Rational(707281,6376864247994240000),
    (3,4): 0, (4,8): 0, (8,9): 0,
}
assert s.limit(h*ss,h,0,dir='+') == expected
H=s.factor(s.Matrix.hstack(*[C[j].col_join(s.Matrix([K[j]])) for j in I]).det())
assert H == 660*h
print('H-normalized coefficient (common orientation stripped):',660*expected)

u=s.Symbol('u')
P=[c.subs(h,0)+(E*u-V*u/3)*k for c,k in zip(C,K)]
lows=[]; highs=[]
for S in combinations(range(9),4):
    f=minr([P[j] for j in S])
    if f.coeff(u) !=0:
        (lows if f.coeff(u)>0 else highs).append((-f.subs(u,0)/f.coeff(u),''.join(str(j+1) for j in S)))
lo=max(x for x,_ in lows);hi=min(x for x,_ in highs)
assert (lo,hi) == (-s.Rational(2,683),s.Rational(1,456))
assert [S for x,S in lows if x==lo] == ['1236','1237','1238','1239']
assert [S for x,S in highs if x==hi] == ['2346','2347','2348','2349']
assert roots[1,2] == hi
assert roots[1,4] == s.Rational(1,84) > hi
assert roots[2,8] == s.Rational(1,29) > hi
assert sum(coefficients.values()) != coefficients[1,2]
print('Positive interval:',lo,hi,'; the two other polar roots are outside.')

# Adapted one-dimensional contour: restrict to A=0 before taking the limit.
# Starting with u=t1, solve D1=A=0 for t2; the Jacobian is abs(D1_t2).
T=(u, s.cancel(-(aff[1][0]+aff[1][1]*u)/aff[1][2]))
A2=abs(aff[1][2].subs(h,0))
B_over_H=s.cancel(val(aff[2],T)/H).subs(h,0)
factors={
    'opening':B_over_H,
    'Q':val(Qaff,T).subs(h,0),
    **{str(i):val(aff[i],T).subs(h,0) for i in (3,4,8,9)},
}
factors={k:s.expand(v) for k,v in factors.items()}
assert all(f.subs(u,0)>0 and f.coeff(u)!=0 for f in factors.values())
poles={k:-v.subs(u,0)/v.coeff(u) for k,v in factors.items()}
assert len(set(poles.values()))==6
assert poles['opening']==hi and poles['9']==lo
omega=1/(A2*s.prod(factors.values()))
rr={k:s.cancel(1/(A2*v.coeff(u)*s.prod(
    f.subs(u,poles[k]) for j,f in factors.items() if j!=k
))) for k,v in factors.items()}
assert sum(rr.values())==0
matches={(1,2):'opening',(1,4):'4',(2,8):'8'}
for pair,k in matches.items():
    assert -rr[k]==660*coefficients[pair]
assert -sum(r for k,r in rr.items() if poles[k]>0)==sum(
    r for k,r in rr.items() if poles[k]<0)==660*expected
assert s.degree(s.denom(s.cancel(omega)),u)==6
print('Vertical contour factor roots:',poles)

# Staircase decomposition of the Fourier/Laplace section.
L=sorted(v for v in poles.values() if v<0)
R=sorted(v for v in poles.values() if v>0)
def staircase(L,R,i=0,j=0):
    g=R[j]-L[i]
    if i==len(L)-1 and j==len(R)-1:
        return 1/g
    return ((staircase(L,R,i+1,j) if i+1<len(L) else 0)+
            (staircase(L,R,i,j+1) if j+1<len(R) else 0))/g

assert staircase(L,R)/(A2*s.prod(abs(f.coeff(u)) for f in factors.values()))==660*expected

# A reached Q-versus-D4 endpoint collision: align exterior 6,7,8.
d=s.Symbol('delta',positive=True)
Cb=[c.subs(h,0) for c in C]
Cb[5]=E+(2-2*d)*V
Cb[6]=E+(2-d)*V
Z=[c+(E-V/3)*k*u for c,k in zip(Cb,K)]
fp={'opening':factors['opening'],
    'Q':s.expand(s.det(s.Matrix([[1+K[i]*u for i in (6,7)],
                                 [2-d-K[6]*u/3,2-K[7]*u/3]]))),
    **{str(i):minr([Z[j] for j in sorted((i-1+n)%9 for n in range(4))])
       for i in (3,4,8,9)}}
assert all(s.expand(f).subs(d,1)==factors[k] for k,f in fp.items())
bracket=minr([Cb[i-1].col_join(s.Matrix([K[i-1]])) for i in (4,5,6,7,8)])
assert bracket == -360*d
positivenormal=-bracket
left,right=[-fp[k].subs(u,0)/fp[k].coeff(u) for k in ('Q','4')]
assert s.limit((right-left)/d,d,0)==s.Rational(5,294)
assert all(fp[k].subs({u:0,d:0})>0 for k in ('opening','3','8','9'))
gapslope=s.limit((right-left)/positivenormal,d,0)
passive=s.prod(fp[k].subs({u:0,d:0}) for k in ('opening','3','8','9'))
norm=s.cancel(1/(gapslope*A2*abs(fp['Q'].coeff(u).subs(d,0)*fp['4'].coeff(u).subs(d,0))*passive))
lp=[-fp[k].subs(u,0)/fp[k].coeff(u) for k in ('3','9','Q')]
rp=[-fp[k].subs(u,0)/fp[k].coeff(u) for k in ('4','opening','8')]
scale=A2*s.prod((-1 if k in ('4','opening','8') else 1)*f.coeff(u) for k,f in fp.items())
assert s.limit(s.cancel(positivenormal*staircase(lp,rp)/scale),d,0)==norm
print('Positive augmented 9123 bracket times contour, at the reached 678 collision:',norm)

# Independent source corner calculation, with ordered relative sign.
beta=1/fp['opening'].subs({u:0,d:0})
eta=1/(fp['Q'].coeff(u).subs(d,0)*gapslope)
j_ax=-aff[1][2].subs(h,0)*fp['4'].coeff(u).subs(d,0)
assert (beta,eta,j_ax)==(165,252,-990*588)
assert -j_ax/(beta*eta)>0
assert beta*eta/(-j_ax*s.prod(fp[k].subs({u:0,d:0}) for k in ('3','8','9')))==norm
print('Independent source-corner normalization and ordered sign: +',norm)

# Mixed endpoint collision: the 123 triple and 67 exterior pair degenerate.
Cs=[c.subs(h,0) for c in C]
Cs[0]=d*Cs[0]+(1-d)*(2*Cs[1]-Cs[2])
Cs[5]=E+(1-d)*V
Zm=[c+(E-V/3)*k*u for c,k in zip(Cs,K)]
def cols(S,Z=Zm):
    return [Z[j-1] for j in S]
def min_m(S,Z=Zm):
    return minr(cols(S,Z))
def at_corner(f):
    return f.subs({d:0,u:0})
minors={S:min_m(S) for S in combinations(range(1,10),4)}
assert all(at_corner(v)>=0 for v in minors.values())
assert {S for S,v in minors.items() if at_corner(v)==0 and 2<=sum(j<=5 for j in S)<=3} == (
    {(1,2,3,j) for j in range(6,10)} | {(*ij,6,7) for ij in combinations(range(1,6),2)})
k4=s.expand(minr([Zm[j-1][:3,0].col_join(s.Matrix([K[j-1]])) for j in (1,2,3,4)]))
triple234=s.det(s.Matrix.hstack(*[c[:3,0] for c in cols((2,3,4))]))
Fm={'opening':s.cancel(-triple234/k4),'Q':factors['Q'],
    '3':min_m((3,4,5,6)), '4':min_m((4,5,6,7)), '8':min_m((1,2,8,9)), '9':min_m((1,2,3,9))}
assert all(s.expand(f.subs(d,1))==factors[k] for k,f in Fm.items())
Pm=minr([Cs[j-1].col_join(s.Matrix([K[j-1]])) for j in (1,2,3,6,7)])
assert Pm == 3*d*(192*d+659) or s.expand(Pm-3*d*(192*d+659))==0
Lm,Rm=[-Fm[k].subs(u,0)/Fm[k].coeff(u) for k in ('9','4')]
gm=s.limit((Rm-Lm)/Pm,d,0)
assert gm==s.Rational(1,146160)
assert s.limit(Fm['9'].subs(u,Rm)/Pm,d,0)==s.Rational(5,168)
A2m=at_corner(-3*k4)
jm=A2m*at_corner(Fm['4'].coeff(u))
assert (A2m,jm)==(270,-270*336)
cof=[s.Matrix.hstack(*cols((2,3,4,9),[c.subs(d,0) for c in Cs])).inv()*
     Cs[j-1].subs(d,0) for j in (6,7,8)]
assert [v[2] for v in cof]==[s.Rational(29,10),s.Rational(29,10),s.Rational(29,20)]
assert all(v[3]>0 for v in cof)
bm=1/at_corner(Fm['opening'])
tm=at_corner(Fm['9'].coeff(u))*gm
passive_m=s.prod(at_corner(Fm[k]) for k in ('Q','3','8'))
source_m=bm/(tm*abs(jm)*passive_m)
assert (bm,tm,passive_m,source_m)==(45,s.Rational(5,168),232,s.Rational(1,13920))
print('Independent mixed-corner normalization, positive ordered sign: +',source_m)
Fm={k:s.expand(f) for k,f in Fm.items()}
Lm_all=[-Fm[k].subs(u,0)/Fm[k].coeff(u) for k in ('3','Q','9')]
Rm_all=[-Fm[k].subs(u,0)/Fm[k].coeff(u) for k in ('4','opening','8')]
mm=-3*k4*s.prod((-1 if k in ('4','opening','8') else 1)*f.coeff(u)
                for k,f in Fm.items())
assert s.limit(s.cancel(Pm*staircase(Lm_all,Rm_all)/mm),d,0)==source_m
