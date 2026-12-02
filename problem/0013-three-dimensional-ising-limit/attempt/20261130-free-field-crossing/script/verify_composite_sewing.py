"""Exact composite-GFF sewing and prepared-defect check.

Run with uv run --no-project python script/verify_composite_sewing.py.
Monotonicity, convergence and operator-domain proofs are in the note.
"""
import json
from math import factorial
import sympy as s
from verify_mixed_identity_pairing import trace_norm


def pairings(items):
    if not items:
        yield ()
        return
    a = items[0]
    for i in range(1, len(items)):
        b = items[i]
        for rest in pairings(items[1:i] + items[i+1:]):
            yield ((a, b),) + rest


def lap(f, variables):
    return sum(s.diff(f, x, 2) for x in variables)


def kernel(x, y, d):
    return (1-2*sum(a*b for a,b in zip(x,y))
            +sum(a*a for a in x)*sum(b*b for b in y))**(-d)


def mixed_norm(t, d):
    chi = 2*d*(2*d-1)
    g = (1-t)**(-2*d)
    f = chi*(6+4*(2*d-1)*t+chi*t*t)*(1-t)**(-2*d-4)
    h = chi*t*(1+t)**(-2*d-2)
    ell_sq = chi**2*(4*t)**(-2*d-2)
    return t*t*(4*t)**(3*d)*(g*g*f+2*g*h*h+2*g*ell_sq)


