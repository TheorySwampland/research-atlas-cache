"""Outward fixed-dyadic arithmetic and exact physical-source enclosures.

Only Python integers and fractions are used for proof arithmetic.  Display
conversions to float are deliberately outside all certificate assertions.
"""
from fractions import Fraction as F
from math import factorial

BITS = 120
SCALE = 1 << BITS

def ceildiv(a, b):
    return -((-a) // b)

class I:
    __slots__ = ('lo', 'hi')
    def __init__(self, lo, hi=None):
        if hi is None:
            q = F(lo)
            self.lo = q.numerator * SCALE // q.denominator
            self.hi = ceildiv(q.numerator * SCALE, q.denominator)
        else:
            assert lo <= hi
            self.lo, self.hi = int(lo), int(hi)
    @staticmethod
    def hull(lo, hi):
        a, b = I(lo), I(hi)
        return I(a.lo, b.hi)
    @staticmethod
    def coerce(other):
        return other if isinstance(other, I) else I(other)
    def __add__(self, other):
        o = I.coerce(other)
        return I(self.lo + o.lo, self.hi + o.hi)
    __radd__ = __add__
    def __neg__(self):
        return I(-self.hi, -self.lo)
    def __sub__(self, other):
        return self + (-I.coerce(other))
    def __rsub__(self, other):
        return I.coerce(other) + (-self)
    def __mul__(self, other):
        o = I.coerce(other)
        p = [self.lo*o.lo, self.lo*o.hi, self.hi*o.lo, self.hi*o.hi]
        return I(min(p)//SCALE, ceildiv(max(p), SCALE))
    __rmul__ = __mul__
    def __truediv__(self, other):
        o = I.coerce(other)
        assert o.lo > 0 or o.hi < 0, 'division by zero-containing interval'
        rr = [F(a*SCALE, b) for a in (self.lo,self.hi) for b in (o.lo,o.hi)]
        a,b=min(rr),max(rr)
        return I(a.numerator//a.denominator,ceildiv(b.numerator,b.denominator))
    def __rtruediv__(self, other):
        return I.coerce(other)/self
    def __pow__(self, n):
        assert n >= 0 and isinstance(n,int)
        r=I(1);p=self
        while n:
            if n&1:r=r*p
            n//=2
            if n:p=p*p
        return r
    def square(self):
        lower=0 if self.lo<=0<=self.hi else min(self.lo*self.lo,self.hi*self.hi)
        upper=max(self.lo*self.lo,self.hi*self.hi)
        return I(lower//SCALE,ceildiv(upper,SCALE))
    def absolute(self):
        if self.lo>=0:return self
        if self.hi<=0:return -self
        return I(0,max(-self.lo,self.hi))
    def lower(self):return F(self.lo,SCALE)
    def upper(self):return F(self.hi,SCALE)
    def bounds(self):return [str(self.lower()),str(self.upper())]
    def display(self):return [float(self.lower()),float(self.upper())]

class C:
    __slots__=('re','im')
    def __init__(self,re=0,im=0):
        self.re=I.coerce(re);self.im=I.coerce(im)
    @staticmethod
    def coerce(other):return other if isinstance(other,C) else C(other)
    def __add__(self,other):
        o=C.coerce(other);return C(self.re+o.re,self.im+o.im)
    __radd__=__add__
    def __neg__(self):return C(-self.re,-self.im)
    def __sub__(self,other):return self+(-C.coerce(other))
    def __rsub__(self,other):return C.coerce(other)+(-self)
    def __mul__(self,other):
        o=C.coerce(other)
        return C(self.re*o.re-self.im*o.im,self.re*o.im+self.im*o.re)
    __rmul__=__mul__
    def __truediv__(self,other):
        o=C.coerce(other);d=o.re.square()+o.im.square()
        assert d.lo>0
        return C((self.re*o.re+self.im*o.im)/d,(self.im*o.re-self.re*o.im)/d)
    def __rtruediv__(self,other):return C.coerce(other)/self
    def __pow__(self,n):
        r=C(1);p=self
        while n:
            if n&1:r=r*p
            n//=2
            if n:p=p*p
        return r
    def conjugate(self):return C(self.re,-self.im)

def exp_exact(re,im=F(0),terms=96):
    """Enclose exp(re+i im) for exact rational re,im by a Taylor disk.

    The absolute L1 norm R=|re|+|im| bounds |z|; the first neglected
    term and geometric ratios R/(terms+2) give a rational tail bound.
    """
    re,im=F(re),F(im);tr,ti=F(1),F(0);sr,si=tr,ti
    for k in range(1,terms+1):
        tr,ti=(tr*re-ti*im)/k,(tr*im+ti*re)/k
        sr+=tr;si+=ti
    R=abs(re)+abs(im)
    assert R < terms+2
    tail=R**(terms+1)/factorial(terms+1)/(1-R/F(terms+2))
    return C(I.hull(sr-tail,sr+tail),I.hull(si-tail,si+tail))

def source(max_mode=256, phase_halfwidth=F(0)):
    """Complete source at the exact phase or an independent four-phase box.

    The optional half-width is an exact rational bound on each of alpha and
    the three independent beta phases.  cos(h)>=1-h²/2 and |sin(h)|<=|h|
    enclose its unit-circle factor without a numerical trigonometric call.
    """
    alpha=F('0.3209109977740863')
    beta=F('-1.6732632256093569')
    width=F(phase_halfwidth)
    assert 0<=width<=F(1,10)
    def phase_box(w):
        return C(I.hull(1-w*w/2,1),I.hull(-w,w))
    p=exp_exact(-F(1,17),alpha)
    x=exp_exact(-1,beta)
    q=x**3/p
    P=exp_exact(-F(1,17)).re
    out=[None];pm0=xm0=qm0=C(1)
    for m in range(1,max_mode+1):
        pm0=pm0*p;xm0=xm0*x;qm0=qm0*q
        # Inflate the centered Adams powers only once.  Repeatedly multiplying
        # a phase rectangle would cause unnecessary exponential wrapping.
        pm=pm0*phase_box(m*width)
        xm=[xm0*phase_box(m*width) for _ in range(3)]
        qm=qm0*phase_box(4*m*width)
        out.append(1-(1-xm[0])*(1-xm[1])*(1-xm[2])/((1-pm)*(1-qm)))
    return out,P

if __name__=='__main__':
    f,P=source(3)
    print('P',P.display())
    for m in range(1,4):print(m,f[m].re.display(),f[m].im.display())
