"""Exact separated-pair corank-one facet profile and inverse."""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from sympy import QQ
from sympy.polys.rings import ring


def det(rows):
    if len(rows)==1:
        return rows[0][0]
    return sum((-1)**i*a*det([r[:i]+r[i+1:] for r in rows[1:]])
               for i,a in enumerate(rows[0]) if a)


def rank(rows):
    nn=min(len(rows),len(rows[0]))
    for k in range(nn,0,-1):
        if any(det([[rows[i][j] for j in J] for i in I])
               for I in combinations(range(len(rows)),k)
               for J in combinations(range(len(rows[0])),k)):
            return k
    return 0


def ext(I):
    return prod(j-i for i,j in combinations(I,2))


def frame(t):
    return [t**i for i in range(4)]


def test(C,A,B,S,label):
    I=A+B
    minors={J:det([C[i] for i in J]) for J in combinations(range(9),4)}
    for J,minor in minors.items():
        assert minor>=0
        assert (minor>0)==(len(set(J)&set(A))<len(A) and len(set(J)&set(B))<len(B))
    edges=[(i,(i+1)%9) for i in range(9)]
    physical={tuple(sorted(e+f)) for e,f in combinations(edges,2) if not set(e)&set(f)}
    zeros={F for F in physical if not sum(v*ext(K+F) for K,v in minors.items() if not set(K)&set(F))}
    assert zeros=={S}
    assert rank([C[j] for j in A])==len(A)-1
    assert rank([C[j] for j in B])==len(B)-1
    kappa=(1,-8,28,-56,70,-56,28,-8,1)
    assert all(sum(kappa[i]*(i+1)**j for i in range(9))==0 for j in range(8))
    assert rank([C[j]+[kappa[j]] for j in I])==4

    # Block annihilators force the relative shift to be zero in each target-frame row.
    annA=tuple((-1)**i for i in range(len(A)))
    annB=tuple((-1)**i for i in range(len(B)))
    for arc,ann in [(A,annA),(B,annB)]:
        assert all(sum(aa*C[i][j] for i,aa in zip(arc,ann))==0 for j in range(4))
        assert sum(aa*kappa[i] for i,aa in zip(arc,ann))!=0
    # The attached inside row has no zero mass: append each inside label to the same complement basis.
    J=A[:-1]+B[:-1]
    assert all(minors[tuple(sorted((s,*J)))]>0 for s in S)
    print(f"Split {label} facet with no other target zero; exact block ranks and inverse verified.")
    print("Zero cyclic minors:",[i+1 for i in range(9) if not minors[tuple(sorted((i+j)%9 for j in range(4)))]] )

    # Test the linearized cyclic cone and coarea at the split fixture.
    def gradient(J):
        out=[]
        for i in range(9):
            for r in range(4):
                if i not in J:
                    out.append(0)
                    continue
                e=[int(s==r) for s in range(4)]
                out.append(det([C[j] if j!=i else e for j in J]))
        return out

    cyc=[tuple(sorted((i+j)%9 for j in range(4))) for i in range(9)]
    active=[J for J in cyc if not minors[J]]
    gs=[gradient(J) for J in active]
    Bsel=[]
    for i in range(36):
        rows=[[g[j] for g in gs] for j in (*Bsel,i)]
        if rank(rows)>len(Bsel):
            Bsel.append(i)
        if len(Bsel)==5:
            break
    assert len(Bsel)==5
    Bg=[[g[i] for g in gs] for i in Bsel]
    vol=det(Bg)
    def coords(gg):
        dd=[gg[i] for i in Bsel]
        cf=[F(det([r[:j]+[d]+r[j+1:] for r,d in zip(Bg,dd)]),vol) for j in range(5)]
        assert all(v==sum(c*g[i] for c,g in zip(cf,gs)) for i,v in enumerate(gg))
        return cf
    basis=[]
    for J,z in minors.items():
        if not z:
            cc=coords(gradient(J))
            assert min(cc)>=0 and max(cc)>0
            basis.append(cc)
    wg=[sum(ext(tuple(sorted(J+S)))*gradient(J)[i] for J in minors if not set(J)&set(S))
        for i in range(36)]
    pcoeff=coords(wg)
    assert min(pcoeff)>0
    G=[[sum(g[4*i+j]*kappa[i] for i in range(9)) for j in range(4)] for g in gs]
    assert rank(G)==4
    assert all(sum(c*g[j] for c,g in zip(pcoeff,G))==0 for j in range(4))
    print("Positive cyclic tangent orthant and simplex dual weights:",pcoeff)

    # Independent Laurent replay in the full nine-factor ambient form.
    R,t=ring("t",QQ)
    # Solve for a positive first opening: dL_i=1 at each of the five active minors.
    BD=list(zip(*Bg))
    dC=[[F(0) for _ in range(4)] for _ in range(9)]
    for j,idx in enumerate(Bsel):
        dC[idx//4][idx%4]=F(det([list(r[:j])+[1]+list(r[j+1:]) for r in BD]),vol)
    Cpath=[[c+t*dc+t**2*((i+2)**(j+1)+i*j) for j,(c,dc) in enumerate(zip(row,drow))]
           for i,(row,drow) in enumerate(zip(C,dC))]
    L=[]
    for J in cyc:
        L.append([R(det([Cpath[i][:r]+[kappa[i]]+Cpath[i][r+1:] for i in J]))
                  for r in range(4)]+[R(det([Cpath[i] for i in J]))])
    for J,l in zip(cyc,L):
        if J in active:
            assert l[-1].get((1,),0)==1 and not l[-1].get((0,),0)
    j=4
    expected=F(pcoeff[j],abs(det(G[:j]+G[j+1:]))*prod(minors[J] for J in cyc if J not in active))
    expected/=sum(pcoeff)

    def lead(z):
        key=min(z)
        return key[0],z[key]

    for pulled in (2,5):
        total=QQ.zero
        for face in physical:
            if pulled in face:
                continue
            I=sorted(set(range(9))-set(face)-{pulled})
            AA=R(det([L[i][:4] for i in I]))
            if not AA:
                continue
            e,a=lead(AA)
            power,score=4*e,a**5/abs(a)
            for j in range(9):
                if j in I:
                    continue
                z=R(det([L[i] for i in (*I,j)]))
                assert z
                ej,cj=lead(z)
                power-=ej
                score/=cj
            assert power>=-1
            if power==-1:
                total+=score
        assert total==QQ(expected.numerator,expected.denominator),(pulled,total,expected)
    print("Both full ambient fans give the normalized split-facet residue.")

d=[frame(i) for i in range(7)]
test([d[0],d[1],d[2],d[2],d[3],d[4],d[5],
      [a+b for a,b in zip(d[5],d[6])],d[6]],
     (2,3),(6,7,8),(0,1,4,5),'1256')
test([d[0],d[1],[0]*4,d[2],d[3],d[4],
      [a+b for a,b in zip(d[4],d[5])],
      [a+b for a,b in zip(d[5],d[6])],d[6]],
     (2,),(5,6,7,8),(0,1,3,4),'1245')
