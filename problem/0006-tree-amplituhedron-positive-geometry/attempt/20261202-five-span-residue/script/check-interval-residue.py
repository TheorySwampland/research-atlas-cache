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
