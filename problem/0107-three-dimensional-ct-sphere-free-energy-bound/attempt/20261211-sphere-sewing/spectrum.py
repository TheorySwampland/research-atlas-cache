"""Exact derivative tests for the short-range intervals in spectrum.md."""
from functools import lru_cache
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

import crossing as c
from comparison import X, envelope, half_controls, verify_rectangle

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def integer_basis(delta, ell, depth):
    """All numerator polynomials on a common positive denominator.

    The recurrence is the one in crossing.py. Clear the input denominators
    at each level, with no floating operations in the recursion.
    """
    common = [1]
    coeff = {(0,ell):[1]}
    for n in range(1,depth+1):
        terms = []
        for (m,j),row in coeff.items():
            for k,(u,v) in c.transition(n-m,j).items():
                if u or v:
                    terms.append((k,row,u+v*(delta+2*m),v))
        d = lcm(*(u.denominator for _,_,w,v in terms for u in (w,v)))
        tmp = {}
        for j,row,w,v in terms:
            term = c.mul(row,[int(w*d),int(v*d)])
            tmp[j] = c.add(tmp.get(j,[]),term)
        tmp = {j:v for j,v in tmp.items() if any(v)}
        assert all(max(0,ell-2*n)<=j<=ell+2*n and j%2==0 for j in tmp)
        h = delta.denominator
        denom = {j:[int(h*(2*n*(2*delta+2*n-3)+j*(j+1)-ell*(ell+1))),4*n*h]
                 for j in tmp}
        assert all(v[0]>0 for v in denom.values())
        factor = c.scale(c.prod(denom.values()),d)
        common = c.mul(common,factor)
        coeff = {k:c.mul(row,factor) for k,row in coeff.items()}
        for j,row in tmp.items():
            coeff[n,j] = c.mul(c.scale(row,h),c.prod(v for k,v in denom.items() if k!=j))
        # Remove common integer content.
        div = gcd(*common)
        for row in coeff.values():
            div = gcd(div,*row)
        if div>1:
            common = [v//div for v in common]
            coeff = {k:[v//div for v in row] for k,row in coeff.items()}
    return common,coeff


@lru_cache(None)
def moments(order,cut,delta,ell):
    depth = (cut-delta)//2
    assert delta+2*(depth+1)>cut
    den,coeff = integer_basis(delta,ell,depth)
    assert min(den)>=0 and den[0]>0
    base = delta.denominator
    out = {}
    for n in range(depth+1):
        v = c.R**(2*n)
        assert type(v.a) is int and type(v.b) is int
        for k in range(order//2+1):
            ang = []
            for (level,j),row in coeff.items():
                if n==level:
                    ang = c.add(ang,c.scale(row,(j*(j+1))**k))
            for m in range(order+1-2*k):
                term = c.mul(ang,c.power([delta.numerator+2*n*base,base],m))
                old = out.setdefault((m,k),[])
                old.extend([(0,0)]*(len(term)-len(old)))
                for h,t in enumerate(term):
                    a,b = old[h]
                    u = t*base**(order-m)
                    old[h] = a+v.a*u,b+v.b*u
    return out,den,base**order


def jet(order, weights):
    pairs = [(d-j,j) for d in range(1,order+1,2) for j in range(0,d+1,2)]
    assert len(weights)==len(pairs)
    state = c.ORDER,c.DERIV,c.WEIGHT,c.X,c.X_RADIUS
    try:
        c.ORDER,c.DERIV,c.WEIGHT,c.X,c.X_RADIUS = order,pairs,weights,F(0),F(1)
        data = c.jet_weight()
    finally:
        c.ORDER,c.DERIV,c.WEIGHT,c.X,c.X_RADIUS = state
    # Multiply every derivative by one and the same positive rational.
    d = lcm(*(n for q in data.values() for n in (q.a.denominator,q.b.denominator)))
    return {k:(int(q.a*d),int(q.b*d)) for k,q in data.items()}


def apply_jet(data, momen, denom=1, constant=False):
    """Coefficients in nonnegative variables delta_sigma and Delta-start."""
    out = {}
    for (m,k,h),(a,b) in data.items():
        row = momen[m,k]
        if constant:
            row = row[:1]
        for j,(u,v) in enumerate(row):
            i1,i2 = out.get((h,j),(0,0))
            out[h,j] = i1+u*a+2*v*b,i2+u*b+v*a
    return envelope(out,denom)


@lru_cache(None)
def tail(order,cut):
    """Polynomial on J=v E(E-1), E=cut/(1-s). Clear (1-s)^order."""
    table = {}
    for m in range(order+1):
        for k in range((order-m)//2+1):
            row = c.mul(c.power([cut-1,1],k),c.power([1,-1],order-m-2*k))
            t = c.bern(c.scale(row,cut**(m+k)),order)
            u = c.bern([0]*k+[1],order//2)
            table[m,k] = [a*b for a in half_controls(t) for b in half_controls(u)]
    out = []
    for i in range((2*order+1)*(2*(order//2)+1)):
        vals = {k:r[i] for k,r in table.items()}
        d = lcm(*(v.denominator for v in vals.values()))
        out.append({k:[(int(v*d),0)] for k,v in vals.items()})
    return out


def check(a,b,order,cut,bound,weights):
    data = jet(order,weights)
    zeros = {(m,k):[(int(m==k==0),0)] for m,k,h in data}
    ident = apply_jet(data,zeros)[1]
    assert ident.num and ident.num.get((0,0),0)==0
    # Enforce a strict negative sign in these two tests.
    verify_rectangle(-ident-1,a,b)
    mt,den,base = moments(order,cut,F(3),2)
    val = apply_jet(data,mt,den[0]*base,constant=True)[1]
    fac = (4*c.R)**3
    lo,hi = c.enclosure(fac)
    for q in (F(lo,c.GRID),F(hi,c.GRID)):
        verify_rectangle(-bound*ident-q*X**2*val-1,a,b)
    for i,t in enumerate(tail(order,cut)):
        f = -apply_jet(data,t)[1]
        try:
            verify_rectangle(f,a,b)
        except AssertionError as exc:
            raise AssertionError(("high",i,exc)) from None
    intervals = [(0,F(4,3),F(3,2)),(0,F("3.82"),cut),(2,F("5.4"),cut)]
    intervals.extend((j,F(j+1),cut) for j in range(4,cut,2))
    leaves = 0
    for ell,start,end in intervals:
        u,_,base = moments(order,cut,start,ell)
        f = -apply_jet(data,u,base)[1]
        try:
            leaves += verify_rectangle(f,a,b,end-start)
        except AssertionError as exc:
            raise AssertionError(("low",ell,start,exc)) from None
    return leaves


def read():
    rows = Path(__file__).with_suffix(".txt").read_text().strip().split("\n\n")
    for idx,entry in enumerate(rows):
        head,coef = entry.splitlines()
        a,b,order,cut,bound = head.split()
        yield idx,F(a),F(b),int(order),int(cut),F(bound),list(map(int,coef.split()))


def verify():
    left = F(1,2)
    for i,a,b,n,cut,cmax,w in read():
        assert a==left and a<b<=F(3,4) and n%2==1 and cut>=16
        if a<F("0.51831"):
            assert 0<=cmax<=F("0.95")
        elif a<F("0.519"):
            assert 0<=cmax<=F("0.948")
        else:
            assert cmax==0
        assert not (a<F("0.51831")<b or a<F("0.519")<b)
        leaves = check(a,b,n,cut,cmax,w)
        print(i,a,b,n,cut,cmax,"leaves",leaves,flush=True)
        left=b
    assert left==F(3,4)
    print("All short-range intervals verified.")


if __name__=="__main__":
    verify()
