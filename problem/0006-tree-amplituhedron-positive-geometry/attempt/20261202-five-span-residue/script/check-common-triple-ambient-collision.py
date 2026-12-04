"""Reached four-normal octants and independent/dependent ambient residue flags."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, prod
from sympy import QQ
from sympy.polys.rings import ring

R,x,y,v,z=ring("x,y,v,z",QQ)
normals=(x,y,v,z)


def det(rows):
    if len(rows)==1:
        return rows[0][0]
    return sum((-1)**i*a*det([r[:i]+r[i+1:] for r in rows[1:]])
               for i,a in enumerate(rows[0]) if a)


ix=list(combinations(range(9),4))
edges=[(i,(i+1)%9) for i in range(9)]
facets={tuple(sorted(e+f)) for e,f in combinations(edges,2) if not set(e)&set(f)}
wset=(0,1,7,8)
hset=(1,2,7,8)
axes=((0,1,2,8),(0,1,2,3),(2,3,7,8),wset)


def val(p,point):
    z0=[QQ(q.numerator,q.denominator) for q in point]
    return sum(co*prod(t**k for t,k in zip(z0,m)) for m,co in R(p).items())


def lead(poly,order):
    j=min(poly,key=lambda m:tuple(m[i] for i in order))
    return tuple(j[i] for i in order),poly[j]


def test(nodes,heights,masses,sizes,mult,want):
    p,q,r=masses
    k=[(-1)**i*comb(8,i)*mult(i) for i in range(9)]
    eta=k[3:]
    a,b,c=[F(u,10**6) for u in sizes]
    E0=[[1,t,h] for t,h in zip(nodes,heights)]
    ratio=F(det([E0[i] for i in (0,4,5)]),det([E0[i] for i in (1,4,5)]))
    vhat=[l-ratio*m for l,m in zip(E0[0],E0[1])]
    D=[a*l+b*m+c*n for l,m,n in zip(E0[0],E0[5],vhat)]
    A1,A2=F(k[0],p)-F(k[1],q),F(k[2],r)-F(k[1],q)
    AB0=-eta[0]*a
    AB1=AB0+(-eta[0]+ratio*eta[1])*c
    verts=[D,[(b*l+c*m)/(1+AB0) for l,m in zip(E0[5],vhat)],
           [b*l/(1+AB1) for l in E0[5]]]

    def ext(u,v0):
        E=[row[:] for row in E0]
        E[2][-1]=u*F(1,nodes[1]-nodes[0])
        E[3][-1]=(v0+(nodes[3]-nodes[1])*E[2][-1])*F(1,nodes[2]-nodes[1])
        assert det(E[:3])==u and det(E[1:4])==v0
        return E

    def cols(u,v0,X,Y,T):
        top=[X,0,0,0,0,-Y]
        E=[[l-(eta[j]-F(k[0],p)*top[j])*m for l,m in zip(e,T)] for j,e in enumerate(ext(u,v0))]
        return [[p,0,0,0],[q,*[q*A1*t for t in T]],
                [r,*[r*(A1*t+A2*(d-t)) for t,d in zip(T,D)]]] + [
                    [top[j],*e] for j,e in enumerate(E)]

    apex=[0,0,0]
    def raw(C,kind):
        I=(2,3,4,5,6) if kind==wset else (0,3,4,5,6)
        return det([C[i]+[k[i]] for i in I])/ F(r if kind==wset else p)

    def external(J):
        return F(prod(j-i for i,j in combinations(J,2)),prod(mult(i) for i in J))
    coeff={I:[(J,external(J+I)) for J in ix if not set(J)&set(I)] for I in facets}
    def bracket(S,I):
        return sum(S[J]*co for J,co in coeff[I])

    # Closed-section verification is independent of denominator clearing for the fan.
    for face in product((0,1),repeat=4):
        X,Y,V,Z=[F(n*f,10**9) for f,n in zip(face,(3,1,2,7))]
        a0=raw(cols(0,V,X,Y,apex),wset)
        a1=raw(cols(1,V,X,Y,apex),wset)-a0
        u=(Z-a0)/a1
        E=ext(u,V)
        bs=[V-det([[ll-eta[j]*tt for ll,tt in zip(E[j],T)] for j in (1,2,3)]) for T in verts]
        assert all(bi>0 for bi in bs)
        T=[V*sum(T[i]/bi for T,bi in zip(verts,bs))/3 for i in range(3)]
        C=cols(u,V,X,Y,T)
        S={J:det([C[i] for i in J]) for J in ix}
        assert min(S.values())>=0
        assert raw(C,wset)==Z
        zeros={I for fl,I in zip(face,axes) if not fl}
        if not (face[0] or face[-1]):
            zeros.add(hset)
        assert {I for I in facets if not bracket(S,I)}==zeros

    for kind in (wset,hset):
        c0=R(raw(cols(0,v,x,y,apex),kind))
        c1=R(raw(cols(1,v,x,y,apex),kind))-c0
        unit=c1.get((0,0,0,0),0)
        assert unit>0
        N=c1/unit
        un=(z-c0)/unit
        C=cols(0,v,x,y,apex)
        # Last coordinate is affine in the two varied heights. Clear only u's denominator.
        C=[[row[j] if j!=3 else row[j]*N for j in range(4)] for row in C]
        C[5][3]+=un*F(1,nodes[1]-nodes[0])
        C[6][3]+=un*F(nodes[3]-nodes[1],(nodes[2]-nodes[1])*(nodes[1]-nodes[0]))
        assert R(raw(C,kind))==z*N
        L=[]
        for j in range(9):
            J=sorted((j+d)%9 for d in range(4))
            L.append([R(det([C[i][:d]+[k[i]]+C[i][d+1:] for i in J]))
                      for d in range(4)]+[R(det([C[i] for i in J]))])
        Jac=abs(det([[val(co,(0,)*4) for co in L[j][:4]] for j in (4,0,7,8)]))
        P3=val(L[5][-1]/y,(0,)*4)
        expected=unit/(r*Jac*P3*val(L[1][-1],(0,)*4)*val(L[6][-1],(0,)*4))
        assert expected==QQ(want.numerator,want.denominator),(expected,want)
        for pull in (2,5):
            bases=[tuple(sorted(set(range(9))-set(J)-{pull})) for J in facets if pull not in J]
            terms=[]
            for J in bases:
                AA=det([L[j][:4] for j in J])
                BB=[det([L[j] for j in (*J,i)]) for i in range(9) if i not in J]
                assert AA and all(BB)
                terms.append((AA,BB))
            for order in permutations(range(4)):
                total,count=QQ.zero,0
                for AA,BB in terms:
                    e,f=lead(AA,order)
                    power,score=[4*g for g in e],f**4 if f>0 else -f**4
                    for B in BB:
                        e,f=lead(B,order)
                        power=[u-v for u,v in zip(power,e)]
                        score/=f
                    for j in power:
                        if j==-1:
                            continue
                        assert j>=-1,(kind,order,power)
                        break
                    if power==[-1]*4:
                        total+=score
                        count+=1
                active=(kind==wset or order.index(0)<order.index(3))
                assert total==(expected if active else 0) and count==int(active),(
                    kind,pull,order,count,total,expected)


test((0,1,2,3,4,5),(0,0,0,0,4,11),(1,2,3),(1,1,1),lambda _:1,F(4150390625,313632))
test((0,1,3,5,7,10),(0,0,0,0,5,21),(2,3,5),(3,5,2),lambda i:1+i%3,
     F(337500000000,1537152186306877))
print("Two reached four-normal octants; 24 independent and 24 dependent flag orders checked in both fans.")
