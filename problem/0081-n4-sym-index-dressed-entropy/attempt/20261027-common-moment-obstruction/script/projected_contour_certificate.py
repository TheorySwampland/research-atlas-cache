#!/usr/bin/env python3
"""Exact first-harmonic contour certificate for the complete N=4 SYM source.

The original physical source, its infinite tail, and each finite dual polynomial
are re-enclosed. Proof comparisons use integers, Fraction and outward intervals;
no optimizer or floating-point result is a proof input.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse
import hashlib
import json
import time
import interval_source as physical_interval
import fiber_dual_certificate as dual_module
from interval_source import I, exp_exact, source
from fiber_dual_certificate import (
    ceilq, sqrt_up, source_bound, positive_dual, jackson_witness,
)

ROOT = Path(__file__).resolve().parents[1]
ETA = F(1, 125)
CAP = F(2053, 1000)
TILT = F(549)
EXPFAC = F(63, 62)
PANEL_COUNT = 1000
DEPENDENCY_BLOB = {
    'interval_source.py': '7be943f4efc8f73c3e5f65f1ded611ee917719e3',
    'fiber_dual_certificate.py': 'c32b019652cc57d77b745c0b06eb6ba0fcd417bd',
    'fiber-dual-data.json': '1b06b4c0176f1c624aac960bcfc9719e939bb718',
}


def git_blob(path):
    data = path.read_bytes()
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()


def p_add(a, b):
    out = [I(0) for _ in range(max(len(a), len(b)))]
    for j, x in enumerate(a):
        out[j] = out[j]+x
    for j, x in enumerate(b):
        out[j] = out[j]+x
    return out


def p_mul(a, b):
    out = [I(0) for _ in range(len(a)+len(b)-1)]
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            out[j+k] = out[j+k]+x*y
    return out


def p_eval(a, x):
    out = I(0)
    for v in a[::-1]:
        out = out*x+v
    return out


def bernstein(a, lo, hi):
    """Exact power-to-Bernstein enclosure of a polynomial on [lo,hi]."""
    degree = len(a)-1
    shifted = [
        sum((a[k]*comb(k,j)*lo**(k-j)
             for k in range(j,degree+1)), I(0))*(hi-lo)**j
        for j in range(degree+1)
    ]
    return [
        sum((shifted[k]*F(comb(j,k),comb(degree,k))
             for k in range(j+1)), I(0))
        for j in range(degree+1)
    ]


def complete_source_bound(f, P):
    """All omitted modes use |f_m| <= 15 P^m, m>=2."""
    ev = exp_exact(2*ETA).re
    assert ev.upper() < EXPFAC
    assert 2*ETA < F(1,17)
    q = P*ev
    assert q.upper() < 1
    head = sum((m*sqrt_up((f[m].re.square()+f[m].im.square()).upper())
                *ev**m for m in range(1,257)), I(0))
    tail = 15*q**257*(257-256*q)/(1-q)**2
    assert (head+tail).upper() < TILT
    tail0 = 15*P**257/(1-P)
    dplus = sum((max(f[m].re.upper(),F(0)) for m in range(1,257)),F(0))+tail0.upper()
    scalar = -sum((f[m].re.lower()/m for m in range(1,257)),F(0))+(tail0/257).upper()
    assert dplus < 10
    assert scalar < 0
    return {
        'tilted_head_upper': str(ceilq(head.upper(),10**9)),
        'tilted_tail_upper': str(ceilq(tail.upper(),10**9)),
        'tilted_sum_upper': str(ceilq((head+tail).upper(),10**9)),
        'tilted_safe_upper': str(TILT),
        'positive_real_source_sum_upper': str(ceilq(dplus,10**9)),
        'positive_real_source_sum_safe_upper': '10',
        'SU_log_prefactor_upper': str(ceilq(scalar,10**9)),
        'SU_prefactor_safe_upper': '1',
    }


def dual_polynomial(t, g, d, diff, b1):
    """Return Q_i(r)=CAP*(1-3 eta r)-N_i(r), a degree-five polynomial.

    The proof gives Phi_eta(rho)<=N_i(r)/(1-3 eta r) for each feasible
    dual and every physical measure with |z1|=r. Positivity of Q_i on a
    panel is consequently a complete-measure upper certificate there.
    """
    u = t['u']
    degree = len(u)-2
    k = ETA*ETA*TILT/2
    h = ETA*ETA*EXPFAC/4
    Dconst = sum((diff[m]*u[m]*u[m+1] for m in range(2,degree)),I(0))
    Dslope = b1+diff[1]*u[2]
    # Base polynomial U_i + eta*r*D0 + k*r^2*(1-u2) + h*(r^2+r^4).
    base = [
        I(-t['intercept']),
        -t['slope']+ETA*Dconst,
        g+ETA*Dslope+k*(1-u[2])+h,
        I(0), I(h),
    ]
    # The m=2 linear coefficient is a1*r+a2*r^2.
    a1 = ETA*diff[2]*u[3]
    a2 = ETA*diff[1]-k
    rest = I(0)
    for m in range(3,degree+2):
        following = u[m+1] if m+1 < len(u) else F(0)
        ell = diff[m-1]*u[m-1]+diff[m]*following
        rest = rest+ell.square()/d[m]
    norm = [I(0), I(0),
            a1.square()/d[2]+ETA*ETA*rest,
            2*a1*a2/d[2], a2.square()/d[2]]
    minus = [I(CAP)-base[0]]+[-v for v in base[1:]]
    return p_add(p_mul(minus,[I(1),I(-3*ETA)]),[-v/4 for v in norm])


def panel_certificate(polynomial):
    chosen = []
    minimum = None
    degree = len(polynomial[0])-1
    assert degree == 5 and all(len(p)==degree+1 for p in polynomial)
    for j in range(PANEL_COUNT):
        lo,hi = F(j,PANEL_COUNT),F(j+1,PANEL_COUNT)
        mid = (lo+hi)/2
        # Selection only; the continuum Bernstein check proves the result.
        order = sorted(range(len(polynomial)),
                       key=lambda k:p_eval(polynomial[k],mid).lower(),reverse=True)
        for k in order:
            values = bernstein(polynomial[k],lo,hi)
            margin = min(v.lower() for v in values)
            if margin > 0:
                chosen.append(k)
                minimum = margin if minimum is None else min(minimum,margin)
                break
        else:
            raise AssertionError(f'No valid dual on first-moment panel {j}')
    assert len(chosen)==PANEL_COUNT and minimum>0
    run=[]
    for j,k in enumerate(chosen):
        if run and run[-1]['dual_index']==k:
            run[-1]['last_panel']=j
        else:
            run.append({'first_panel':j,'last_panel':j,'dual_index':k})
    floor=F((minimum*10**12).__floor__(),10**12)
    assert floor>0
    return {
        'panel_count': PANEL_COUNT,
        'covered_first_moment_interval': ['0','1'],
        'polynomial_degree': degree,
        'positive_Bernstein_coefficient_count': (degree+1)*PANEL_COUNT,
        'smallest_Bernstein_coefficient_safe_lower': str(floor),
        'selected_dual_run': run,
    }


def certify():
    dependency={name:git_blob(ROOT/'script'/name) for name in DEPENDENCY_BLOB}
    assert dependency==DEPENDENCY_BLOB
    data=json.loads((ROOT/'script/fiber-dual-data.json').read_text())
    f,P=source(257,F(1,10**6))
    g,d,diff,row,tailrow=source_bound(f,P)
    source_info=complete_source_bound(f,P)
    support,slack=positive_dual(data,d)
    support=[{'intercept':F(0),'slope':F(0),'u':[F(0)]*50}]+support
    polynomial=[dual_polynomial(t,g,d,diff,f[1].im) for t in support]
    panels=panel_certificate(polynomial)
    witness=jackson_witness(data['witness'],f)
    delta=F(21,2500)
    assert F(witness['energy_safe_lower'])-CAP>delta
    linear=F(3,2)+10+386*ETA+ETA*ETA*(F(3,2)*TILT+F(3,4)*EXPFAC+2)
    assert linear<15
    return {
        'status':'PASS',
        'arithmetic':'exact integer/Fraction and outward 120-bit interval arithmetic',
        'source_commit':'fa83ee2114784bf15feb4deebdc192b9a7d71d37',
        'previous_attempt_commit':'29c46c1fee123aade799faf28af8778f3f232bc3',
        'dependency_git_blob':dependency,
        'physical_phase_box_halfwidth':'1/1000000',
        'contour':'theta_j + i*eta*Im(exp(i*theta_j)*conj(z1))',
        'eta':str(ETA),
        'complete_source':source_info,
        'Jacobi_quadratic_safe_upper':'3',
        'dual_count':len(support),
        'maximum_continuum_positivity_repair':str(max(slack)),
        'continuum_panel':panels,
        'signed_pressure_safe_upper':str(CAP),
        'real_pressure_witness_safe_lower':witness['energy_safe_lower'],
        'relative_to_real_pressure_decrement':str(delta),
        'finite_rank_linear_bound':str(linear),
        'finite_rank_linear_safe_bound':'15',
        'finite_rank_result':'|I_N(omega)| <= exp((2053/1000)*N^2+15*N), N>=2',
        'relative_finite_rank_result':'|I_N(omega)| <= exp(N^2*(V(omega)-21/2500)+15*N), N>=2',
        'scope':'Same closed four-independent-phase box and full SU index. No global phase or coefficient-window result.',
    }


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=ROOT/'output/projected-contour-certificate.json')
    args=parser.parse_args();start=time.monotonic()
    result=certify()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['status','eta','signed_pressure_safe_upper',
                     'relative_to_real_pressure_decrement','finite_rank_linear_safe_bound']},indent=2))
    print('Execution time (informational):',time.monotonic()-start)
