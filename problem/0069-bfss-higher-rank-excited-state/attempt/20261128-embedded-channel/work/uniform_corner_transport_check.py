#!/usr/bin/env python3
"""Exact Ward-null background and residual identities; no numerical work."""
import sympy as s


def main():
    u, v = s.symbols("u v", positive=True, real=True)
    eu, ev = s.symbols("eu ev", real=True)
    j = s.sqrt(3) / 2
    d = s.sqrt(u*u + 3*v*v)
    ca, sa = u/d, s.sqrt(3)*v/d
    aroot, croot = d/s.sqrt(2), s.sqrt(2)*u
    q2 = (1+ca)/2
    ku, kv = eu/u+j/u**2, ev/v+j/v**2
    dk = kv-ku
    X, Y = j-u*eu, j-v*ev
    P, Q = X/u, Y/v
    tau = (s.sqrt(2)*(d+u)+Y*dk/2)/(X+Y)
    g = s.sqrt(u/v)/(2**s.Rational(1,4)*s.sqrt(3))
    gb = s.sqrt(v/u)/(2**s.Rational(1,4)*s.sqrt(3))
    ac, bc = g*tau, gb*(tau-dk/2)
    ef1, tm = 1/s.sqrt(3*v), s.sqrt(d/(3*u*v))
    simp = s.simplify

    # Derive the two real charge columns from the full actual Clifford charge.
    eye2 = s.eye(2)
    sx = s.Matrix([[0,1],[1,0]])
    sz = s.diag(1,-1)
    jj = s.Matrix([[0,1],[-1,0]])
    G1 = s.kronecker_product(sz,eye2)
    G2 = s.kronecker_product(sx,eye2)
    G3 = s.kronecker_product(jj,s.I*sx)
    G4 = s.kronecker_product(jj,s.I*sz)
    ph, qh = s.sqrt((1-ca)/2), s.sqrt((1+ca)/2)
    sr = (s.Matrix.vstack(eye2,s.zeros(2)),
          s.Matrix.vstack(ph*eye2,qh*eye2),
          s.Matrix.vstack(ph*eye2,-qh*eye2))
    ach = s.Matrix.hstack(s.sqrt(2*croot)*sr[0],
                         s.sqrt(2*aroot)*sr[1],
                         s.sqrt(2*aroot)*sr[2])
    # The physical i multiplying eta is preserved by the Clifford transpose.
    csharp = s.Matrix.vstack((s.I*eu*G1+j*G3/u)/s.sqrt(2),
                             (s.I*ev*G2+j*G4/v)/s.sqrt(2))
    # All active-frame entries are real on u,v>0 (in particular d>u).
    lsharp = s.Matrix.vstack(ach.T,csharp)
    ep = s.zeros(14,7)
    ep[0,0]=-1
    ep[2,1]=ep[4,1]=1/s.sqrt(2)
    ep[3,2],ep[5,2]=1/s.sqrt(2),-1/s.sqrt(2)
    for row,col,val in ((6,3,-s.I),(9,4,-s.I),(11,5,s.I),(12,6,s.I)):
        ep[row,col]=val
    qr = ep.H*lsharp
    target = s.Matrix([
        [-s.sqrt(2*croot),0],
        [2*s.sqrt(aroot)*ph,0],
        [0,2*s.sqrt(aroot)*qh],
        [-eu/s.sqrt(2),-j/(s.sqrt(2)*u)],
        [j/(s.sqrt(2)*u),eu/s.sqrt(2)],
        [0,(ev-j/v)/s.sqrt(2)],
        [(ev-j/v)/s.sqrt(2),0],
    ])
    assert (qr[:,[0,3]]-target).applyfunc(simp) == s.zeros(7,2)
    assert qr[:,[1,2]].applyfunc(simp) == s.zeros(7,2)

    # The two charge equations coincide on the regular Cartan plane.
    assert simp(P*ac+Q*bc-2*s.sqrt(2*aroot)*q2*tm) == 0
    assert simp(bc-v*ac/u+v*dk*tm*s.sqrt(aroot)/(2*d)) == 0
    assert simp(s.sqrt(6*v/croot)*ac-tau) == 0

    yp = (sa*ac-s.sqrt(3)*ca*bc)/s.sqrt(aroot)
    ym = (ca*ac+s.sqrt(3)*sa*bc)/s.sqrt(aroot)
    yt = s.sqrt(2/(croot*ca))*ac
    assert simp(yp-dk*sa*ca*tm/2) == 0
    assert simp(yt-ym-dk*sa*sa*tm/2) == 0
    assert simp(yt-ym-sa*yp/ca) == 0

    Wu, Wv = s.sqrt(2)*(1+u/d), 3*s.sqrt(2)*v/d
    euprime, evprime = Wu-j*j/u**3, Wv-j*j/v**3

    def along(f):
        return (s.diff(f,u)*eu+s.diff(f,v)*ev
                +s.diff(f,eu)*euprime+s.diff(f,ev)*evprime)

    # Exact full three-fast equations after the scalar normalization.
    sigma_minus_mu = kv/2-tau
    assert simp(along(ef1)+sigma_minus_mu*ef1
                -j*ef1/(2*v*v)+s.sqrt(2/croot)*ac) == 0

    # The two regular Cartan residuals have one scalar Ward-compatible row.
    rr = along(tau)+ku*tau/2-tau*tau+(d+u)/(s.sqrt(2)*u*d)
    wt = tau-dk/2
    rr_b = along(wt)+((kv+dk)/2-tau)*wt+3/(s.sqrt(2)*d)
    assert simp(s.factor(X*rr+Y*rr_b)) == 0
    assert simp(rr.subs({v:u,ev:eu})) == 0

    source_a = 2**s.Rational(1,4)*q2/s.sqrt(3*u*v)
    source_b = 2**s.Rational(1,4)*(sa/2)/s.sqrt(u*v)
    ra = along(ac)+(sigma_minus_mu+(j/u**2-j/v**2)/2)*ac+source_a
    rb = along(bc)+(sigma_minus_mu-(j/u**2-j/v**2)/2)*bc+source_b
    assert simp(ra-g*rr) == 0
    assert simp(rb+P*g*rr/Q) == 0

    # Actual Newton identities and cancellation of all degree-minus-one terms.
    assert simp(along(ku)-(Wu/u-ku*ku)) == 0
    assert simp(along(kv)-(Wv/v-kv*kv)) == 0
    L0 = s.sqrt(2)*(d+u)/(4*j)
    d0L = -j*s.diff(L0,u)/u-j*s.diff(L0,v)/v
    assert simp(d0L+(Wv/v-Wu/u)/4+(d+u)/(s.sqrt(2)*u*d)) == 0

    # Breathing compatibility with the exact old two-dimensional charge ratio.
    lam, vel = s.symbols("lam vel", positive=True, real=True)
    kb = (s.sqrt(3)/lam-vel)/s.sqrt(6*lam)
    ab = ac.subs({v:u,ev:eu}).subs({u:lam/s.sqrt(2),eu:vel/s.sqrt(2)})
    assert simp(ab-1/(2*s.sqrt(lam/s.sqrt(2))*kb)) == 0

    print("The same actual charge constraints and all three fast equations hold exactly.")
    print("The complete Cartan residual has the one-scalar Ward form.")
    print("The residual vanishes on the exact breathing field.")
    print("The phase-space leading singular source cancels before remainder estimates.")


if __name__ == "__main__":
    main()
