"""Full-source energy-weighted Schur and cancellation certificate.

Proof arithmetic uses exact integer/fraction outward intervals.  The 39
positive Schur weights are fixed exact decimal inputs, not optimized at run
time.  Every mode after the retained block is covered analytically.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json
from interval_source import I, source, exp_exact

SCHUR_DECIMAL = [
    '4.335','7.397','5.543','4.660','5.066','5.229','5.353','5.537',
    '5.664','5.676','5.524','5.147','4.680','7.604','20.883','42.383',
    '54.700','46.512','24.669','8.215','10.389','14.770','17.844',
    '18.550','17.271','15.024','12.654','10.565','8.834','7.425',
    '6.562','7.167','9.031','11.319','13.228','13.773','12.583',
    '10.249','7.654']

def certify(phase_halfwidth=F(1,1000000)):
    M=256
    f,P=source(M+1,phase_halfwidth=phase_halfwidth)
    # A monotone all-phase letter bound already proves the tail for m>=2:
    # X=P^17 and Q=P^50.  Divide the explicit numerator bound by P^m
    # and evaluate every monotone term at m=2.
    ratio2=(1+3*P**32+3*P**66+P**98+2*P**100)/((1-P**2)*(1-P**100))
    assert ratio2.upper()<15
    # Certify |f_m|<=15P^m for the whole phase box, including m=1.
    # For the tail, the explicit numerator bound gives
    # |f_m|<=10P^m/(1-P^m)^2 because X,Q,PQ<=P.
    for m in range(1,M+2):
        assert (f[m].re.square()+f[m].im.square()).upper() < (225*P**(2*m)).lower()
    assert (10/(1-P**(M+1))**2).upper()<15
    A=f[1].re;b=f[1].im;g=A-1
    assert (A.absolute()+b.absolute()).upper()<8
    assert (15*P).lower()>8
    kappa=[None]+[A*f[m].im-b*f[m].re for m in range(1,M+2)]
    d=[None]+[(1-f[m].re)/m for m in range(1,M+2)]
    weights={m:F(v) for m,v in enumerate(SCHUR_DECIMAL,2)}
    h=lambda m:weights.get(m,F(8))
    assert all(d[m].lower()>0 for m in range(2,M+2))
    row=[]
    for m in range(2,M+1):
        left=I(0) if m==2 else (kappa[m]-kappa[m-1]).absolute()*h(m-1)
        right=(kappa[m+1]-kappa[m]).absolute()*h(m+1)
        r=(left+right)/(2*d[m]*h(m))
        assert r.upper()<12
        row.append(r)
    # For m>=M+1 all weights are eight.  The proved complete physical
    # bound |f_m|<=15 P^m gives this uniform weighted-row majorant.
    n=M+1;K0=A.absolute()+b.absolute()
    tail_row=15*K0*n*(P**(n-1))*(1+P)**2/(2*(1-15*P**n))
    assert 15*(P**n).upper()<1
    assert P.upper()<F(n,n+1)  # m P^(m-1) decreases for all m>=n.
    assert tail_row.upper()<12
    tail0=15*P**(M+1)/(1-P)
    tail1=15*P**(M+1)*((M+1)-M*P)/(1-P)**2
    curvature=sum((m*f[m].re.absolute() for m in range(1,M+1)),I(0))+tail1
    B0=2*(sum((f[m].im.absolute() for m in range(1,M+1)),I(0))+tail0)
    B1=2*(sum((m*f[m].im.absolute() for m in range(1,M+1)),I(0))+tail1)
    assert curvature.upper()<185
    assert B0.upper()<30 and B1.upper()<400
    assert A.upper()<4 and (b.square()).upper()<11 and g.upper()<3
    assert b.upper()<0 and kappa[2].upper()<0
    # The scalar cubic upper bound increases on r in [0,1].
    assert (b-kappa[2]).lower()>0
    assert (24*g+6*kappa[2]).lower()>0
    bands=[]
    for threshold,force_floor in [(F(19,10),F(1,3)),(F(2),F(3,2))]:
        actual_floor=-b-kappa[2]-12*(g-threshold)
        assert actual_floor.lower()>force_floor
        # Clean rational formula: delta >= eps*d² /
        # [16(1-a/3)+16368 eps], using H<=186, b1²<11, A1²<16.
        for eps in [F(1,10_000),F(1,100_000_000)]:
            debit=eps*force_floor**2/(16*(1-threshold/3)+16368*eps)
            bands.append({'threshold':str(threshold),'force_floor':str(force_floor),
                'certified_actual_force_floor':actual_floor.bounds(),
                'epsilon':str(eps),'debit_lower':str(debit),
                'debit_display':float(debit)})
    # Optional full contour remainder comparison for epsilon <=10^-6.
    # B0<30, B1<400; P*exp(2 eps B0)<19/20 and sinh(eps B0)/(eps B0)<sqrt(2).
    ep=F(1,1_000_000)
    ev=exp_exact(60*ep).re
    assert (P*ev).upper()<F(19,20)
    assert ev.upper()<2
    remainder_cap=F(160_000)+F(2)*30**2*5700
    assert remainder_cap <11_000_000
    epsilon=F(1,100_000_000)
    debit=epsilon*F(9,4)/(F(16,3)+16368*epsilon)
    net=debit-11_000_000*epsilon**2
    assert debit>F(4,10**9)
    assert net>F(2,10**9)
    finite_rank_K=F(3,2)+185+4*epsilon*30*400+2*epsilon**2*400**2
    assert finite_rank_K<187
    result={
        'status':'PASS','arithmetic':'120-bit outward dyadic intervals; integer and Fraction operations only',
        'phase_alpha':'0.3209109977740863','phase_beta':'-1.6732632256093569',
        'independent_four_phase_halfwidth':str(phase_halfwidth),
        'source_commit':'fa83ee2114784bf15feb4deebdc192b9a7d71d37',
        'complete_source_majorant':'m>=2 by monotone balanced-letter ratio at m=2; m=1 by |A1|+|b1|<8<15P',
        'source_ratio_at_two':ratio2.bounds(),
        'retained_row':M-1,'schur_bound':'12','schur_weight_degree_2_through_40':SCHUR_DECIMAL,
        'remaining_schur_weight':'8',
        'A1':A.bounds(),'b1':b.bounds(),'kappa2':kappa[2].bounds(),
        'maximum_finite_row_upper':str(max(r.upper() for r in row)),
        'maximum_finite_row_display':float(max(r.upper() for r in row)),
        'infinite_row_upper':tail_row.bounds(),'curvature_upper':curvature.bounds(),
        'B0':B0.bounds(),'B1':B1.bounds(),'band':bands,
        'contour_remainder_cap':'11000000','contour_epsilon':'1/100000000',
        'net_signed_pressure_debit_lower':str(net),
        'net_debit_display':float(net),
        'net_simple_debit':'1/500000000',
        'finite_rank_linear_constant':'187','finite_rank_SU_prefactor_log_bound':'185',
        'scope':'Independent four-phase box; E>=2 band, together with separate V>2.03 witness. No gravitational-pressure crossing.'}
    return result

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1]/'output/phase-box-debit-certificate.json');ap.add_argument('--phase-halfwidth',default='1/1000000');args=ap.parse_args()
    result=certify(F(args.phase_halfwidth));Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['status','maximum_finite_row_display','net_debit_display','net_simple_debit']},indent=2))
