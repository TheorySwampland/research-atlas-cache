#!/usr/bin/env python3
"""Exact corner-mode algebra, retaining the dangerous Cartan feed.

No numerical integration, parameter sampling or spectral discretization.
This checks mode identities, not the separate uniform matching theorem.
"""
import sympy as s


def main():
    u,v=s.symbols('u v',positive=True,real=True)
    rt=s.sqrt
    j=rt(3)/2
    d=rt(u*u+3*v*v)
    D=v*v-u*u
    k=u/d
    sine=rt(3)*v/d
    o1,o2=j/u**2,j/v**2
    hh=(o2*k*k+o1*sine*sine)/2
    theta_dot=(o1-o2)*sine*k
    deriv=lambda f:s.simplify(-j*s.diff(f,u)/u-j*s.diff(f,v)/v)
    rA=rt(3)*v/(d+u)
    obs=lambda us,up,um:s.simplify(rA*(us-rt(k)*um)+rt(k)*up)
    zero=[rt(2/(3*v)),s.S.Zero,-rt(d/(6*u*v))]
    one=[s.S.Zero,rt(2*u*v/d),-rt(6)*D/(4*rt(u*v*d))]
    for us,up,um in (zero,one):
        assert s.simplify(deriv(us)-o2*us/2) == 0
        assert s.simplify(deriv(up)+hh*up) == 0
        assert s.simplify(deriv(um)+theta_dot*up-hh*um) == 0
    obs0=rt(s.Rational(3,2))*rA/rt(v)
    obs1=rt(2)*rt(v)*(d+4*u)/(4*(d+u))
    assert s.simplify(obs(*zero)-obs0) == 0
    assert s.simplify(obs(*one)-obs1) == 0

    # Half-Cartan mode: full Cartan angular solution and fast Yukawa feed.
    cart=s.Matrix([1,-1,0,0])/rt(u*v)
    T=s.diag(s.Matrix([[-o2,o1],[o1,-o2]])/2,
             s.Matrix([[o2,o1],[o1,o2]])/2)
    assert (cart.applyfunc(deriv)+T*cart).applyfunc(s.simplify) == s.zeros(4,1)
    factor=2**s.Rational(5,4)
    us=factor*u/rt(3*v)
    up=-factor*rt(u*v/d)
    um=-factor*u*u/rt(3*d*u*v)
    y_short=2**s.Rational(1,4)/(u*rt(v))
    y_plus=s.S.Zero
    y_minus=-2**s.Rational(1,4)/rt(u*v*d)
    assert s.simplify(deriv(us)-o2*us/2+y_short) == 0
    assert s.simplify(deriv(up)+hh*up+y_plus) == 0
    assert s.simplify(deriv(um)+theta_dot*up-hh*um+y_minus) == 0
    assert obs(us,up,um) == 0
    # Match its actual fixed k1 fast component at isotropy.
    fast_iso=s.Matrix([us,rt(3)*up/2-um/2,up/2+rt(3)*um/2]).subs(v,u)
    k1=s.Matrix([-1/rt(3),1/rt(6),1/rt(2)])
    assert (fast_iso+factor*rt(u)*k1).applyfunc(s.simplify) == s.zeros(3,1)

    # The other Cartan half mode has degree zero.
    left=s.Matrix([rt(u/v),rt(u/v),-rt(v/u),rt(v/u)])/2
    assert (left.applyfunc(deriv)+T*left).applyfunc(s.simplify) == s.zeros(4,1)

    # Fixed normalization converts the mode overlaps to the two
    # conditional crest constants; no dynamical remainder is asserted.
    cc,amp,c0,c1=s.symbols('cc amp c0 c1',positive=True,real=True)
    vv=(d-2*u)/(2*rt(v))
    endpoint={u:cc/rt(2),v:2*cc/rt(3)}
    de=5*cc**2/6
    paired0=de*(-amp*2**s.Rational(1,4)*c0)*obs0*(-2**s.Rational(1,4)/amp)*vv
    paired1=de*(-amp*2**s.Rational(3,4)*c1)*obs1*(-2**s.Rational(1,4)/amp)*vv
    assert s.simplify(paired0.subs(endpoint)-s.Rational(5,16)*c0*cc**2) == 0
    assert s.simplify(paired1.subs(endpoint)-s.Rational(35,96)*c1*cc**3) == 0
    print('Both fast corner modes have the stated nonzero angular observation.')
    print('The dangerous Cartan half mode cancels exactly with its full Yukawa feed.')
    print('The other Cartan half mode and the fixed breathing match hold.')
    print('Conditional crest constants are 5/16 and 35/96, with no unknown normalization.')


if __name__=='__main__':
    main()
