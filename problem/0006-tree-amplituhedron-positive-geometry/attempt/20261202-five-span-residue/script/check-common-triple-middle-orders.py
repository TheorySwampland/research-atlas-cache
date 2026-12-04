"""Exact ambient and apex residues in every order at the middle exterior cut."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, prod
from sympy import QQ
from sympy.polys.rings import ring

R,x,y,w = ring("x,y,w", QQ)


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in rows[1:]])
               for j,v in enumerate(rows[0]) if v)


def lead(poly, order):
    key = min(poly, key=lambda key: tuple(key[i] for i in order))
    return [key[i] for i in order], poly[key]


ix = list(combinations(range(9), 4))
edges = [(i,(i+1) % 9) for i in range(9)]
facets = {tuple(sorted(a+b)) for a,b in combinations(edges,2) if not set(a)&set(b)}


def val(p, X=0,Y=0,W=0):
    X,Y,W = [QQ(q.numerator,q.denominator) for q in (X,Y,W)]
    return sum(c*X**i*Y**j*W**k for (i,j,k),c in R(p).items())


def test(nodes,heights,masses,sizes,mult,answer):
    p,q,r = masses
    k = [(-1)**i*comb(8,i)*mult(i) for i in range(9)]
    def external(J):
        return F(prod(j-i for i,j in combinations(J,2)),prod(mult(i) for i in J))
    a,b,c = [F(s,10**6) for s in sizes]
    E0 = [[1,t,h] for t,h in zip(nodes,heights)]
    rr = F(det([E0[i] for i in (0,4,5)]),det([E0[i] for i in (1,4,5)]))
    v = [u-rr*d for u,d in zip(E0[0],E0[1])]
    D = [a*u+b*d+c*h for u,d,h in zip(E0[0],E0[5],v)]
    E = [row[:] for row in E0]
    E[3][-1] += R(w)/int(nodes[2]-nodes[1])
    assert det(E[1:4]) == w
    A = F(k[2],r)-F(k[1],q)
    C = [[p,0,0,0],[q,0,0,0],[r,*[r*A*d for d in D]]] + [
        [x if i==0 else -y if i==5 else 0,*row] for i,row in enumerate(E)]
    S = {J:det([C[i] for i in J]) for J in ix}
    phys = {I:R(sum(S[J]*external(J+I)
                   for J in ix if not set(J)&set(I))) for I in facets}
    opening = ((0,1,2,8),(0,1,2,3),(2,3,7,8))
    for i,I in enumerate(opening):
        factor,rem = divmod(phys[I],(x,y,w)[i])
        assert not rem and val(factor)>0
    for X,Y,W in product((0,1),repeat=3):
        zz = X*F(3,10**7),Y*F(1,10**8),W*F(1,10**9)
        assert all(val(s,*zz)>=0 for s in S.values())
        assert {I for I,p in phys.items() if not val(p,*zz)} == {
            I for flag,I in zip((X,Y,W),opening) if not flag}
    h = []
    for j in range(9):
        J = sorted((j+d)%9 for d in range(4))
        h.append([R(det([C[i][:d]+[k[i]]+C[i][d+1:] for i in J]))
                  for d in range(4)]+[R(S[tuple(J)])])
    Jac = abs(det([[val(vv) for vv in h[j][:4]] for j in (4,0,7,8)]))
    C0 = val(h[5][-1]/y)
    expected = 1/(Jac*C0*val(h[1][-1])*val(h[2][-1])*val(h[6][-1]))
    assert expected == QQ(answer.numerator,answer.denominator),(expected,answer)
    for pull in (2,5):
        bases = [tuple(sorted(set(range(9))-set(f)-{pull})) for f in facets if pull not in f]
        terms = []
        for J in bases:
            A = det([h[j][:4] for j in J])
            Bs = [det([h[j] for j in (*J,i)]) for i in range(9) if i not in J]
            assert A and all(Bs)
            terms.append((J,A,Bs))
        for order in permutations(range(3)):
            count,total = 0, R.domain.zero
            for J,A,Bs in terms:
                es,co = lead(A,order)
                power,score = [4*e for e in es],co**4 if co>0 else -co**4
                for B in Bs:
                    ee,cB = lead(B,order)
                    power = [e1-e2 for e1,e2 in zip(power,ee)]
                    score /= cB
                for po in power:
                    if po == -1:
                        continue
                    assert po>=-1,(pull,order,J,power)
                    break
                if power==[-1,-1,-1]:
                    count += 1
                    total += score
            assert count==1 and total==expected,(pull,order,count,total,expected)


test((0,1,2,3,4,5),(0,1,4,7,16,27),(1,2,3),(1,1,1),lambda _:1,
     F(48828125,11952864))
test((0,1,3,5,7,10),(0,0,2,4,9,21),(2,3,5),(3,5,2),lambda i:1+i%3,
     F(97656250000,53110269129569841))
print("Two reached octants; all six orders in both fans match the apex coefficient.")
