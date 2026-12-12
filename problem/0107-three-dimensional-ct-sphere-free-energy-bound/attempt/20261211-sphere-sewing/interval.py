"""Exact arithmetic for interval.md. Run with uv run --no-project python -B interval.py."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

import comparison as c
from comparison import X,Z,X0,T,S,Y,END,Poly,Ratio,poly,verify_rectangle

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def read():
    segs = Path(__file__).with_suffix(".txt").read_text().strip().split("\n\n")
    x = X0
    for i,seg in enumerate(segs):
        header,wl,wr = seg.splitlines()
        a,b = map(F,header.split())
        left,right = [list(map(F,line.split())) for line in (wl,wr)]
        assert len(left)==len(right)==17
        assert a==x and a<b<=END
        x=b
        yield i,a,b,left,right
    assert x==END


def at(p,x):
    assert p.degrees()[1]==0
    return sum(v*x**i for (i,j),v in p.num.items())/F(p.den)


def derivative(p):
    assert p.degrees()[1]==0
    return Poly({(i-1,0):v*i for (i,j),v in p.num.items() if i},p.den)


def lin_solve(rows,n):
    """Exact square system of size n with last column the right side."""
    assert len(rows)==n
    for i in range(n):
        k = next(k for k in range(i,n) if rows[k][i])
        rows[k],rows[i] = rows[i],rows[k]
        rows[i] = [v/rows[i][i] for v in rows[i]]
        for j in range(n):
            if j!=i:
                rows[j] = [a-rows[j][i]*b for a,b in zip(rows[j],rows[i])]
    return [row[-1] for row in rows]


def construct(a,b,p,r,previous,n=7):
    """Choose a rational polynomial. The choice is verified separately."""
    margin = F(1,100000)
    equations = []
    for j in range(n+1):
        if j==0 and previous is not None:
            equations.append([F(1)]+[F(0)]*n+[previous])
            continue
        u = F(j,n)
        x = a+(b-a)*u
        values = [(at(p,x)-1)*u**k+(k*(x-X0)/(b-a)*u**(k-1) if k else 0)
                  for k in range(n+1)]
        equations.append(values+[margin-at(r.p,x)/at(r.d,x)])
    sol = lin_solve(equations,n+1)
    den = 10**18
    v = (X-a)/(b-a)
    return sum(F(-((-q*den)//1),den)*v**i for i,q in enumerate(sol))


def curve(a,b,left,right,previous):
    p,g = [((b-X)*left[i]+(X-a)*right[i])/(b-a) for i in (15,16)]
    ident = c.functional(c.identity(),left,right,a,b)
    den = 9*S*S
    vacuum = g*(9*S-3*S*S)-p*T*(S*S-9)
    d = (1-X)*(2-X)*(3-X)
    u = F(1,2)-F("0.584")*(X-F(1,2))
    cost = (d/100+F("0.072")*(d+u*(2-X)*(3-X))
            +F("0.183")*u*X*(X+1))
    rhs = Ratio(vacuum,den)+Ratio(-T*T*cost,d)+Ratio(-ident)
    v = construct(a,b,p,rhs,previous)
    # The verification only needs these facts about v.
    assert previous is None or at(v,a)>=previous
    assert min(den.num.get((0,0),0),d.num.get((0,0),0))>0
    verify_rectangle(v-F(1,20),a,b)
    verify_rectangle((T*derivative(v)+(p-1)*v)*rhs.d+rhs.p,a,b)
    return p,g,v


def area(p,a,b):
    assert p.degrees()[1]==0
    return sum(F(v,p.den*(i+1))*(b**(i+1)-a**(i+1)) for (i,j),v in p.num.items())


def band_integral(a,b,v):
    # Use a positive constant k close to the reciprocal on this band.
    k = F(round(100/at(v,(a+b)/2)),100)
    assert k>0
    # (1-k*v)^8/v is nonnegative.
    return area(k*T*sum((1-k*v)**j for j in range(8)),a,b)


def int_check():
    previous = None
    integral = F(0)
    for i,a,b,left,right in read():
        p,g,v = curve(a,b,left,right,previous)
        integral += band_integral(a,b,v)
        previous = at(v,b)
    t = X-F(1,2)
    A = t*(1-F(71,100)*t*t)*(1-F(11,3)*t+8*t*t*sum((-2*t)**j for j in range(17)))
    loss = F(355,113)**2*(area(A,F(1,2),END)/8-integral/96)
    print("Lower bound times 10^12, rounded down:",(integral*10**12)//1)
    print("Loss bound times 10^12, rounded up:",-((-loss*10**12)//1),flush=True)
    return loss


@lru_cache(None)
def angular():
    # Keep the j+2 correction in the angular integral.
    p0,p1,coeff,total,fun = poly(1),Z,F(1),F(0),poly(0)
    for j in range(1,41):
        coeff *= F(2*j,2*j+1)
        if j==1:
            continue
        p0,p1 = p1, ((2*j-1)*Z*p1-(j-1)*p0)/j
        term = (F(1,(2*j-2)**2)-F(1,(2*j+3)**2)
                - F(j,2*j+3)*(F(1,(2*j)**2)-F(1,(2*j+5)**2)))
        assert term>0
        d = (2*j+1)*coeff*term/(2*j)
        fun += d*p1
        total += d
    remainder = 3*coeff/(8*39)
    assert total+remainder<F("0.183")
    neg = Poly({(i,j):v*(-1)**j for (i,j),v in fun.num.items()},fun.den)
    for half in (fun,neg):
        verify_rectangle(half+F("0.072")-remainder,0,1,1)
    # High scalar slack, worst case s=3/2. Set z=E-3.
    def high(z):
        b,u,v = z+F(9,2),z+2,z+F(13,2)
        # 2/b^3 - (u^-2-v^-2)/6 <= (1/z+1/b)/1000.
        return (6*(b+z)*b**2*u**2*v**2
                -12000*z*u**2*v**2+1000*z*b**3*(v*v-u*u))
    verify_rectangle(high(Z),0,1,16)
    assert min(high(Z+16).num.values())>=0
    # Low scalar and vector gains relative to the coarse rational expression.
    lo,hi = F(4,3),F(3,2)
    saving = ((lo-1)/(6*(hi+4)**2)
               +(lo/30+F(1,60))*(1/(hi+1)**2-1/(lo+F(3,2)+4)**2)
               +lo/(60*(hi+4)))
    assert saving>=F("0.014")
    c.angular()  # The common vector and identity bounds.


def cost(e):
    return (Ratio(2,(e+S)**3)+Ratio(1,6*(e-1))
            + Ratio(e/60+F(1,1000),3-e)+F("-0.086"))


def retained(start, spin, p, g):
    e = start+Z
    if spin==2:
        r2 = c.state(e+2,p,g,1)
        r4 = c.state(e+4,p,g,1)
        # Positive denominators in both paths through level two.
        c11,c13 = (e-3)/5,3*(e+2)/10
        c20 = Ratio(c11*(e-1)**2,12*(e-2))
        c22 = Ratio(c11*(e+2)**2*2/3+c13*(e-3)**2*3/7,4*e-2)
        mix = (Ratio(c20.p*(e+2)**2,c20.d)
               +Ratio(c22.p*(e-1)**2*2/5,c22.d))
        c40 = Ratio(mix.p*(e+1)**2,mix.d*(6*e-4)*3*(8*e-2))
        return Ratio(c20.p*r2.p,c20.d*r2.d)+Ratio(c40.p*r4.p,c40.d*r4.d)
    assert spin==0
    low = start<3
    res = c.state(e,p,g,-1 if low else 1)
    num,den = poly(1),poly(1)
    for j in range(3 if low else 2):
        num *= ((e/2+j)*((e-1)/2+j))**2
        den *= (j+1)*(F(3,2)+j)*(e+j)*(e-F(1,2)+j)
        u = c.state(e+2*j+2,p,g,1)
        res += Ratio(num*u.p,den*u.d)
    if low:
        extra = cost(e)
        res += Ratio(-T*T*extra.p,extra.d)
    return res


def verify_band(i,a,b,left,right,p,g):
    verify_rectangle(g,a,b)
    # First omitted energy is at least nine.
    verify_rectangle(6*(9+S)*g-2*Y*p*T+2*T*T,a,b)
    for jet in c.tail():
        verify_rectangle(-c.functional(jet,left,right,a,b),a,b)
    low = F(7,5) if a>=F("0.70") else F(4,3)
    leaves = 0
    for spin in [14,12,10,8,6,4,2,0,-1]:
        start = low if spin==-1 else F(max(3,spin+1))
        width = F(3,2)-start if spin==-1 else 16-start
        den,jet = c.radial(start,max(spin,0))
        h = c.functional(jet,left,right,a,b)
        if spin>2:
            polynomials = [-h]
        else:
            rhs = retained(start,max(spin,0),p,g)
            polynomials = [exp*den*rhs.p-h*rhs.d for exp in c.exponential(start)]
        for k,f in enumerate(polynomials):
            try:
                leaves += verify_rectangle(f,a,b,width)
            except AssertionError as ex:
                raise AssertionError(("band, spin, bracket",i,spin,k,f.degrees(),ex)) from None
    return leaves


def verify():
    angular()
    # Machin identity and alternating series, with upper bounds for pi.
    atan = lambda q,n: sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
    assert 16*atan(5,7)-4*atan(239,2)<F(355,113)
    assert F(355,113)**2/3 < 4-F("0.71")
    loss = int_check()
    assert 0<loss<F(317,100000)<F(51,16000)
    prev = None
    for i,a,b,left,right in read():
        p,g,v = curve(a,b,left,right,prev)
        prev = at(v,b)
        leaves = verify_band(i,a,b,left,right,p,g)
        print("band",i,a,b,"leaves",leaves,flush=True)
    print("All spectrum and integral bounds verified.")


if __name__=="__main__":
    verify()
