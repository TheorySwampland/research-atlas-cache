"""Exact long-range exclusion-band certificate and its short-range tests.

Run with uv run --no-project python -B ceiling.py.
"""
from contextlib import contextmanager
from fractions import Fraction as F
from functools import lru_cache
from math import comb, lcm
from pathlib import Path

import interval as i
import spectrum
from comparison import Poly, Ratio, X, Y, Z, S, poly, verify_rectangle

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


BASE = F("0.51831")
JOIN = F("0.54")
END = F(3,4)
ROWS = [
    (F("0.5178"), "earlier", F("0.95")),
    (BASE, "ceiling", F("0.9491")),
    (F("0.519"), "later", F("0.94735")),
]


def chunks(name):
    return Path(__file__).with_name(name+".txt").read_text().strip().split("\n\n")


def short():
    spectrum.verify()
    left = ROWS[0][0]
    for group in chunks("narrow"):
        header,weights = group.splitlines()
        a,b,n,cut,cr = header.split()
        a,b,cr = F(a),F(b),F(cr)
        n,cut = int(n),int(cut)
        assert left==a<b<=ROWS[-1][0] and n%2==1 and cut>=16
        assert any(l<=a<b<=r and 0<=cr<=limit
                   for (l,_,_),(r,_,limit) in zip(ROWS,ROWS[1:]))
        leaves = spectrum.check(a,b,n,cut,cr,list(map(int,weights.split())))
        print("short",a,b,cr,"leaves",leaves,flush=True)
        left = b
    assert left==ROWS[-1][0]


@contextmanager
def origin(x0):
    original = i.X0,i.T,i.c.T
    try:
        i.X0 = x0
        i.T = i.c.T = X-x0
        yield
    finally:
        i.X0,i.T,i.c.T = original


def read(name,start,stop):
    left = start
    for k,group in enumerate(chunks(name)):
        header,u,v = group.splitlines()
        a,b = map(F,header.split())
        l,r = [list(map(F,w.split())) for w in (u,v)]
        assert a==left and a<b<=stop and len(l)==len(r)==17
        assert not a<JOIN<b and not a<F("0.70")<b
        yield k,a,b,l,r
        left = b
    assert left==stop


def angular():
    i.angular()
    e = 1+Z
    u,v = e+1,e+F(11,2)
    gain = (Ratio(e-1,6*(e+4)**2)
            + Ratio((2*e+1)*(v*v-u*u),60*u*u*v*v)
            + Ratio(e,60*(e+4)) + F("-0.014"))
    verify_rectangle(gain.p,0,1,F(1,2))
    assert F("0.354")**2>F(1,8)
    atan = lambda q,n: sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
    assert 16*atan(5,7)-4*atan(239,2)<F(355,113)
    assert F(355,113)**2/3 < 4-F("0.71")


@lru_cache(None)
def spin_weights(ell):
    """Ordinary radial Legendre coefficients on paths reaching j=0."""
    assert ell in (2,4)
    depth = 6 if ell==2 else 4
    e = ell+1+Z
    prev = {ell:Ratio(1)}
    out = {}
    for n in range(1,depth+1):
        row = {}
        for j,v in prev.items():
            for k in (j-1,j+1):
                if k<0 or k+n>depth:
                    continue
                E = e+n-1
                if n==1 and k==j-1:
                    # Cancel the simple pole at the conserved endpoint.
                    term = Ratio((e-ell-1)*ell,2*(2*ell+1))
                else:
                    d = n*(2*e+n-3)+k*(k+1)-ell*(ell+1)
                    assert d.num.get((0,0),0)>0 and min(d.num.values())>=0
                    f = (j+1)*(E+j)**2 if k==j+1 else j*(E-j-1)**2
                    term = Ratio(v.p*f,v.d*(2*j+1)*d)
                row[k] = row[k]+term if k in row else term
        if 0 in row:
            out[n] = row[0]
        prev = row
    assert set(out)==set(range(ell,depth+1,2))
    return out


