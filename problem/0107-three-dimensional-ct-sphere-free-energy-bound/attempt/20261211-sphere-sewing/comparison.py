"""Exact polynomial certificate for the differential comparison in comparison.md.

Run using uv run --no-project python -B comparison.py.
All coefficients of the test functionals are given in comparison.txt.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, gcd, isqrt, lcm
from pathlib import Path

import crossing as c

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


class Poly:
    """Bivariate polynomial over Q with a single positive denominator.

    Coordinates are x (external dimension), z (shifted internal dimension).
    """
    def __init__(self, num, den=1):
        assert type(den) is int and den > 0
        self.num = {k:v for k, v in num.items() if v}
        self.den = den

    def __neg__(self):
        return Poly({k:-v for k,v in self.num.items()}, self.den)

    def __add__(self, v):
        v = poly(v)
        g = gcd(self.den, v.den)
        a, b = v.den // g, self.den // g
        out = {k:t*a for k,t in self.num.items()}
        for k,t in v.num.items():
            out[k] = out.get(k, 0) + b*t
        return Poly(out, self.den*a)

    __radd__ = __add__

    def __sub__(self, v):
        return self + (-v)

    def __rsub__(self, v):
        return v + (-self)

    def __mul__(self, v):
        v = poly(v)
        out = {}
        for (i,j),u in self.num.items():
            for (k,h),w in v.num.items():
                key = (i+k, j+h)
                out[key] = out.get(key, 0)+u*w
        return Poly(out, self.den*v.den)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert type(n) is int and n >= 0
        out = poly(1)
        for _ in range(n):
            out = out*self
        return out

    def __truediv__(self, v):
        return self * (1/F(v))

    def degrees(self):
        return tuple(max((j[i] for j in self.num),default=0) for i in (0,1))


def poly(v):
    if isinstance(v, Poly):
        return v
    v = F(v)
    return Poly({(0,0):v.numerator}, v.denominator)


X, Z = Poly({(1,0):1}), Poly({(0,1):1})


class Ratio:
    """Unreduced numerator and denominator. Only positive denominators are used."""
    def __init__(self, p, d=1):
        self.p = poly(p)
        self.d = poly(d)

    def __add__(self, v):
        if not isinstance(v, Ratio):
            v = Ratio(v)
        return Ratio(self.p*v.d+self.d*v.p, self.d*v.d)

    __radd__ = __add__


@lru_cache(None)
def controls(n, a, b):
    """Matrix for x^i -> degree n Bernstein controls on [a,b].

    Scale the entire matrix by one common positive integer.
    """
    a, b = F(a), F(b)
    q = lcm(a.denominator, b.denominator)
    A,D = int(a*q),int((b-a)*q)
    k = lcm(*(comb(n,i) for i in range(n+1)))
    out = []
    for j in range(n+1):
        if A == 0:
            row = [comb(j,i)*D**i*q**(n-i)*(k//comb(n,i)) if i<=j else 0
                   for i in range(n+1)]
        else:
            row = [q**(n-i)*sum(comb(i,h)*A**(i-h)*D**h*comb(j,h)*(k//comb(n,h))
                                for h in range(min(i,j)+1)) for i in range(n+1)]
        out.append([(i,t) for i,t in enumerate(row) if t])
    return out


def rectangle(p, a, b, width):
    """Return Bernstein array indexed first by x, then by z."""
    nx,nz = p.degrees()
    if nz == 0:
        # Includes the case of a constant.
        return [[sum(t*p.num.get((i,0),0) for i,t in row)] for row in controls(nx,a,b)]
    mat = [[p.num.get((i,j),0) for i in range(nx+1)] for j in range(nz+1)]
    tmp = [[sum(t*v[i] for i,t in row) for v in mat] for row in controls(nx,a,b)]
    return [[sum(t*v[i] for i,t in row) for row in controls(nz,0,width)] for v in tmp]


def corner_square(grid):
    """Remove a PSD homogeneous quadratic near the double zero x=x0, E=3.

    For Bernstein degrees m,n, the controls of x^2, xz and z^2 on [0,1]^2
    are i(i-1)/(m(m-1)), ij/(mn) and j(j-1)/(n(n-1)).
    """
    m,n = len(grid)-1,len(grid[0])-1
    if m<2 or n<2 or grid[0][0] or grid[1][0] or grid[0][1] or grid[1][1]>=0:
        return False
    a,b,d = grid[2][0],grid[1][1],grid[0][2]
    # Subtract 9999/10000 of each pure quadratic and all of the mixed term.
    if not (a>0 and d>0 and (10000*b)**2*m*n <= 9999**2*a*d*(m-1)*(n-1)):
        return False
    return all(10000*row[j] >= 9999*(comb(i,2)*a+comb(j,2)*d)+10000*i*j*b
               for i,row in enumerate(grid) for j in range(n+1))


def cover(grid, dx=0, dz=0, ix=0, iz=0):
    """Prove nonnegativity on one rectangle using exact bisection."""
    if all(min(v) >= 0 for v in grid) or corner_square(grid):
        return 1
    if any(v[0]<0 or v[-1]<0 for v in (grid[0],grid[-1])):
        raise AssertionError(("negative corner",ix,dx,iz,dz))
    if dx+dz >= 56:
        raise AssertionError(("refine rectangle",ix,dx,iz,dz))
    # Prefer z until a row along x needs refinement.
    use_x = len(grid)>1 and (len(grid[0])==1 or any(v[0]<0 or v[-1]<0 for v in grid)
                             or dz > 6+2*dx)
    if use_x:
        l,r = c.split(grid)
        return cover(l,dx+1,dz,2*ix,iz)+cover(r,dx+1,dz,2*ix+1,iz)
    l,r = c.split(list(zip(*grid)))
    return (cover(list(zip(*l)),dx,dz+1,ix,2*iz)
            + cover(list(zip(*r)),dx,dz+1,ix,2*iz+1))


def verify_rectangle(p, a, b, width=1):
    return cover(rectangle(p, a, b, width))


# Exact jet polynomials over Q(sqrt(2)).
ORDER = 9
DIGITS = 10**100
ROOT = isqrt(2*DIGITS**2)
assert ROOT**2 < 2*DIGITS**2 < (ROOT+1)**2


@lru_cache(None)
def jets():
    """Each vector index selects one derivative in the order used by crossing.py."""
    prev = c.X, c.X_RADIUS, c.WEIGHT
    out = []
    assert c.ORDER == ORDER and len(c.DERIV) == 15
    try:
        c.X, c.X_RADIUS = F(0),F(1)
        for i in range(15):
            c.WEIGHT = [10**13*int(j==i) for j in range(15)]
            out.append(c.jet_weight())
    finally:
        c.X,c.X_RADIUS,c.WEIGHT = prev
    return out


def envelope(tensor, scale):
    """Enclose each coefficient of a polynomial in the nonnegative x,z."""
    lower,upper = {},{}
    for key,(u,v) in tensor.items():
        a = u*DIGITS+v*ROOT
        lower[key] = a+min(0,v)
        upper[key] = a+max(0,v)
    return Poly(lower,DIGITS*scale), Poly(upper,DIGITS*scale)


def apply_jets(moments, scale):
    """moments[m,k] is the numerator polynomial for E^m [j(j+1)]^k."""
    data = []
    for jet in jets():
        d = lcm(*(k for v in jet.values() for k in (v.a.denominator,v.b.denominator)))
        out = {}
        for (m,k,h),v in jet.items():
            a,b = int(v.a*d),int(v.b*d)
            for j,(u,w) in enumerate(moments[m,k]):
                i1,i2 = out.get((h,j),(0,0))
                out[h,j] = i1+u*a+2*w*b,i2+u*b+w*a
        data.append(envelope(out, scale*d))
    return data


@lru_cache(None)
def radial(start, spin):
    """Clear the Casimir denominators, then collect the 30 moments exactly."""
    nmax = int((16-start)//2)
    assert start+2*(nmax+1)>16
    den, coeff = c.block_basis(start,spin,nmax)
    base = start.denominator
    common = lcm(*(a.denominator for row in [den,*coeff.values()] for a in row))
    den_i = [int(t*common) for t in den]
    assert den_i[0]>0 and min(den_i)>=0
    coeff_i = {k:[int(t*common) for t in row] for k,row in coeff.items()}
    moments = {}
    for n in range(nmax+1):
        v = c.R**(2*n)
        assert type(v.a) is int and type(v.b) is int
        for k in range(ORDER//2+1):
            ang = []
            for (level,j),row in coeff_i.items():
                if level == n:
                    ang = c.add(ang,c.scale(row,(j*(j+1))**k))
            for m in range(ORDER+1-2*k):
                term = c.mul(ang,c.power([start.numerator+2*n*base,base],m))
                old = moments.setdefault((m,k),[])
                old.extend([(0,0)]*(len(term)-len(old)))
                for h,t in enumerate(term):
                    a,b = old[h]
                    u = t*base**(ORDER-m)
                    old[h] = a+v.a*u,b+v.b*u
    d = Poly({(0,j):v for j,v in enumerate(den_i)})
    return d,apply_jets(moments,base**ORDER)


def half_controls(values):
    """Subdivide a Bernstein row in Q(sqrt(2)), without rescaling."""
    l,r = [],[]
    while values:
        l.append(values[0])
        r.append(values[-1])
        values = [(x+y)/2 for x,y in zip(values,values[1:])]
    return l+r[-2::-1]


@lru_cache(None)
def tail():
    """Bernstein in 1-16/E and in j(j+1)/(E(E-1)), each bisected once."""
    table = {}
    for m in range(ORDER+1):
        for k in range((ORDER-m)//2+1):
            t = c.mul(c.power([15,1],k),c.power([1,-1],ORDER-m-2*k))
            t = c.bern(c.scale(t,16**(m+k)),ORDER)
            u = c.bern([0]*k+[1],ORDER//2)
            # half_controls uses exact division for Frac or K inputs.
            table[m,k] = [a*b for a in half_controls(t) for b in half_controls(u)]
    out = []
    for idx in range((2*ORDER+1)*(2*(ORDER//2)+1)):
        values = {key:row[idx] for key,row in table.items()}
        d = lcm(*(v.denominator for v in values.values()))
        out.append(apply_jets({key:[(int(v*d),0)] for key,v in values.items()},d))
    return out


def identity():
    return apply_jets({(m,k):[(int(m==k==0),0)]
                       for m in range(ORDER+1) for k in range((ORDER-m)//2+1)},1)


def functional(jet, left, right, a, b):
    """A polynomial upper bound, without cancelling signs of the endpoint weights."""
    def endpoint(w):
        return sum((upper if u>=0 else lower)*u for (lower,upper),u in zip(jet,w))
    return ((b-X)*endpoint(left)+(X-a)*endpoint(right))/(b-a)


X0 = F("0.51831")
JOIN = F("0.68")
END = F("0.75")
LOW = F("1.40")
T = X-X0
S = 3-2*X
Y = 3-X


def curve(right=False):
    v = F("0.086")+T/4+F("1.20")*T**2
    dv = poly(F(1,4))+F("2.40")*T
    if right:
        v += F("0.67")*(X-JOIN)**2
        dv += F("1.34")*(X-JOIN)
    return v,v-T*dv


def angular():
    """Two scalar and vector angular remainders and the high-spin majorant."""
    # Sum of d_j for j>=2. Bound the tail after j=40 by a telescoping sum.
    p0,p1,coeff,tot,f = poly(1),Z,F(1),F(0),poly(0)
    for j in range(1,41):
        coeff *= F(2*j,2*j+1)
        if j==1:
            continue
        p0,p1 = p1, ((2*j-1)*Z*p1-(j-1)*p0)/j
        d = (2*j+1)*coeff/(8*j*(j-1)**2)
        tot += d
        f += d*p1
    # (2j+1)/(8j) <= 3/8, and coeff decreases in j.
    tail_sum = 3*coeff/(8*39)
    assert tot+tail_sum < F(6,25)
    # f(w)>=-1/10+tail_sum for -1<=w<=1.
    neg = Poly({(i,j):v*(-1)**j for (i,j),v in f.num.items()},f.den)
    for half in (f,neg):
        verify_rectangle(half+F(1,10)-tail_sum,0,1,1)
    # Ratio bound D(E)/A_1(E) <= 1/10, where E=4+Z.
    e = 4+Z
    v = (e+3)*(4*e-3)*(e-2)**2 - 50*(4*e+1)*(e-4)
    # 5/(e+3) * (4e+1)/(4e-3) * (e-4)/(e-2)^2
    verify_rectangle(v,0,1,1)
    e = 5+Z
    assert min(((e+3)*(4*e-3)*(e-2)**2 - 50*(4*e+1)*(e-4)).num.values())>=0
    # 2/(E+s)^3 <= A_0(E)/80 for E>=3, s>=3/2.
    # Write z=E-3 and verify the minimum piecewise.
    v = (2*Z+F(9,2))*(Z+F(9,2))**2-160*Z
    verify_rectangle(v,0,1,4)
    t = Z+4
    assert min(((2*t+F(9,2))*(t+F(9,2))**2-160*t).num.values())>=0
    assert F(1,5)*(F(4,49)-F(1,25)) < F(1,100)
    return tot+tail_sum


def energy_cost(e):
    return (Ratio(2,(e+S)**3)+Ratio(1,6*(e-1))
            + Ratio(e/60+F(1,80),3-e)+F(-1,10))


def state(e, p, g, sign):
    """t^2 H''(E) - p t H'(E) + g H(E)."""
    a,b = e-3,e+S
    u = 2*T**2*(a**3+b**3)-p*T*a*b*(b*b-a*a)+g*a*a*b*b*(a+b)
    return Ratio(sign*u,sign*a**3*b**3)


