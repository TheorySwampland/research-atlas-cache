"""Positive lifts and normalized triangle residue at a first exterior degeneration."""
from fractions import Fraction as F
from itertools import combinations
from sympy import QQ
from sympy.polys.rings import ring

R, lam = ring("lam", QQ)


def det(rows):
    if len(rows)==1:
        return rows[0][0]
    return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in rows[1:]])
               for j,v in enumerate(rows[0]) if v)


eta = (-56, 70, -56, 28, -8, 1)
a = b = c = F(1,10**6)
A, B = 56*a, 56*a+166*c
d = (F(1), 1/(1+A), 1/(1+B))
eps0 = -2268*b/(1+B-574*b)
assert eps0 == -F(21,9256)


def exterior(eps):
    return [[1,i,w] for i,w in enumerate((0,0,eps,2,5,9))]


def lift_dirs(E):
    v = [u-F(11,7)*w for u,w in zip(E[0],E[1])]
    D = [a*u+b*w+c*h for u,w,h in zip(E[0],E[5],v)]
    vertices = [D, [(b*w+c*h)/(1+A) for w,h in zip(E[5],v)],
                [b*w/(1+B) for w in E[5]], [0,0,0]]
    return D,vertices


def weights(E,T):
    shifted=[[u-eta[j]*v for u,v in zip(e,T)] for j,e in enumerate(E)]
    return [det(shifted[j:j+3]) for j in range(4)]


def coarea_rows(vertex_weights):
    n=len(vertex_weights)-1
    simplex=[[int(i==j) for i in range(n)]+[0] for j in range(n)]
    simplex += [[-1]*n+[1]]
    return simplex+[[vertex_weights[i][j]-vertex_weights[-1][j] for i in range(n)]
                   +[vertex_weights[-1][j]] for j in range(4)]


def physical(eps,z4,expected_count,extra):
    E = exterior(eps)
    D, M = lift_dirs(E)
    T = [sum(v[i] for v in M[:3])*(1-z4)/3 for i in range(3)]
    ex = [[u-eta[j]*v for u,v in zip(e,T)] for j,e in enumerate(E)]
    assert det([ex[i] for i in (0,1,5)])>0
    # d1 = 5 T, d2 = (40/3) (D-T) with the actual n=9 kernel.
    c1 = [1,0,0,0]
    c2 = [2,*[10*u for u in T]]
    c3 = [3,*[15*u+40*(v-u) for u,v in zip(T,D)]]
    C = [c1,c2,c3]+[[0,*e] for e in ex]
    ix=list(combinations(range(9),4))
    S={j:det([C[i] for i in j]) for j in ix}
    if extra is not None:
        assert sum(p>0 for p in S.values())==expected_count
    neg=[j for j,p in S.items() if p<0]
    if extra is None:
        assert len(neg)==3 and all(set((3,4,5))<=set(j) for j in neg)
        return
    assert not neg
    Z=[[i**j for j in range(8)] for i in range(1,10)]
    edges=[(i,(i+1)%9) for i in range(9)]
    faces={tuple(sorted(set(k+l))) for k,l in combinations(edges,2) if len(set(k+l))==4}
    zeros=[]
    for I in faces:
        p=sum(S[J]*det([Z[i] for i in (*J,*I)]) for J in ix if not set(J)&set(I))
        if not p:
            zeros.append("".join(str(i+1) for i in I))
    assert set(zeros)=={"1234","1239"}|extra
    assert len(zeros)<len(faces)  # nonzero target bracket proves projected rank four


physical(eps0,F(0),105,{"1789"})
physical(eps0+F(1,10**4),F(1,100),111,set())
physical(eps0+F(1,10**4),F(1,10),111,None)


def lead(poly):
    poly=R(poly)
    e=min(poly)
    return e[0],poly[e]


def weighted_residue(rows,xi,pole_order):
    n=len(xi); total=QQ.zero; count=0
    for I in combinations(range(len(rows)),n):
        g=[rows[i][:n] for i in I]
        p=det(g)
        if not p:
            continue
        vd,cd=lead(p)
        dirs=[det(g[:i]+[xi]+g[i+1:]) for i in range(n)]
        if any(not q or lead(q)[1]*cd<=0 for q in dirs):
            continue
        powr=vd*(len(rows)-n-1)
        coef=cd**(len(rows)-n)/abs(cd)
        for j in range(len(rows)):
            if j not in I:
                e,v=lead(det([rows[i] for i in (*I,j)]))
                powr-=e
                coef/=v
        assert powr>=pole_order
        if powr==pole_order:
            total+=coef
            count+=1
    assert count==6
    return total


def tetrahedron():
    eps=(lam-2268*b)/(1+B-574*b)
    E=exterior(eps)
    _,M=lift_dirs(E)
    P=[weights(E,T) for T in M]
    assert [row[0] for row in P]==[lam*d[0],lam*d[1],lam*d[2],eps]
    return coarea_rows(P)


def triangle():
    E=exterior(eps0)
    _,M=lift_dirs(E)
    return coarea_rows([[d[i],*weights(E,M[i])[1:]] for i in range(3)])


result=weighted_residue(tetrahedron(),[11,151,179],-1)
assert result==weighted_residue(tetrahedron(),[-127,97,43],-1)
assert result==weighted_residue(triangle(),[13,37],0)
assert result==weighted_residue(triangle(),[-17,31],0)
print("Reached wall, clipped and excluded lifts, and both normalized Laurent comparisons verified.")
