# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""Three angular factors for P7,4 and P7,5. Binary words as in moment.py."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from math import comb, factorial
import json
from moment import (total, scale, Z, shuffle, poly_shuffle, moving,
                    z, term, mul_pair, mul, relations, code, admissible)


@cache
def one_log_constant(w):
    return { (v,) if v else (): (-1)**w.count("1")*t
             for v,t in Z(w[::-1]).items()}


@cache
def Lright(w):
    # L_w(1/q+i0). '+' represents p=i*pi.
    if not w:
        return term()
    out=defaultdict(Q)
    for a in range(len(w)+1):
        if a and w[-a:]!="1"*a:
            break
        for c,u in one_log_constant(w[:len(w)-a]).items():
            out["","",tuple(sorted(c+("+",)*a))]+=Q((-1)**a,factorial(a))*u
    for (_,v,c),u in Lright(w[:-1]).items():
        for b in ("01" if w[-1]=="1" else "0"):
            out["",b+v,c]-=u
            for r,t in Z(b+v).items():
                out["","",tuple(sorted(c+(r,)))]+=u*t
    return {k:u for k,u in out.items() if u}


@cache
def middle(i):
    d={"":term()}
    def add(w,c,n):
        d[w]=total(d.get(w,{}),scale(z(n),c))
    for r in [1,2]:
        add("01"*r+"0",-4,2*r+1)
        for j in range(1,r+1):
            if i==0:
                w="10"*j+"0"+"10"*(r-j)
                c=-4*comb(2*r,2*j)
            else:
                w="10"*(r-j)+"1"+"10"*j
                c=-4*(1-Q(1,4**r))*comb(2*r,2*(r-j)+1)
            add(w,c,2*r+1)
            add(w[::-1],c,2*r+1)
    if i==0:
        for b in ["010010","010100","001010"]:
            d[b]=scale(mul(z(3),z(3)),8)
    return d


def G(word):
    # empty, 1, 01 in the zigzag formula
    i=int(word[0]) if word else 0
    v=word[::-1]+"01"+word
    d=defaultdict(Q)
    for t,sign in [(v,1),(v[::-1],-1)]:
        for a in range(len(t)+1):
            for b in range(a,len(t)+1):
                M=middle(i).get(t[a:b])
                if not M:
                    continue
                r=t[b:]
                for (_,s,c),x in mul_pair(Lright(t[:a][::-1]),M).items():
                    d[r[::-1],s,c]+=x*sign*(-1)**(len(word)+r.count("1"))
    return {k:u for k,u in d.items() if u}


def reduce_parity(D,part):
    out=defaultdict(Q)
    for (x,q,c),a in D.items():
        n=c.count("+")
        if n%2!=part:
            continue
        out[x,q,tuple(sorted(c[n:]+("01",)*(n//2)))]+=a*(-6)**(n//2)
    return {k:a for k,a in out.items() if a}


def jump(f,g,h):
    #  (P(+)-P(-))/(2p), p=i*pi, with x,q exchanged
    p=reduce_parity(mul(f,g,h),1)
    return {(q,x,c):y for (x,q,c),y in p.items()}


@cache
def integral(w):
    if not w:
        return {"":Q(1)}
    if w.startswith("1"):
        return integral(w[1:])
    return total(Z(w),scale(integral(w[1:]),-1))


def angular(p):
    # integral x f(x,tx) dx dt, f=(p(x,q)/q+p(q,x)/x)/(1-xq)
    out=defaultdict(Q)
    simple=defaultdict(Q)
    for (x,q,c),a in p.items():
        a=a/2
        for v,u in Z("0"+q).items():
            simple[x,tuple(sorted(c+(v,)))]+=a*u
        for (s,v),u in moving(q).items():
            key=tuple(sorted(c+((v,) if v else ())))
            for w,m in shuffle(x,s).items():
                simple[w,key]-=a*u*m
        if not q.strip("0"):
            for w,m in shuffle(x,q+"0").items():
                simple[w,c]-=a*m
    reduced=defaultdict(Q)
    for (w,c),a in simple.items():
        if a:
            for s,b in integral(w).items():
                reduced[tuple(sorted(((s,) if s else ())+c))]+=a*b
    for c,a in reduced.items():
        if a:
            row={"":a}
            for v in c:
                row=poly_shuffle(row,{v:Q(1)})
            for w,b in row.items():
                out[w]+=b
    return {w:c for w,c in out.items() if c}


def calculate():
    f=G("")
    assert reduce_parity(f,1)==total(term(x="0"),term(q="0"))
    for name,j in [("P7,4",jump(f,f,G("01"))),("P7,5",jump(f,G("1"),G("1")))]:
        d=angular(j)
        yield name,j,d


def basis(n):
    from moment import basis as small
    if n<=8:
        return small(n)
    return {9:[("9",),("3","3","3"),("2","7"),("4","5"),("6","3")],
            10:[("10",),("3","7"),("5","5"),("4","3","3"),("2","5,3"),
                ("2","3","5"),("7,3",)]}[n]


def decomposition(data,n):
    from flint import nmod_mat,fmpq_mat,fmpq
    ids=list(admissible(n))
    pos={w:i for i,w in enumerate(ids)}
    inputs=dict(relations(n))
    for factors in basis(n):
        p={"":Q(1)}
        for s in factors:
            p=poly_shuffle(p,{code(tuple(map(int,s.split(",")))):Q(1)})
        inputs["basis "+"*".join(factors)]=p
    rows=[]
    for row in inputs.values():
        rowlist=[0]*len(ids)
        for w,c in row.items():
            assert int(c)==c
            rowlist[pos[w]]=int(c)
        rows.append(rowlist)
    R,rank=nmod_mat(rows,65521).transpose().rref()
    assert rank==len(ids),(n,rank,len(ids))
    pivots=[next(k for k in range(R.ncols()) if R[i,k]) for i in range(rank)]
    K=fmpq_mat([rows[i] for i in pivots]).transpose()
    def rat(x):
        return fmpq(x.numerator,x.denominator)
    B=fmpq_mat([[rat(d.get(w,Q(0))) for d in data] for w in ids])
    U=K.solve(B)
    assert K*U==B
    labels=list(inputs)
    result=[]
    for j,d in enumerate(data):
        div={labels[pivots[i]]:Q(str(U[i,j])) for i in range(rank) if U[i,j]}
        assert total(*(scale(inputs[m],c) for m,c in div.items()))=={
            w:c for w,c in d.items() if len(w)==n}
        result.append({m:str(c) for m,c in div.items()})
    return result


def main():
    from flint import ctx
    ctx.threads=1
    data=list(calculate())
    result={name:dict(terms=len(j),vector={w:str(c) for w,c in sorted(d.items())},proof={})
            for name,j,d in data}
    for n in sorted(set(len(w) for _,_,d in data for w in d)):
        for (name,_,_),proof in zip(data,decomposition([d for _,_,d in data],n)):
            result[name]["proof"][n]=proof
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