def retained(start, spin, p, g):
    e = start+Z
    if spin==2:
        r = state(e+2,p,g,1)
        return Ratio((e-3)*(e-1)**2*r.p,60*(e-2)*r.d)
    assert spin==0
    low = start==LOW
    res = state(e,p,g,-1 if low else 1)
    num,den = poly(1),poly(1)
    for j in range(3 if low else 1):
        num *= ((e/2+j)*((e-1)/2+j))**2
        den *= (j+1)*(F(3,2)+j)*(e+j)*(e-F(1,2)+j)
        u = state(e+2*j+2,p,g,1)
        res += Ratio(num*u.p,den*u.d)
    if low:
        extra = energy_cost(e)
        res += Ratio(-T*T*extra.p,extra.d)
    return res


@lru_cache(None)
def exponential(start):
    """Two polynomial bounds on (4 rho_*)^(-Delta), 0<=Delta<=16."""
    # log((4rho_*)^-1)=2 log((1+sqrt(2))/2).
    lower, upper = F("0.37645281"),F("0.37645282")
    lroot = F(ROOT,DIGITS)
    uroot = F(ROOT+1,DIGITS)
    u = (lroot-1)/(lroot+3)
    v = (uroot-1)/(uroot+3)
    def approx(s):
        return 4*sum(s**(2*j+1)/(2*j+1) for j in range(9))
    assert lower < approx(u) < approx(v)+4*v**19/(19*(1-v*v)) < upper
    # Positive Taylor remainder at most twice the first omitted term.
    assert upper*16 < 9
    lo,hi = (start+Z)*lower,(start+Z)*upper
    def taylor(z):
        return sum(z**k/factorial(k) for k in range(17))
    return taylor(lo),taylor(hi)+2*hi**17/factorial(17)