def retained(start,ell,p,g):
    e = start+Z
    T = i.T
    def high(v):
        return i.c.state(v,p,g,1)+F("0.072")*T*T
    if ell:
        assert start==ell+1
        res = Ratio(0)
        for n,r in spin_weights(ell).items():
            v = high(e+n)
            res += Ratio(r.p*v.p,r.d*v.d)
        return res
    low = start<3
    res = i.c.state(e,p,g,-1) if low else high(e)
    num,den = poly(1),poly(1)
    for j in range(4 if low else 3):
        num *= ((e/2+j)*((e-1)/2+j))**2
        den *= (j+1)*(F(3,2)+j)*(e+j)*(e-F(1,2)+j)
        v = high(e+2*j+2)
        res += Ratio(num*v.p,den*v.d)
    if low:
        extra = i.cost(e)
        res += Ratio(-T*T*extra.p,extra.d)
    return res


def trapezoid(p,a,b):
    """x in [a,b], e=2a+z, 2x<=e<=3/2. Check two pieces."""
    delta = 2*(b-a)
    nx,nz = p.degrees()
    # Lower triangle. Substitute x=a+z*v/2. Scale by a positive integer.
    q = lcm(a.denominator,2)
    A = int(q*a)
    out = {}
    for (m,j),val in p.num.items():
        for k in range(m+1):
            key = k,j+k
            c = comb(m,k)*A**(m-k)*(q//2)**k*q**(nx-m)
            out[key] = out.get(key,0)+val*c
    leaves = verify_rectangle(Poly(out),0,1,delta)
    # Remaining rectangle z in [delta, 3/2-2a].
    assert 0<delta<F(3,2)-2*a
    d,r = delta.denominator,delta.numerator
    out = {}
    for (m,j),val in p.num.items():
        for k in range(j+1):
            key = m,k
            c = comb(j,k)*r**(j-k)*d**(nz-j+k)
            out[key] = out.get(key,0)+val*c
    return leaves+verify_rectangle(Poly(out),a,b,F(3,2)-2*b)


def verify_band(idx,a,b,left,right,p,g):
    T = i.T
    verify_rectangle(g,a,b)
    verify_rectangle(8*(11+S)*g-2*Y*p*T+2*T*T,a,b)
    for jet in i.c.tail():
        verify_rectangle(-i.c.functional(jet,left,right,a,b),a,b)
    low = min(2*a,F(7,5))
    leaves = 0
    for spin in [14,12,10,8,6,4,2,0,-1]:
        start = low if spin==-1 else F(max(3,spin+1))
        width = F(3,2)-start if spin==-1 else 16-start
        den,jet = i.c.radial(start,max(spin,0))
        h = i.c.functional(jet,left,right,a,b)
        if spin>4:
            polynomials = [-h]
        else:
            rhs = retained(start,max(spin,0),p,g)
            polynomials = [exp*den*rhs.p-h*rhs.d for exp in i.c.exponential(start)]
        for k,f in enumerate(polynomials):
            try:
                if spin==-1 and a<F("0.70"):
                    leaves += trapezoid(f,a,b)
                else:
                    leaves += verify_rectangle(f,a,b,width)
            except AssertionError as exc:
                raise AssertionError((idx,spin,k,f.degrees(),exc)) from None
    return leaves


def compare(replay=True):
    angular()
    passed = set()
    for x0,name,cr in ROWS:
        prev,integral = None,F(0)
        point,old = x0,x0
        pieces = [] if x0==BASE else [(x0,name,JOIN)]
        pieces.append((BASE,"ceiling",END))
        for start,file,end in pieces:
            if prev is not None:
                assert point==JOIN
                prev *= (point-start)/(point-old)
            with origin(start):
                for k,a,b,l,r in read(file,start,end):
                    if b<=point:
                        continue
                    assert a==point
                    p,g,v = i.curve(a,b,l,r,prev)
                    if replay and (file,k) not in passed:
                        leaves = verify_band((file,k),a,b,l,r,p,g)
                        print(file,k,a,b,"leaves",leaves,flush=True)
                        passed.add((file,k))
                    prev = i.at(v,b)
                    integral += i.band_integral(a,b,v)
                    point = b
            assert point==end
        assert point==END
        t=X-F(1,2)
        upper = t*(1-F("0.71")*t*t)*(1-F(11,3)*t+8*t*t*sum((-2*t)**j for j in range(17)))
        loss=F(355,113)**2*(i.area(upper,F(1,2),END)/8-integral/96)
        gap = F("0.063805")*(1-cr)-loss
        print("start",x0,"floor integral, ceil loss, floor gap times 10^12",
              (integral*10**12)//1,-((-loss*10**12)//1),(gap*10**12)//1,flush=True)
        assert 0<loss and gap>F(1,81000)


if __name__=="__main__":
    short()
    compare()
