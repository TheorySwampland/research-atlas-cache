"""Finite iterated-integral identities for the two six-loop moments.

No numerical integration, PSLQ or claimed values enter the computation.
See moment.md for the meaning of the kernels and powers at endpoints.
The binary-word convention has first letter differentiated first.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from math import comb
from itertools import product
import json


def total(*terms):
    c = defaultdict(Q)
    for a in terms:
        for key,x in a.items():
            c[key] += x
    return {w:x for w,x in c.items() if x}


def scale(a,x):
    return {w:Q(x)*y for w,y in a.items() if x*y}


@cache
def shuffle(a,b):
    if not a or not b:
        return {a+b:Q(1)}
    return total(*({c+w:v for w,v in shuffle(x,y).items()}
                   for c,x,y in [(a[0],a[1:],b),(b[0],a,b[1:])]))


def poly_shuffle(a,b):
    result=defaultdict(Q)
    for w,x in a.items():
        for t,y in b.items():
            for u,m in shuffle(w,t).items():
                result[u]+=m*x*y
    return {w:x for w,x in result.items() if x}


@cache
def Z(w):
    if not w or (w.startswith("0") and w.endswith("1")):
        return {w:Q(1)}
    if len(set(w)) == 1:
        return {}
    row=shuffle("1",w[1:]) if w[0]=="1" else shuffle(w[:-1],"0")
    return total(*(scale(Z(v),-c/row[w]) for v,c in row.items() if w!=v))


@cache
def double(w):
    if not w:
        return {"":Q(-1)}
    jet=[]
    for j in range(1,len(w)+1):
        if w[:j].count("0")!=1:
            continue
        a=w.index("0")
        jet.append(scale(Z(w[j:]),(-1)**(a+1)*comb(j-1,a)))
    if w[0]=="1":
        return total(*jet,scale(double(w[1:]),-1))
    return total(*jet,scale(Z(w),-1),scale(Z("1"+w[1:]),-1))


@cache
def moving(w):
    """Reg integral dq/(q-1/x) H_w(q), as pairs H_v(x) Z(c)."""
    if not w:
        return {("1",""):Q(-1)}
    tail=moving(w[1:])
    if w[0]=="0":
        return total({("0"+v,c):-u for (v,c),u in tail.items()},
                     {("1",c):-u for c,u in Z(w).items()})
    return {(a+v,c):u for (v,c),u in tail.items() for a in "01"}


def term(x="",q="",constants=()):
    return {(x,q,constants):Q(1)}


def li(var,n):
    return term(**{var:"0"*(n-1)+"1"})


def z(n):
    return term(constants=("0"*(n-1)+"1",))


def mul_pair(a,b):
    row=defaultdict(Q)
    for (w,v,c),m in a.items():
        for (s,t,d),n in b.items():
            for i,r in shuffle(w,s).items():
                for j,k in shuffle(v,t).items():
                    row[i,j,tuple(sorted(c+d))]+=m*n*r*k
    return {a:b for a,b in row.items() if b}


def mul(*args):
    a=term()
    for b in args:
        a=mul_pair(a,b)
    return a


def density():
    u,t=term(x="0"),term(q="0")
    b=total(u,t)
    ell=total(u,scale(t,-1))
    W=total(scale(li("x",1),-1),li("q",1))
    sq0=total(li("x",2),li("q",2))
    A=total(scale(sq0,2),scale(z(2),-4),mul(u,t),mul(ell,W))
    C=total(scale(total(li("x",4),li("q",4)),6),
            scale(mul(ell,total(li("x",3),scale(li("q",3),-1))),-3),
            scale(mul(ell,ell,sq0),Q(1,2)),
            scale(mul(u,u,t,t),Q(1,4)),
            scale(mul(z(2),total(mul(u,u),scale(mul(u,t),4),mul(t,t))),-1),
            scale(z(4),-12))
    # Includes 1/2 from symmetrizing the triangle.
    M=total(scale(mul(b,A,A,A),-2), scale(mul(z(2),b,b,b,A),12))
    L=total(scale(mul(b,u,t,A,A),Q(-1,4)),
            scale(mul(b,b,b,u,t,z(2)),Q(3,2)),scale(mul(b,A,C),-1))
    B=total(scale(li("q",2),2),scale(z(2),-2),scale(mul(t,li("q",1)),-1))
    C0=total(scale(li("q",4),6),scale(mul(t,li("q",3)),-3),
             scale(mul(t,t,li("q",2)),Q(1,2)),scale(mul(t,z(3)),3),
             scale(mul(t,t,z(2)),Q(-1,2)),scale(z(4),-6))
    arc=mul(C0,total(mul(B,B),scale(mul(z(2),t,t),-2)))
    return M,L,arc


def integrate(p,kind):
    output=defaultdict(Q)
    def emit(row,c,u):
        for v in c:
            row=poly_shuffle(row,{v:Q(1)})
        for w,y in row.items():
            for s,z in Z(w).items():
                output[s]+=u*y*z
    for (x,q,c),a in p.items():
        if kind=="arc":
            assert not x
            emit(double(q),c,a)
        elif kind=="L":
            for v,u in Z("1"+q).items():
                emit(double(x),c+(v,),a*u)
            for (s,v),u in moving(q).items():
                for w,m in shuffle(x,s).items():
                    emit(double(w),c+(v,),a*u*m)
        else:
            assert kind=="M"
            if not q or q[0]=="0":
                for v,u in Z(q).items():
                    emit(Z("1"+x),c+(v,),a*u)
            if q:
                for (s,v),u in moving(q[1:]).items():
                    for w,m in shuffle(x,s).items():
                        if q[0]=="0":
                            emit(Z("0"+w),c+(v,),a*u*m)
                        else:
                            emit(total(Z("0"+w),Z("1"+w)),c+(v,),-a*u*m)
    return {k:v for k,v in output.items() if v}


@cache
def stuffle(a,b):
    if not a or not b:
        return {a+b:Q(1)}
    return total(*({(k,)+z:x for z,x in stuffle(i,j).items()}
                   for k,i,j in [(a[0],a[1:],b),(b[0],a,b[1:]),
                                 (a[0]+b[0],a[1:],b[1:])]))


def code(index):
    return "".join("0"*(n-1)+"1" for n in index)


def index(w):
    assert w[-1]=="1"
    return tuple(len(s)+1 for s in w[:-1].split("1"))


def admissible(n):
    for v in product("01",repeat=n-2):
        yield "0"+"".join(v)+"1"


def relations(n):
    flip=str.maketrans("01","10")
    for w in admissible(n):
        v=w[::-1].translate(flip)
        if w<v:
            yield "dual "+w,{w:Q(1),v:Q(-1)}
    for i in range(1,n//2+1):
        for a in (admissible(i) if i>1 else ["1"]):
            for b in admissible(n-i):
                p=total(shuffle(a,b),{code(k):-v for k,v in stuffle(index(a),index(b)).items()})
                assert all(w[0]=="0" and w[-1]=="1" for w in p)
                yield "mix "+a+" "+b,p


def basis(n):
    return {
        6: [("6",),("3","3")],
        7: [("7",),("2","5"),("3","4")],
        8: [("5,3",),("8",),("3","5"),("2","3","3")]
    }[n]


def decompose(d,n):
    vals={w:c for w,c in d.items() if len(w)==n}
    assert all(w in set(admissible(n)) for w in vals)
    pivots={}
    def eliminate(row,ref):
        while row:
            a=min(row)
            if a not in pivots:
                t=1/row[a]
                pivots[a]=scale(row,t),scale(ref,t)
                return
            r,q=pivots[a]
            c=-row[a]
            row,ref=total(row,scale(r,c)),total(ref,scale(q,c))
        return ref
    inputs=dict(relations(n))
    for factors in basis(n):
        p={"":Q(1)}
        for s in factors:
            p=poly_shuffle(p,{code(tuple(map(int,s.split(",")))):Q(1)})
        inputs["basis "+"*".join(factors)]=p
    for label,row in inputs.items():
        eliminate(row,{label:Q(1)})
    proof=scale(eliminate(vals,{}),-1)
    assert total(*(scale(inputs[k],c) for k,c in proof.items()))==vals
    return {key:str(c) for key,c in sorted(proof.items())}


def main():
    M,L,arc=density()
    a=integrate(M,"M")
    b=integrate(L,"L")
    c=integrate(arc,"arc")
    result={"term_count":[len(M),len(L),len(arc)]}
    for key,v in [("M",a),("L",total(b,c)),("M+16L",total(a,scale(b,16),scale(c,16)))]:
        grades=sorted(set(map(len,v)))
        result[key]={"vector":{w:str(x) for w,x in sorted(v.items())},
                     "proof":{n:decompose(v,n) for n in grades}}
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