def parse():
    data = Path(__file__).with_suffix(".txt").read_text()
    x = X0
    for idx,row in enumerate(data.strip().split("\n\n")):
        head,wl,wr = row.splitlines()
        a,b,u = map(F,head.split())
        left,right = [list(map(F,line.split())) for line in (wl,wr)]
        assert len(left)==len(right)==17
        assert a==x and a<b<=END and not a<JOIN<b and LOW<u<2
        x=b
        yield idx,a,b,u,left,right
    assert x==END


def phase_one(a,b,left,right):
    """Inequalities independent of the internal dimension."""
    p,g = [((b-X)*left[i]+(X-a)*right[i])/(b-a) for i in (15,16)]
    v,m = curve(a>=JOIN)
    # q(E) <= q(7), E>=7. First use a linear lower bound, dropping 2 q^2.
    verify_rectangle(g,a,b)
    verify_rectangle(4*(7+S)*g-2*Y*p*T+2*T*T,a,b)
    # Vacuum moments. The stress does not enter this long-range comparison.
    # A_0=1/s-1/3, B_0=1/9-1/s^2.
    d = 9*S*S
    num = g*(9*S-3*S*S)-p*T*(S*S-9)
    # GFF angular majorant. 4^-x <= 1/2 - 0.584(x-1/2) by convexity.
    assert F("0.354")**2>F(1,8)
    d2 = (1-X)*(2-X)*(3-X)
    u = F(1,2)-F("0.584")*(X-F(1,2))
    # 1/100 also pays for the inner radial identity minus the disconnected term.
    cost = d2/100+(d2+u*(2-X)*(3-X))/10+F(6,25)*u*X*(X+1)
    ident = functional(identity(),left,right,a,b)
    verify_rectangle(((p*v-ident-m)*d+num)*d2-T*T*cost*d,a,b)
    for j,jet in enumerate(tail()):
        verify_rectangle(-functional(jet,left,right,a,b),a,b)
    return p,g


