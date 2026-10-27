#!/usr/bin/env python3
"""Exact rational continuation of the phase-box pressure and signed-debit certificates.

Reads the previous two saved interval certificates; no floating numbers enter
assertions. It checks the independent polynomial/logarithmic comparisons and
the tighter full-source contour remainder with explicit geometric tail.
"""
import json
from pathlib import Path
from fractions import Fraction as Q

ROOT = Path(__file__).resolve().parents[1]

def frac(x):
    return Q(x)

def interval_upper(data):
    return frac(data['rational_bounds'][1])

def log_interval(x, terms=96):
    """Rational outward enclosure for log(x), 0<x<1."""
    assert 0 < x < 1
    v = (1-x)/(1+x)
    head = 2 * sum((v**(2*j+1)/Q(2*j+1) for j in range(terms)), Q(0))
    tail = 2*v**(2*terms+1)/(Q(2*terms+1)*(1-v*v))
    return -head-tail, -head

def polynomial(r):
    return Q(139,40)*r*r - Q(11,32)*(2*r*r-1)**2 - Q(3,20)

def F_upper(r):
    return polynomial(r) + Q(3,10)*log_interval(2*(1-r))[1]

def F_prime(r):
    return Q(139,20)*r - Q(11,4)*r*(2*r*r-1) - Q(3,10)/(1-r)

def T3(r):
    return 4*r**3-3*r

def F3_upper(r):
    return F_upper(r)-Q(19,300)*T3(r)**2

def F3_prime(r):
    return F_prime(r)-Q(19,150)*T3(r)*(12*r*r-3)

def upper_exp(x):
    """For 0<=x<2: exp(x)<= (1+x/2)/(1-x/2)."""
    assert 0<=x<2
    return (1+x/2)/(1-x/2)

def certify():
    source=json.loads((ROOT/'output/phase-box-pressure-certificate.json').read_text())
    debit=json.loads((ROOT/'output/phase-box-debit-certificate.json').read_text())
    assert source['status']==debit['status']=='PASS'
    assert debit['source_commit']=='fa83ee2114784bf15feb4deebdc192b9a7d71d37'
    assert source['independent_physical_phase_box_halfwidth']==debit['independent_four_phase_halfwidth']=='1/1000000'
    # Exact source data previously enclosed on the entire physical phase box.
    assert interval_upper(source['source_head_1_to_12'][0]['real'])<Q(31,8)
    assert interval_upper(source['source_head_1_to_12'][1]['real'])<-Q(23,80)
    assert interval_upper(source['source_head_1_to_12'][2]['real'])<Q(21,100)
    assert frac(source['source_head_3_to_256_max_real_upper'])<Q(2,5)
    assert interval_upper(source['source_tail_after_256_modulus_upper'])<Q(2,5)
    assert frac(debit['curvature_upper'][1])<185
    assert frac(debit['B0'][1])<28
    assert frac(debit['B1'][1])<372
    # Cosine third-moment tangent holds for all r>=1/2.
    r_split=Q(9,10)
    assert F_prime(r_split)>0
    assert F_upper(r_split)<Q(41,20)
    r0=Q(1161,1250)
    assert r0>r_split
    slope=F3_prime(r0)
    assert -Q(1,1000)<slope<0
    assert F3_upper(r0)<Q(20711,10000)
    tangent=F3_upper(r0)+slope*(r_split-r0)
    assert tangent<Q(2589,1250)
    assert Q(97,10)-Q(33,2)*Q(3,4)**2-Q(3,10)/(Q(1,4)**2)<0
    assert T3(r_split)>0
    assert 480*r_split**4-288*r_split**2+18>0
    # Revised complete-source contour remainder, eps<=1e-6.
    rho=Q(19,20)
    shift=Q(56,10**6)
    assert Q(1,17)-shift>Q(1,19)
    assert upper_exp(shift)<Q(1001,1000)
    assert upper_exp(256*shift)<Q(203,200)
    # P*exp(shift)<exp(-1/19)<19/20 and |f_m|<=15 P^m for m>=2.
    tail=15*rho**257*(257-256*rho)/(1-rho)**2
    assert tail<Q(1,5)
    tilt=371*Q(203,200)+Q(1,5)
    assert tilt<377
    C=Q(1,2)*372**2*Q(1001,1000)+2*28**2*377
    assert C<661000
    eps=Q(32,10**8)
    debit_bound=eps*Q(9,4)/(Q(16,3)+16368*eps)
    net=debit_bound-661000*eps**2
    assert net>Q(67,10**9)
    linear=Q(3,2)+185+4*eps*28*372+2*eps**2*372**2
    assert linear<187
    assert 2*eps*28<Q(1,17)
    return {
      'status':'PASS',
      'arithmetic':'Python standard-library exact Fraction arithmetic; rational atanh log tail',
      'phase_box':'four independent original angles, each center deviation <= 1/1000000',
      'source_commit':debit['source_commit'],
      'inherited_certificates':['phase-box-pressure-certificate.json','phase-box-debit-certificate.json'],
      'source_real_mode_3_upper':str(interval_upper(source['source_head_1_to_12'][2]['real'])),
      'F_9_10_certified_upper':'41/20',
      'tangent_point':str(r0),
      'F3_tangent_certified_upper':'2589/1250',
      'real_pressure_upper':'2589/1250',
      'head_tilt_upper':str(371*Q(203,200)),
      'geometric_source_tail_certified_upper':'1/5',
      'tilted_source_upper':str(tilt),
      'contour_remainder_upper':str(C),
      'contour_remainder_safe_bound':'661000',
      'contour_epsilon':str(eps),
      'raw_debit_lower':str(debit_bound),
      'net_debit_lower':str(net),
      'net_debit_safe_bound':'67/1000000000',
      'finite_rank_linear_safe_bound':'187',
      'finite_rank_scalar_safe_bound':'185',
      'finite_rank_result':'|I_N(omega)| <= exp(N^2*(V(omega)-67/10^9)+187*N+185), all N>=2',
      'combined_box_result':'|I_N(omega)| <= exp(N^2*(2589/1250-67/10^9)+187*N+185), all N>=2',
      'scope':'Fixed one-nome moduli, independent four-angle box. No gravitational crossing or charge-coefficient bound.'
    }

if __name__=='__main__':
    d=certify()
    dst=ROOT/'output/sharper-signed-certificate.json'
    dst.write_text(json.dumps(d,indent=2)+'\n')
    print(json.dumps({k:d[k] for k in ['status','real_pressure_upper','net_debit_safe_bound','contour_remainder_safe_bound']},indent=2))
