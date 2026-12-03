"""Exact replay of the 23 fusion/6789 overlap (SymPy)."""
from math import comb
import sympy as s

h,d,u=s.symbols('h delta u')
K=[(-1)**j*comb(8,j) for j in range(9)]
E=s.Matrix([1,6,36,1])
V=s.Matrix([0,1,12,3])
C=[s.Matrix([1,i,i*i,-h*int(i==1)]) for i in range(1,6)]+[E+j*V for j in range(4)]
C[2]=C[1]+d*(C[2]-C[1])
def det(cols):
    return s.expand(s.Matrix.hstack(*cols).det())
def cyc(i):
    return sorted((i-1+j)%9 for j in range(4))
def minor(S,Z=C):
    return det([Z[j] for j in S])
def move(e):
    return [c+k*e for c,k in zip(C,K)]
def augmented(S):
    return det([C[j].col_join(s.Matrix([K[j]])) for j in S])

I=(1,2,3,4,8,9)
aff={}
for i in I:
    c=minor(cyc(i))
    aff[i]=[c,minor(cyc(i),move(E))-c,minor(cyc(i),move(V))-c]
def evaluate(a,t):
    return a[0]+a[1]*t[0]+a[2]*t[1]
def origin(x):
    return x.subs({d:0,h:0})
H=augmented(range(5))
F=minor((1,2,5,8))
assert H.subs(d,0)==216*h
assert F==87*d
M=s.Matrix([aff[i][1:] for i in (1,2)])
right=s.Matrix([-aff[1][0],-aff[2][0]])
DM=s.factor(M.det())
assert DM.subs(d,0)==-279936*h
assert s.cancel(DM/H).subs({h:0,d:0})==-1296
assert all(s.denom(s.cancel(v/H)).subs({h:0,d:0})!=0 for v in M.adjugate()*right)
t=[s.cancel(x/DM) for x in M.adjugate()*right]
assert all(origin(x)==0 for x in t)
assert s.cancel(evaluate(aff[9],t)/F).subs({h:0,d:0})==s.Rational(5,9)
assert [origin(evaluate(aff[i],t)) for i in (3,4,8)]==[6,3,51]
Q=[1,2*K[6]-K[7],K[7]-K[6]]
assert origin(evaluate(Q,t))==1
coefficient=1/(s.Integer(1296)*s.Rational(5,9)*6*3*51)
assert coefficient==s.Rational(1,660960)

for ij, determinant, zeros in (
    ((1,4),-163296,[2]), ((2,8),958392,[1]), ((3,4),-889056,[]),
    ((4,8),257040,[]), ((8,9),-93636,[])):
    N=s.Matrix([aff[i][1:] for i in ij])
    N0=N.applyfunc(origin)
    assert N0.det()==determinant
    tt=N0.inv()*s.Matrix([-origin(aff[i][0]) for i in ij])
    assert [i for i in I if i not in ij and origin(evaluate(aff[i],tt))==0]==zeros
    assert origin(evaluate(Q,tt))!=0
    if zeros:
        T=N.inv()*s.Matrix([-aff[i][0] for i in ij])
        f=s.cancel(evaluate(aff[zeros[0]],T)/H)
        assert origin(f).is_finite and origin(f)!=0

T=s.expand(evaluate(aff[9],(u,-u/3)).subs(h,0))
# For the opening factor set A=0 before taking the H-normalized limit.
line=(u,s.cancel((-aff[1][0]-aff[1][1]*u)/aff[1][2]))
O=s.expand(s.cancel(evaluate(aff[2],line)/H).subs(h,0))
assert origin(T.coeff(u))==6120 and origin(O.coeff(u))==-2
L=-T.subs(u,0)/T.coeff(u)
R=-O.subs(u,0)/O.coeff(u)
assert s.limit((R-L)/d,d,0)==s.Rational(20,6120)+s.Rational(2,432)
gap=s.limit((R-L)/F,d,0)
assert 1/(648*6120*2*gap*6*3*51)==coefficient
print("23 fusion/6789 overlap, ordered reduced coefficient:",coefficient)