def verify_band(index,a,b,emax,left,right):
    p,g = phase_one(a,b,left,right)
    counts = []
    for spin in [14,12,10,8,6,4,2,0,-1]:
        start = LOW if spin==-1 else F(max(3,spin+1))
        width = emax-start if spin==-1 else 16-start
        d,jet = radial(start,max(spin,0))
        h = functional(jet,left,right,a,b)
        if spin>2:
            polynomials = [-h]
        else:
            rhs = retained(start,max(spin,0),p,g)
            polynomials = [exp*d*rhs.p-h*rhs.d for exp in exponential(start)]
        for k,f in enumerate(polynomials):
            try:
                counts.append(verify_rectangle(f,a,b,width))
            except AssertionError as ex:
                raise AssertionError(("band, spin, bracket",index,spin,k,f.degrees(),ex)) from None
    print("band",index,"x",a,b,"upper",emax,"leaves",sum(counts),flush=True)


def integrate():
    """Integrate two explicit polynomial bounds over rational intervals."""
    def area(p,a,b):
        assert all(j==0 for i,j in p.num)
        return sum(F(v,p.den*(i+1))*(b**(i+1)-a**(i+1)) for (i,j),v in p.num.items())

    t = X-F(1,2)
    upper = t*(1-F(2,3)*t*t)*(1-F(11,3)*t+8*t*t*sum((-2*t)**k for k in range(9)))
    integral = F(0)
    for right,a,b in [(False,X0,JOIN),(True,JOIN,END)]:
        v,m = curve(right)
        integral += area(6*T*sum((1-6*v)**j for j in range(12)),a,b)
    loss = area(upper,F(1,2),END)/8-integral/96
    assert 0<loss and F(484,49)*loss<F(311,100000)<F(1,320)
    print("Integral W >",F(17894,100000),", loss <",F(311,100000))
    assert integral>F(17894,100000)


def verify():
    angular()
    integrate()
    for row in parse():
        verify_band(*row)
    print("All bands verified.")


if __name__=="__main__":
    verify()
