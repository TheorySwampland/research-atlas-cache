"""Exact external-shortening Gram certificate and GFF control.

Run: uv run --no-project python script/verify_external_null.py
Requires SymPy and the Python standard library. All checks are exact.
"""
import argparse
import json
from pathlib import Path

import sympy as sp


def exact(value):
    return sp.factor(sp.simplify(value))


def coefficient_check():
    Delta,S,j,n=sp.symbols('Delta S j n',real=True)
    coefficient=((Delta-S)*(Delta-S+1)-j*(j+1))/4
    normalized=Delta*(Delta+1)/4-j*(j+1)/4-S*Delta/2+S*(S-1)/4
    assert exact(coefficient-normalized)==0
    assert exact(coefficient.subs({S:1,j:2})-(Delta-3)*(Delta+2)/4)==0
    assert coefficient.subs({S:1,j:2,Delta:sp.Rational(7,2)})==sp.Rational(11,16)
    assert coefficient.subs({S:1,j:2,Delta:3})==0
    assert coefficient.subs({S:sp.Rational(3,2),j:2,Delta:sp.Rational(7,2)})==0
    assert exact(coefficient.subs(Delta,S+2*n+j)-n*(2*n+2*j+1)/2)==0
    # Direct scalar-coordinate check of the 1/4 slot Laplacian factor on
    # a spin-two solid harmonic at a nonzero point.
    y0,y1,y2=sp.symbols('y0 y1 y2',real=True)
    radius2=y0*y0+y1*y1+y2*y2
    harmonic=y2*y2-radius2/3
    amplitude=radius2**((Delta-2)/2)*harmonic
    unnormalized=2**(-S)*radius2**((Delta-S-2)/2)*harmonic
    lap=sum(sp.diff(unnormalized,y,2) for y in (y0,y1,y2))
    axis={y0:0,y1:0,y2:1}
    direct=sp.simplify(2**S*lap.subs(axis)/(4*amplitude.subs(axis)))
    assert exact(direct-coefficient.subs(j,2))==0
    return {'free_spin_two_factor':str(sp.factor(coefficient.subs({S:1,j:2}))),
            'free_absent_7/2_factor':'11/16',
            'free_stress_factor':'0',
            'GFF_3/4_and_free_odd_7/2_factor':'0',
            'slot_factor_direct_harmonic_check':'pass',
            'GFF_double_trace_factor':'n*(2*n+2*j+1)/2'}


