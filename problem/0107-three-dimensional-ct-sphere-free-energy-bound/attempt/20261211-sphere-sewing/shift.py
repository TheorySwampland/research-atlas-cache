"""Extend the integral bound to a later start. Needs the interval certificate."""
from contextlib import contextmanager
from fractions import Fraction as F
from pathlib import Path

import interval as i

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


START = F("0.519")
JOIN = F("0.54")


@contextmanager
def later():
    # Keep the two verified source files unmodified. Only the local variable
    # t=x-x0 is translated. The physical x, s and y are unchanged.
    original = i.X0,i.T,i.c.T
    try:
        i.X0 = START
        i.T = i.c.T = i.X-START
        yield
    finally:
        i.X0,i.T,i.c.T = original


def read():
    prev = START
    for k,group in enumerate(Path(__file__).with_suffix(".txt").read_text().strip().split("\n\n")):
        header,u,v = group.splitlines()
        a,b = map(F,header.split())
        left,right = (list(map(F,row.split())) for row in (u,v))
        assert a==prev and a<b<=JOIN and len(left)==len(right)==17
        prev = b
        yield k,a,b,left,right
    assert prev==JOIN


def verify(replay=True):
    prev,integral = None,F(0)
    with later():
        for k,a,b,l,r in read():
            p,g,v = i.curve(a,b,l,r,prev)
            if replay:
                leaves = i.verify_band(k,a,b,l,r,p,g)
                print("new segment",k,a,b,"leaves",leaves,flush=True)
            prev = i.at(v,b)
            integral += i.band_integral(a,b,v)
    # Switch back to t=x-0.51831 and preserve t/V at the switch.
    prev *= (JOIN-i.X0)/(JOIN-START)
    next_left = JOIN
    for k,a,b,l,r in i.read():
        if b<=JOIN:
            continue
        assert a==next_left
        next_left = b
        p,g,v = i.curve(a,b,l,r,prev)
        # Conditions on p, g and the crossing weights were verified on
        # this entire interval by interval.py. They do not depend on V.
        prev = i.at(v,b)
        integral += i.band_integral(a,b,v)
    assert next_left==i.END
    t=i.X-F(1,2)
    upper = t*(1-F("0.71")*t*t)*(1-F(11,3)*t+8*t*t*sum((-2*t)**j for j in range(17)))
    loss=F(355,113)**2*(i.area(upper,F(1,2),i.END)/8-integral/96)
    print("Lower bound times 10^12, rounded down:",(integral*10**12)//1)
    print("Loss bound times 10^12, rounded up:",-((-loss*10**12)//1))
    assert 0<loss<F("0.003291")<(1-F("0.948"))*F(51,800)
    return loss


if __name__=="__main__":
    i.verify()
    verify()
