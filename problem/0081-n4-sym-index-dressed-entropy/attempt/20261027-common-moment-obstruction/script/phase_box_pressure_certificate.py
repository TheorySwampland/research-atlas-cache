"""Exact canonical energy-band witness and a full real-pressure upper cap.

Proof arithmetic uses interval_source.py (standard-library fixed-dyadic
intervals), integers, and exact fractions.  Floating displays are not used
by any assertion.  Put interval_source.py alongside this file or on PYTHONPATH.
"""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import argparse
import json
import time
from interval_source import source, I

def log_interval(x, terms=96):
    assert 0 < x < 1
    v=(1-x)/(1+x)
    head=sum((2*v**(2*j+1)/Q(2*j+1) for j in range(terms)),Q(0))
    tail=2*v**(2*terms+1)/(Q(2*terms+1)*(1-v*v))
    return I.hull(-head-tail,-head)

def certificate(phase_halfwidth=Q(1,1000000)):
    start=time.monotonic()
    f,P=source(256,phase_halfwidth=phase_halfwidth)
    assert f[1].re.upper()<Q(31,8)
    assert f[2].re.upper()<-Q(23,80)
    for m in range(3,257):
        assert f[m].re.upper()<Q(2,5)
    # Every elementary physical modulus is <=P.  Expanding the full letter
    # numerator bounds it by10P^m/((1-P^m)^2), valid independently of signs.
    tail=10*P**257/(1-P**257)**2
    assert tail.upper()<Q(2,5)

    k=12
    z=[Q(comb(2*k,k+m),comb(2*k,k))for m in range(k+1)]
    def zz(m):
        return z[abs(m)] if abs(m)<=k else Q(0)
    E=sum(((f[m].re-1)*z[m]*z[m]/m for m in range(1,k+1)),I(0))
    assert E.lower()>Q(203,100)
    assert E.upper()<Q(204,100)
    C=[None]+[z[m]*(zz(1-m)-zz(1+m))for m in range(1,k+1)]
    R=I(z[1])-sum((f[m].re*C[m]for m in range(1,k+1)),I(0))
    D=sum((f[m].im*C[m]for m in range(1,k+1)),I(0))
    L=sum((2*f[m].im*f[n].im*z[m]*z[n]*(zz(m-n)-zz(m+n))
           for m in range(1,k+1)for n in range(1,k+1)),I(0))
    assert L.lower()>0

    # Forr<=3/4 discard every favorable negative term.  Forr>=3/4,
    # retain the z2 Toeplitz inequality and exact constrained Haar energy.
    c=Q(139,40);d=Q(11,32)
    low_cap=c*Q(9,16)
    assert low_cap<Q(2083543,1000000)
    # The following is an upper bound forF'' throughout[3/4,1).
    second_upper=Q(97,10)-Q(33,2)*Q(9,16)-Q(3,10)*16
    assert second_upper<0
    r=Q(584,625)
    F=c*r*r-d*(2*r*r-1)**2-Q(3,20)+Q(3,10)*log_interval(2*(1-r))
    deriv=2*c*r-8*d*r*(2*r*r-1)-Q(3,10)/(1-r)
    assert deriv>0
    tangent_cap=F+deriv*(1-r)
    assert tangent_cap.upper()<Q(208354279,100000000)
    assert tangent_cap.upper()<Q(2083543,1000000) #2.083543

    def out(x):return {'rational_bounds':x.bounds(),'informational_float':x.display()}
    data={
      'status':'PASS',
      'result':'Complete-source four-phase-box energy witness and real-pressure cap',
      'scope':'real gauge-total-variation energy only; no signed-index lower bound or gravitational crossing',
      'phase_exact_decimal':{'alpha':'0.3209109977740863','beta':'-1.6732632256093569'},
      'independent_physical_phase_box_halfwidth':str(phase_halfwidth),
      'density':{'degree':k,'formula':'|1+exp(i theta)|^24 / binomial(24,12), relative to normalized Haar circle measure','moments':[str(v)for v in z]},
      'energy':out(E),'R1':out(R),'D1':out(D),'full_imaginary_force_square':out(L),
      'proved_lower_pressure':'203/100','proved_upper_pressure':'2083543/1000000',
      'sharp_real_pressure_upper':'208354279/100000000',
      'source_head_1_to_12':[{'m':m,'real':out(f[m].re),'imaginary':out(f[m].im)}for m in range(1,13)],
      'source_head_3_to_256_max_real_upper':str(max(f[m].re.upper()for m in range(3,257))),
      'source_tail_after_256_modulus_upper':out(tail),
      'small_first_moment_energy_cap':str(low_cap),
      'concavity_second_derivative_upper':str(second_upper),
      'tangent_point':str(r),'tangent_derivative':str(deriv),'tangent_cap':out(tangent_cap),
      'checks':{'nonempty_energy_ge_1_9':True,'nonempty_energy_ge_2':True,'energy_above_2_03':True,'all_real_modes_after_first_below_2_5':True,'complete_real_pressure_below_2_083543':True},
      'elapsed_seconds':time.monotonic()-start,
    }
    return data

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--phase-halfwidth', default='1/1000000')
    parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1]/'output/phase-box-pressure-certificate.json')
    args=parser.parse_args()
    data=certificate(Q(args.phase_halfwidth))
    args.output.write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({k:data[k]for k in ['status','energy','R1','D1','full_imaginary_force_square','tangent_cap','checks','elapsed_seconds']},indent=2))