def derivative_control(delta):
    r=sp.Rational(1,2)
    q=r*r
    chi=2*delta*(2*delta-1)
    axis=[sp.Matrix([1,0,0]),sp.Matrix([0,1,0]),sp.Matrix([0,0,1])]
    a=r*axis[2]; b=-a
    u,v=sp.symbols('u v',real=True)
    def W(x,y):
        return (1-2*x.dot(y)+x.dot(x)*y.dot(y))**(-delta)
    def lap_first(x,y):
        return exact(sum(sp.diff(W(x+u*direction,y),u,2).subs(u,0) for direction in axis))
    def lap_both(x,y):
        value=0
        for first in axis:
            for second in axis:
                kernel=W(x+u*first,y+v*second)
                value+=sp.diff(sp.diff(kernel,u,2).subs(u,0),v,2).subs(v,0)
        return exact(value)
    Wa,Wb=W(a,a),W(a,b)
    la,lb=lap_first(a,a),lap_first(a,b)
    laa,lab=lap_both(a,a),lap_both(a,b)
    for dot,denominator,direct in [(q,(1-q)**2,laa),(-q,(1+q)**2,lab)]:
        claimed=chi*(6+4*(2*delta-1)*dot+chi*q*q)*denominator**(-delta-2)
        assert exact(direct-claimed)==0
    assert exact(la-chi*q*(1-q)**(-2*delta-2))==0
    assert exact(lb-chi*q*(1+q)**(-2*delta-2))==0

    # Independently differentiate the flat two-point function for the
    # vacuum component. The separation is 2r=1 in this exact check.
    h0,h1,h2=sp.symbols('h0 h1 h2',real=True)
    flat=(h0*h0+h1*h1+h2*h2)**(-delta)
    flat_lap=sum(sp.diff(flat,x,2) for x in (h0,h1,h2))
    vacuum=exact(r*r*(2*r)**(2*delta)*flat_lap.subs({h0:0,h1:0,h2:2*r}))
    assert vacuum==delta*(2*delta-1)/2

    normfactor=(2*r)**(4*delta)
    pair_norm=exact(normfactor*(Wa*Wa+Wb*Wb))
    mixed=exact(r*r*normfactor*(la*Wa+lb*Wb))
    defect_norm=exact(r**4*normfactor*(laa*Wa+lb*lb))
    cross_defect=exact(r**4*normfactor*(la*la+lab*Wb))
    sym_norm=exact((defect_norm+cross_defect)/2)
    formula=(4*q)**(2*delta)*q*q*(
        chi*(6+4*(2*delta-1)*q+chi*q*q)/(1-q)**(4*delta+4)
        +chi*chi*q*q/(1+q)**(4*delta+4))
    assert exact(defect_norm-formula)==0
    result={'external_dimension':str(delta),'radius':'1/2','vacuum_component':str(vacuum),
            'pair_norm':str(pair_norm),'pair_defect_inner_product':str(mixed),
            'defect_norm':str(defect_norm),'defect_cross_inner_product':str(cross_defect),
            'symmetrized_defect_norm':str(sym_norm),'direct_fourth_derivative_check':'pass'}
    if delta==sp.Rational(1,2):
        assert vacuum==mixed==defect_norm==cross_defect==sym_norm==0
        assert pair_norm==sp.Rational(544,225)
        assert pair_norm>sp.Rational(1,4)
        c=sp.symbols('c',real=True)
        scalar_energy3=sp.integrate(32*c*c-8,(c,-1,1))/2
        naive_lower=sp.Rational(3,2)**2*scalar_energy3*q**3
        assert scalar_energy3==sp.Rational(8,3) and naive_lower==sp.Rational(3,32)
        result['incorrect_omitted_midpoint_norm_lower']=str(naive_lower)
        result['free_stress_mass_retained']='1/4'
        result['free_7/2_primary_mass_forced']='0 by zero defect Gram diagonal and c=11/16'
    elif delta==sp.Rational(3,4):
        assert vacuum==sp.Rational(3,16)
        assert pair_norm==sp.Rational(9728,3375)
        assert mixed==sp.Rational(53888,253125)
        assert defect_norm==sp.Rational(130963744,56953125)
        assert sym_norm==sp.Rational(67503392,56953125)
        atom_mass=sp.Rational(336,5)*q**sp.Rational(7,2)
        assert atom_mass==sp.Rational(21,40)
        determinant=[]
        for defect in (defect_norm,sym_norm):
            subtracted=sp.Matrix([[pair_norm-atom_mass,mixed],[mixed,defect]])
            assert subtracted[0,0]>0 and subtracted.det()>0
            determinant.append(str(exact(subtracted.det())))
        result['GFF_7/2_primary_mass_retained']=str(atom_mass)
        result['subtracted_Gram_determinant']=determinant
    return result


def mixed_scope_check():
    q=sp.Rational(1,4)
    s,t=4*q/(1-q)**2,4*q/(1+q)**2
    A=s+t;B=s*s+t*t+4*s*t
    even=sp.Matrix([[A,2*A],[2*A,4*A+B]])
    eps_mass=sp.Rational(1024,3)*q**4
    assert eps_mass==sp.Rational(4,3)
    retained=even-sp.diag(0,eps_mass)
    assert retained[0,0]>0 and retained.det()>0
    odd_mass=sp.Rational(256,5)*q**sp.Rational(7,2)
    assert odd_mass==sp.Rational(2,5)
    return {'epsilon_only_Delta4_primary_mass_retained':str(eps_mass),
            'free_odd_7/2_primary_mass_per_orientation':str(odd_mass),
            'scope':'free phi defect constrains phi-pair primary weight, not all epsilon-pair weight'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result={'status':'pass','arithmetic':'exact symbolic derivatives and rational arithmetic',
            'coefficient':coefficient_check(),
            'free':derivative_control(sp.Rational(1,2)),
            'GFF':derivative_control(sp.Rational(3,4)),
            'mixed_scope':mixed_scope_check()}
    rendered=json.dumps(result,indent=2)+'\n'
    if args.output:
        args.output.write_text(rendered)
    print(rendered,end='')


if __name__=='__main__':
    main()