def main():
    count = 0
    a, g, h, hb, ell, ellb = s.symbols('a g h hb ell ellb')
    edge = {(0,3):a, (0,4):h, (0,5):h,
            (1,3):hb, (2,3):hb, (0,1):ell, (0,2):ell,
            (3,4):ellb, (3,5):ellb,
            (1,4):g, (1,5):g, (2,4):g, (2,5):g}
    wick = 0
    for pairing in pairings(tuple(range(6))):
        if (1,2) in pairing or (4,5) in pairing:
            continue
        wick += s.prod(edge[tuple(sorted(p))] for p in pairing)/2
    assert s.expand(wick-(a*g*g+2*g*h*hb+2*g*ell*ellb)) == 0
    count += 1

    # Independent Bargmann-Fock construction of the three-particle term.
    z0,z1 = s.symbols('z0 z1')
    f0,f1,g0,g1 = s.symbols('f0 f1 g0 g1', real=True)
    poly = s.Poly((f0*z0+f1*z1)*(g0*z0+g1*z1)**2/s.sqrt(2),z0,z1)
    norm = sum(c*c*factorial(p[0])*factorial(p[1]) for p,c in poly.terms())
    expected = (f0*f0+f1*f1)*(g0*g0+g1*g1)**2+2*(f0*g0+f1*g1)**2*(g0*g0+g1*g1)
    assert s.expand(norm-expected)==0
    count += 1

    # Differentiate the independent six-field Wick components.
    xx=s.symbols('x0:3'); yy=s.symbols('y0:3')
    d=s.symbols('d',positive=True)
    k=kernel(xx,yy,d)
    double_lap=lap(lap(k,xx),yy)
    single_lap=lap(k,xx)
    physical=(sum((xx[i]-yy[i])**2 for i in range(3)))**(-d)
    physical_lap=lap(physical,xx)
    samples=[]
    for dv in (s.Rational(1,2),s.Rational(3,4),s.Integer(1)):
        for rv in (s.Rational(1,3),s.Rational(1,2)):
            tv=rv*rv
            sub={d:dv,xx[0]:rv,xx[1]:0,xx[2]:0,
                 yy[0]:rv,yy[1]:0,yy[2]:0}
            opposite=dict(sub);opposite[yy[0]]=-rv
            direct=double_lap.subs(sub)
            crossed=single_lap.subs(opposite)
            internal=physical_lap.subs(opposite)
            gg=(1-tv)**(-2*dv)
            independent=tv**2*(4*tv)**(3*dv)*(gg*gg*direct+2*gg*crossed**2+2*gg*internal**2)
            assert s.simplify(independent-mixed_norm(tv,dv))==0
            count+=1
            samples.append({'delta':str(dv),'r':str(rv),'norm':str(s.simplify(independent))})

    eps=s.symbols('eps',positive=True)
    t=s.symbols('t',positive=True)
    leading=s.simplify(s.diff(mixed_norm(t,d),d).subs(d,s.Rational(1,2)))
    assert s.simplify(leading-96*t**s.Rational(7,2)/(1-t)**7)==0
    count+=1
    assert s.simplify(mixed_norm(t,s.Rational(1,2)))==0
    count+=1

    # Differentiate the finite trace kernel at the free bound.
    trace_leading = {}
    for level in range(2, 11):
        coefficient = (s.rf(2*d, level)/s.factorial(level)
                       -s.rf(d, level)/s.rf(s.Rational(1,2), level))
        expected = 3*s.harmonic(level)-2*s.harmonic(2*level)
        assert s.simplify(s.diff(coefficient,d).subs(d,s.Rational(1,2))
                          -expected)==0
        assert expected>0
        trace_leading[str(level)] = str(expected)
        count+=1

    # Independent radial Laplacian recurrence for the local contraction.
    distance=s.symbols('distance',positive=True)
    contraction=distance**(-2*d)
    contraction_leading={}
    for k in range(1, 7):
        contraction=s.simplify(s.diff(contraction,distance,2)
                               +2*s.diff(contraction,distance)/distance)
        proposed=4**k*s.rf(d,k)*s.rf(d-s.Rational(1,2),k)*distance**(-2*d-2*k)
        assert s.simplify(contraction-proposed)==0
        count+=1
        ratio=s.simplify(contraction**2/trace_norm(d,0,k))
        expected=(s.rf(d,k)*s.rf(d-s.Rational(1,2),k)
                  /(s.factorial(k)*s.rf(s.Rational(3,2),k))
                  *distance**(-4*d-4*k))
        assert s.simplify(ratio-expected)==0
        count+=1
        leading_ratio=s.simplify(s.limit(
            ratio.subs(d,s.Rational(1,2)+eps)/eps,eps,0,dir='+'))
        assert s.simplify(leading_ratio
                         -distance**(-2-4*k)/(k*(2*k+1)))==0
        contraction_leading[str(k)]=str(leading_ratio)
        count+=1

    # The finite Riesz Gram has only two nonzero correction eigenvalues.
    rho=s.Rational(1,2);dv=s.Rational(3,4);cutoff=5
    coefficients=[s.simplify(s.rf(2*dv,n)/s.factorial(n)
                  -s.rf(dv,n)/s.rf(s.Rational(1,2),n))
                  for n in range(2,cutoff+1)]
    gv=s.Matrix([s.sqrt(v)*rho**n
                 for n,v in zip(range(2,cutoff+1),coefficients)])
    hv=s.Matrix([rho**(-2*dv)*s.sqrt(v)*rho**(-n)
                 for n,v in zip(range(2,cutoff+1),coefficients)])
    aa=(gv.T*gv)[0];bb=(hv.T*hv)[0];cc=(gv.T*hv)[0]
    assert s.simplify(cc-rho**(-2*dv)*sum(coefficients))==0
    rank_two=gv*gv.T+hv*hv.T
    z=s.symbols('z')
    assert s.simplify(rank_two.charpoly(z).as_expr()
        -z**(cutoff-3)*(z*z-(aa+bb)*z+aa*bb-cc*cc))==0
    assert rank_two.rank()==2
    count+=3

    # The primary coefficient retains the lowest odd spin-two state.
    primary=lambda energy,spin: ((energy-3*d)*(energy-3*d+1)-spin*(spin+1))/4
    assert s.simplify(primary(d,0)-2*d*(2*d-1)/4)==0
    assert s.simplify(primary(3*d+2,2))==0
    gamma=s.symbols('gamma',positive=True)
    assert s.simplify(primary(3*d+2+gamma,2)-gamma*(gamma+5)/4)==0
    count+=3

    # Uniform outer cap: each displayed factor of N_i/eps is increasing.
    chi=2*d*(2*d-1);tv=s.Rational(1,2)
    first=tv**2*(4*tv)**(3*d)*chi*(6+4*(2*d-1)*tv+chi*tv**2)*(1-tv)**(-6*d-4)
    second=tv**2*(4*tv)**(3*d)*2*chi**2*tv**2*(1-tv)**(-2*d)*(1+tv)**(-4*d-4)
    third=tv**2*(4*tv)**(3*d)*2*chi**2*(4*tv)**(-2*d-2)*(1-tv)**(-2*d)
    factored=[d*(d*d+s.Rational(7,2)*d+4)*2**(9*d+4),
              s.Rational(32,81)*d*d*(d-s.Rational(1,2))*(s.Rational(512,81))**d,
              2*d*d*(d-s.Rational(1,2))*2**(3*d)]
    endpoints=[]
    for value,fac in zip([first,second,third],factored):
        assert s.simplify(value-(d-s.Rational(1,2))*fac)==0
        endpoints.append(s.simplify(fac.subs(d,1)))
        count+=1
    assert endpoints==[s.Integer(69632),s.Rational(8192,6561),s.Integer(8)]
    count+=1
    cap=sum(endpoints)
    assert cap<s.Integer(69642)
    count+=1
    rational_tail=s.Integer(69642)*s.Rational(7,20)**32
    assert rational_tail<s.Rational(18,10**11)
    assert 2*(3-2*s.sqrt(2))<s.Rational(7,20)
    count+=2

    print(json.dumps({'status':'pass','checks':count,
        'scope':'Exact generalized-free composite epsilon=:sigma^2:/sqrt(2); selected mixed Laplacian vector, not a bounded full local product map.',
        'six_field_wick':str(s.expand(wick)),
        'leading_defect_norm':str(leading),
        'outer_cap_per_eps':str(cap),
        'rational_tail_L32_per_eps':str(rational_tail),
        'finite_trace_leading_coefficient':trace_leading,
        'local_contraction_ratio_leading':contraction_leading,
        'finite_Riesz_correction_rank':2,
        'samples':samples},indent=2))


if __name__=='__main__':
    main()
