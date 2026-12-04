"""Exact contiguous 1234 residue: full fans and reduced weighted fiber."""
from itertools import combinations
from math import comb, prod
from sympy import QQ
from sympy.polys.rings import ring

R,x=ring("x",QQ)


def det(rows):
    if len(rows)==1:
        return rows[0][0]
    return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in rows[1:]])
               for j,v in enumerate(rows[0]) if v)


def base(t):
    return [-(t-4)*(t-5)*(t-6),1,t,t*t]


k=[(-1)**i*comb(8,i) for i in range(9)]
C=[base(t) for t in range(4)]
C.extend([[0,*[sum(u**j *  base(j+4)[i] for j in range(3)) for i in (1,2,3)]]
          for u in (1,2,4,7,11)])
ix=list(combinations(range(9),4))
edges=[(i,(i+1)%9) for i in range(9)]
facets={tuple(sorted(a+b)) for a,b in combinations(edges,2) if not set(a)&set(b)}
source={J:det([C[i] for i in J]) for J in ix}
assert all(v>=0 and (v>0)==(min(J)<4) for J,v in source.items())
def br(S,I):
    return sum(v*prod(j-i for i,j in combinations(J+I,2))
               for J,v in S.items() if not set(J)&set(I))
assert {I for I in facets if not br(source,I)}=={(0,1,2,3)}
C[-1][0]=-x
L=[]
for j in range(9):
    J=sorted((j+i)%9 for i in range(4))
    L.append([R(det([C[i][:d]+[k[i]]+C[i][d+1:] for i in J]))
              for d in range(4)]+[R(det([C[i] for i in J]))])


def atzero(p):
    return p.get((0,),0)


rho=atzero(L[4][0])
rhop=atzero(L[5][0])
assert rho*rhop<0
assert L[4][0]==rho and L[5][0]==rhop
reduced=[[atzero(v) for v in row[1:]] for j,row in enumerate(L) if j not in (4,5)]
assert all(not v%x for v in L[5][1:])
reduced.append([atzero(v/x) for v in L[5][1:]])
X=QQ(1,10**8)
top_shift=-X*reduced[-1][-1]/(2*rhop)
Copen=[[sum(co*X**pow[0] for pow,co in R(row[0]).items())+top_shift*k[i],*row[1:]]
       for i,row in enumerate(C)]
opened={J:det([Copen[i] for i in J]) for J in ix}
assert min(opened.values())>0
assert all(br(opened,I)>0 for I in facets)


def reduced_sum(xi):
    total=QQ.zero
    for J in combinations(range(8),3):
        G=[reduced[i][:3] for i in J]
        a=det(G)
        if not a:
            continue
        if any(det(G[:i]+[xi]+G[i+1:])*a<=0 for i in range(3)):
            continue
        diffs=[det([reduced[i] for i in (*J,j)]) for j in range(8) if j not in J]
        assert all(diffs),(J,diffs)
        total+=a**5/abs(a)/prod(diffs)
    return total/abs(rho)


expected=reduced_sum([11,151,179])
assert expected>0
assert expected==reduced_sum([-127,97,43])


def lead(z):
    p=min(z)[0]
    return p,z[p,]


for pull in (2,5):
    total=QQ.zero
    for I in facets:
        if pull in I:
            continue
        J=sorted(set(range(9))-set(I)-{pull})
        A=det([L[j][:4] for j in J])
        if not A:
            continue
        e,o=lead(A)
        ex,score=4*e,o**5/abs(o)
        for j in range(9):
            if j in J:
                continue
            Q=det([L[i] for i in (*J,j)])
            assert Q
            e,o=lead(Q)
            ex-=e
            score/=o
        assert ex>=-1
        if ex==-1:
            total+=score
    assert total==expected,(pull,total,expected)
print("Reached isolated 1234 wall; both ambient fans match both reduced contour chambers.")
