#!/usr/bin/env python3
"""Exact corner and breathing-connection identities; no numerical work."""
import sympy as s


def main():
    u, v, j = s.symbols("u v j", positive=True, real=True)
    rt = s.sqrt
    d = rt(u*u + 3*v*v)
    k = u/d
    sin = rt(3)*v/d
    pq = sin/2
    p2, q2 = (1-k)/2, (1+k)/2
    o1, o2 = j/u**2, j/v**2
    hh = (o2*k*k + o1*sin*sin)/2
    angle_rate = (o1-o2)*sin*k
    deriv = lambda f: s.simplify(-j*s.diff(f,u)/u-j*s.diff(f,v)/v)
    us, um = 1/rt(3*v), rt(d/(3*u*v))
    vs, vm = rt(v/3), 2*rt(u*v/d)/rt(3)
    vp = (v*v-u*u)/(2*rt(u*v*d))
    assert s.simplify(deriv(us)-o2*us/2) == 0
    assert s.simplify(deriv(um)-hh*um) == 0
    assert s.simplify(deriv(vm)+hh*vm) == 0
    assert s.simplify(deriv(vp)-hh*vp-angle_rate*vm) == 0
    assert s.simplify(us-rt(k)*um) == 0
    residual_forward = rt(3)*v/(d+u)*(vs-rt(k)*vm)+rt(k)*vp
    assert s.simplify(residual_forward-(d-2*u)/(2*rt(v))) == 0
    gs, gm=rt(2/(3*v)),-rt(d/(6*u*v))
    assert s.simplify(deriv(gs)-o2*gs/2) == 0
    assert s.simplify(deriv(gm)-hh*gm) == 0
    rg=rt(3)*v/(d+u)*(gs-rt(k)*gm)
    assert s.simplify(rg-rt(s.Rational(3,2))*rt(3)*rt(v)/(d+u)) == 0

    ac = 2**s.Rational(1,4)*rt(u/v)*(u+d/4)/(2*rt(3)*j)
    bc = 2**s.Rational(1,4)*rt(v/u)*rt(3)*d/(8*j)
    source = 2**s.Rational(1,4)/rt(3*u*v)
    assert s.simplify(deriv(ac)+(o1-o2)*ac/2+source*q2) == 0
    assert s.simplify(deriv(bc)-(o1-o2)*bc/2+source*rt(3)*pq) == 0
    root_a, root_c = d/rt(2), rt(2)*u
    yp = (2*pq*ac-rt(3)*k*bc)/rt(root_a)
    ym = (k*ac+2*rt(3)*pq*bc)/rt(root_a)
    yt = rt(2/(root_c*k))*ac
    dk = -(d-2*u)/(rt(2)*j)
    assert s.simplify(yp-dk*sin*k*um/2) == 0
    assert s.simplify(yt-ym-dk*sin*sin*um/2) == 0

    # Complete moving-frame connection on the inward breathing branch.
    lam = s.symbols("lam", positive=True, real=True)
    om = rt(3)
    vel = om*(lam-1)*rt(2*lam+1)/lam
    P = 1+2*lam**3
    assert s.simplify(vel**2-(3/lam**2-9+6*lam)) == 0
    assert s.simplify(vel*s.diff(vel,lam)-(3-3/lam**3)) == 0
    # Order: k4, r0, k1, (k2+k3)/sqrt2, (k2-k3)/sqrt2.
    h5 = s.zeros(5)
    h5[0,1]=h5[1,0]=rt(6)/(2*rt(lam))
    h5[1,2]=h5[2,1]=om/(2*lam**2)
    h5[1,3]=h5[3,1]=om/rt(2*lam)
    h5[2,4]=h5[4,2]=-om/rt(2*lam)
    h5[3,4]=h5[4,3]=-om/lam**2
    metric = s.diag(-1,1,-1,-1,1)
    assert s.simplify(h5*metric+metric*h5) == s.zeros(5)
    charge = s.Matrix([0,0,rt(2*lam/3),-1/(om*lam),-vel/3])
    em = s.Matrix([0,0,1/rt(P),rt(2)*lam**s.Rational(3,2)/rt(P),0])
    ep = s.Matrix([0,0,-vel*rt(2)*lam**s.Rational(3,2)/(3*rt(P)),
                   vel/(3*rt(P)),rt(P)/(om*lam)])
    E = s.Matrix.hstack(s.eye(5)[:,0],s.eye(5)[:,1],em,-ep,charge)
    mframe=s.diag(-1,1,-1,1,-1)
    simp=lambda a:a.applyfunc(s.simplify)
    assert simp(E.T*metric*E-mframe) == s.zeros(5)
    assert simp(h5*charge-vel*charge.diff(lam)) == s.zeros(5,1)
    induced=simp(mframe*E.T*metric*(h5*E-vel*E.diff(lam)))
    expected=s.zeros(5)
    bonds=[rt(6)/(2*rt(lam)),om*rt(P)/(2*lam**2),9*rt(lam)/(rt(2)*P)]
    for n,b in enumerate(bonds): expected[n,n+1]=expected[n+1,n]=b
    assert simp(induced-expected) == s.zeros(5)
    assert s.expand(expected[:4,:4].subs(lam,1).charpoly().as_expr() - (
        s.Symbol('lambda')**4-s.Rational(33,4)*s.Symbol('lambda')**2+s.Rational(27,4))) == 0

    # Exact actual anisotropy source and its charge constraint.
    hq=s.Matrix([
        [-5*om/(4*lam**3), rt(6)/(4*lam**s.Rational(3,2))],
        [-om/(4*lam**3), 0],
        [-om/(4*lam**s.Rational(3,2)), 0],
        [-om/(4*lam**s.Rational(3,2)), 0],
        [0, 2*om/lam**3],
    ])
    change=s.zeros(5)
    change[4,0]=change[0,1]=change[1,2]=1
    change[2,3]=change[2,4]=change[3,3]=1/rt(2)
    change[3,4]=-1/rt(2)
    hq_new=change.T*hq
    assert simp(hq_new.T*charge) == s.zeros(2,1)
    kap=(om/lam-vel)/rt(6*lam)
    source5=hq_new*s.Matrix([1,-1/kap])
    ell=simp(mframe*E.T*source5)
    ell_expected=s.Matrix([
        2*om/(kap*lam**3),
        -5*om/(4*lam**3)-rt(6)/(4*kap*lam**s.Rational(3,2)),
        bonds[1]/(2*lam),0,0,
    ])
    assert simp(ell-ell_expected) == s.zeros(5,1)
    ash, ash_dot=s.symbols('ash ash_dot',real=True)
    alpha=om/(2*lam**2)-3/(om/lam-vel)
    eobs=s.eye(4)[:,1]
    corrected=(-ash*ell[:4,0]+ash*(expected[:4,:4]-alpha*s.eye(4))*eobs/(2*lam)
               -(ash_dot/(2*lam)-ash*vel/(2*lam**2))*eobs)
    target=s.Matrix([
        ash*(bonds[0]/(2*lam)-2*om/(kap*lam**3)),
        ash*(om/lam**3+vel/(2*lam**2)+3/(om-vel*lam))-ash_dot/(2*lam),
        0,0,
    ])
    assert simp(corrected-target) == s.zeros(4,1)

    # A further shift leaves the observed second coordinate unchanged
    # and places the complete corrected forcing at the first endpoint.
    shift=-target[1]/bonds[0]
    jacobi=9/lam**4+s.Rational(3,2)/lam
    shift_dot=(vel*s.diff(shift,lam)+ash_dot*s.diff(shift,ash)
               +jacobi*ash*s.diff(shift,ash_dot))
    endpoint_force=s.simplify(target[0]-shift_dot-alpha*shift)
    barrier=vel/lam+2*om/lam**2
    force_expected=(9*rt(6)/(4*rt(lam)*(om-vel*lam))
                    *(ash_dot-barrier*ash))
    assert s.simplify(endpoint_force-force_expected) == 0
    assert s.simplify(vel*s.diff(barrier,lam)+barrier**2-jacobi
                      -s.Rational(3,2)/lam) == 0

    # No unproved homogeneous corner mode is silently discarded.
    indicial=simp((lam*(expected[:4,:4]-alpha*s.eye(4))/vel).applyfunc(
        lambda z:s.limit(z,lam,0,dir='+')))
    indicial_expected=s.Matrix([
        [s.Rational(1,2),0,0,0],
        [0,s.Rational(1,2),-s.Rational(1,2),0],
        [0,-s.Rational(1,2),s.Rational(1,2),0],
        [0,0,0,s.Rational(1,2)],
    ])
    assert indicial == indicial_expected
    assert indicial*s.Matrix([0,1,1,0]) == s.zeros(4,1)

    # Exact SO(2,2) factorization of the same four-state chain.
    b1,b2,b3=s.symbols('b1 b2 b3',real=True)
    vv=s.Matrix(s.symbols('v1 v2 v3 v4',real=True))
    chain=s.Matrix([[0,b1,0,0],[b1,0,b2,0],[0,b2,0,b3],[0,0,b3,0]])
    mat=lambda v:s.Matrix([[v[1]+v[2],v[0]+v[3]],
                           [v[0]-v[3],v[1]-v[2]]])
    left=s.Matrix([[b2,b1-b3],[b1-b3,-b2]])/2
    right=s.Matrix([[b2,b1+b3],[b1+b3,-b2]])/2
    assert simp(mat(chain*vv)-left*mat(vv)-mat(vv)*right) == s.zeros(2)
    print("Exact forward and dual angular overlaps hold; the dual one vanishes.")
    print("Regular local unequal-drift and complete Yukawa sources cancel exactly.")
    print("Actual breathing charge frame and full positive four-state Jacobi connection hold.")
    print("Actual charge constraint, corrected two-component source, and SL2 factorization hold.")
    print("Single-end forcing, strict Riccati barrier, and all four corner indicial modes hold.")
    print("The exponent-zero fast mode has the stated nonzero angular observation.")


if __name__ == "__main__":
    main()
