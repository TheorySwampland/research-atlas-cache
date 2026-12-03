"""Exact divided-difference prefactors and orientation in the [1569] pivot."""
from collections import Counter
import sympy as s

g1,g2,g3,g4=s.symbols('g1 g2 g3 g4',positive=True)
g=(g1,g2,g3,g4)
D=s.Matrix([[-1/g1-1/g2,1/g2,0],
            [1/g2,-1/g2-1/g3,1/g3],
            [0,1/g3,-1/g3-1/g4]])
assert s.factor(D.det()*s.prod(g))==-sum(g)
assert s.cancel(
    D.det().subs(g4,1-g1-g2-g3)*s.prod(g).subs(g4,1-g1-g2-g3))==-1
# Consecutive normalized columns reconstruct from their first secant
# and the successive differences; the chosen first ordinate and secant vanish.
def consecutives(gaps, Z, Y):
    X=z=y=dz=dy=0
    cols=[s.Matrix([1,X,z,-y])]
    for i,G in enumerate(gaps):
        if i:
            dz+=Z[i-1];dy+=Y[i-1]
        X+=G;z+=G*dz;y+=G*dy
        cols.append(s.Matrix([1,X,z,-y]))
    return cols
z1,z2,z3,t1,t2,t3=s.symbols('z1 z2 z3 t1 t2 t3')
Z=(z1,z2,z3);Y=(t1,t2,t3)
col=consecutives(g,Z,Y)
matdet=lambda cols:s.Matrix.hstack(*cols).det()
e3=s.eye(4)[:,2]
e4=s.eye(4)[:,3]
D9=s.factor(matdet(col[:3]+[e4])/g1/g2)
A=s.factor(matdet(col[:4])/g1/g2/g3)
B=s.factor(matdet(col[1:])/g2/g3/g4)
D3=s.factor(matdet(col[2:]+[e3])/g3/g4)
assert [D9,A,B,D3]==[z1,t1*z2-t2*z1,t2*z3-t3*z2,t3]
assert s.Matrix([D9,A,B]).jacobian(Z).det()==t1*t2
m_count=Counter("123"+"1234"+"2345"+"345"+"45"+"12")
g_count=Counter("12"+"123"+"234"+"34"+"4"+"1")
assert all(m_count[i]==4 for i in "234") and all(g_count[i]==3 for i in "1234")

# Orientation: lex pivot columns, then three normals, full base, five tests.
old=[*(f'{t}{i}' for i in "234" for t in ('m','x','Z','y')),'h7','h8','j1','j2']
new=[*(f'Z{i}' for i in "234"),*(f'm{i}' for i in "234"),
     *(f'x{i}' for i in "234"),'h7','h8',*(f'y{i}' for i in "234"),'j1','j2']
perm=[old.index(i) for i in new]
parity=(-1)**sum(perm[i]>perm[j] for i in range(len(perm)) for j in range(i+1,len(perm)))
# Three signed inside coordinate changes and one exterior reorder, then
# the two negative divided-difference determinants.
sign=(-1)**3*(-1)*(-1)**2*parity
assert sign==1
print("Unit base magnitude; ordered (D9,A,B) residue sign relative to lex pivot volume:",sign)
