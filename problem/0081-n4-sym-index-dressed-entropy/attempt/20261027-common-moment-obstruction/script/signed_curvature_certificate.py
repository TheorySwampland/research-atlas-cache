#!/usr/bin/env python3
"""Complete-source signed-curvature contour certificate.

All proof comparisons use Fraction or outward dyadic arithmetic. Candidate
selection is not a proof: every selected polynomial is checked continuously.
"""
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path
import argparse, hashlib, json, time
from interval_source import I, C, SCALE, source, exp_exact

ROOT=Path(__file__).resolve().parents[1]
ETA=F(17,1000)
WIDTH=F(1,10000)
CAP=F(409,200)
HESSIAN=F(36)
PANEL_COUNT=1000
CUT=1024


def ceilq(x, scale=10**12):
    return F(-((-x.numerator*scale)//x.denominator),scale)


def sqrt_up(x,scale=10**12):
    if x<0: raise ValueError('negative radicand')
    if not x: return F(0)
    return F(isqrt(x.numerator*scale*scale//x.denominator)+1,scale)


def blob(path):
    b=path.read_bytes()
    return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()


def atan_bounds(x,terms=96):
    s=sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(terms)),F(0))
    t=(-1)**terms*x**(2*terms+1)/F(2*terms+1)
    return min(s,s+t),max(s,s+t)


def positive_dual(data,d):
    scale=data['coefficient_scale'];degree=data['degree'];J=data['angle_subdivision']
    assert scale==10**9 and degree==48 and J==4096
    rows=data['dual']
    assert all(len(row)==degree+1 and all(type(v) is int for v in row) for row in rows)
    cf=[[-row[0],-row[1]]+[2*v for v in row[2:]] for row in rows]
    a,b=atan_bounds(F(1,5)),atan_bounds(F(1,239))
    pl,ph=16*a[0]-4*b[1],16*a[1]-4*b[0]
    mid=(pl+ph)/(2*J);rad=(ph-pl)/(2*J)
    st=exp_exact(0,mid);st=C(st.re+I.hull(-rad,rad),st.im+I.hull(-rad,rad))
    z=C(1);minimum=[None]*len(rows)
    for j in range(J+1):
        p=C(1);lo=[SCALE];hi=[SCALE]
        for m in range(1,degree+1):
            p=p*z;lo.append(p.re.lo);hi.append(p.re.hi)
        for k,coeff in enumerate(cf):
            v=sum(c*(l if c>=0 else h) for c,l,h in zip(coeff,lo,hi))
            minimum[k]=v if minimum[k] is None else min(minimum[k],v)
        z=z*st
    out=[];repair=[]
    for row,coeff,mn in zip(rows,cf,minimum):
        B2=F(sum(m*m*abs(c) for m,c in enumerate(coeff)),scale)
        allowance=B2*(ph/J)**2/8;grid=F(mn,SCALE*scale)
        correction=max(F(0),ceilq(allowance-grid,scale))+F(2,scale)
        assert grid+correction-allowance>0
        aa,bb=F(row[0],scale)-correction,F(row[1],scale)
        ss=[F(v,scale) for v in row[2:]]
        cost=ceilq(sum((v*v/d[m] for m,v in enumerate(ss,2)),F(0)))
        u=[F(0),F(0)]+[v/d[m] for m,v in enumerate(ss,2)]+[F(0)]*3
        out.append({'intercept':aa-cost,'slope':bb,'u':u})
        repair.append(correction)
    return out,repair


def tail0(q,n):
    return q**n/(1-q)


def tail1(q,n):
    return q**n*(n-(n-1)*q)/(1-q)**2


def tail2(q,n):
    return q**n*(n*n+(-2*n*n+2*n+1)*q+(n-1)**2*q*q)/(1-q)**3


def complete_adams_source():
    # The unchanged historical primitive is used on its original short head.
    # Direct binary powers avoid long recurrences amplifying rectangle widths.
    f,P=source(258,WIDTH)
    p=exp_exact(-F(1,17),F('0.3209109977740863'))
    x=exp_exact(-1,F('-1.6732632256093569'))
    q=x**3/p
    def phase(w):return C(I.hull(1-w*w/2,1),I.hull(-w,w))
    for m in range(259,CUT+1):
        pm=(p**m)*phase(m*WIDTH)
        qm=(q**m)*phase(4*m*WIDTH)
        xm=[(x**m)*phase(m*WIDTH) for _ in range(3)]
        numerator=sum(xm,C(0))-xm[0]*xm[1]-xm[0]*xm[2]-xm[1]*xm[2]-pm-qm+2*pm*qm
        f.append(numerator/((1-pm)*(1-qm)))
    return f,P


def all_source(f,P):
    ratio=(1+3*P**32+3*P**66+P**98+2*P**100)/((1-P**2)*(1-P**100))
    assert ratio.upper()<15
    d=[F(0),F(0)]
    for m in range(2,257):
        low=(1-f[m].re).lower()/m
        dm=F((low*10**12).__floor__(),10**12)
        assert 0<dm<=low
        d.append(dm)
    gamma=F(99999,100000)
    assert 15*(P**257).upper()<1-gamma
    g=ceilq(f[1].re.upper()-1,10**8)
    a=[I(0)]+[m*f[m].re for m in range(1,len(f))]
    delta=[I(0)]+[f[m+1].im-f[m].im for m in range(1,258)]
    diagonal=[I(0),I(0)]+[2*a[n]-a[n-1]-a[n+1] for n in range(2,257)]
    edge=[I(0),I(0)]+[2*a[n+1]-a[n]-a[n+2] for n in range(2,257)]
    force_rows=[];hessian_rows=[]
    for n in range(2,257):
        force=(delta[n].absolute()+(I(0) if n==2 else delta[n-1].absolute()))/(2*d[n])
        upper=(diagonal[n]+edge[n].absolute()/2+(I(0) if n<4 else edge[n-2].absolute()/2))/d[n]
        assert force.upper()<3
        assert upper.upper()<HESSIAN
        force_rows.append(force.upper());hessian_rows.append(upper.upper())
    ft=15*257*P**256*(1+P)**2/(2*gamma)
    ht=15*257*259*P**255*(1+P)**4/(2*gamma)
    assert P.upper()<F(257,258) and (P*F(258*260,257*259)).upper()<1
    assert ft.upper()<3 and ht.upper()<HESSIAN
    ev=exp_exact(2*ETA).re
    q=P*ev
    assert 2*ETA<F(1,17) and q.upper()<1
    n=CUT+1
    # Exact exponential tail after second order, not a Lagrange derivative cap.
    rem=I(0);ep=I(1)
    for m in range(1,CUT+1):
        ep=ep*ev
        residual=ep-1-2*m*ETA-2*m*m*ETA*ETA
        norm=sqrt_up(f[m].re.absolute().upper()**2+f[m].im.absolute().upper()**2,10**40)
        if m>=2: norm=min(norm,(15*P**m).upper())
        rem=rem+norm*I.hull(0,max(F(0),residual.upper()))/(4*m)
    remtail=15*tail0(q,n)/(4*n)
    remsafe=ceilq((rem+remtail).upper(),10**8)
    Aone=sum((m*f[m].re.absolute() for m in range(1,CUT+1)),I(0))+15*tail1(P,n)
    Atwo=sum((m*m*f[m].re.absolute() for m in range(1,CUT+1)),I(0))+15*tail2(P,n)
    Bzero=2*(sum((f[m].im.absolute() for m in range(1,CUT+1)),I(0))+15*tail0(P,n))
    Bone=2*(sum((m*f[m].im.absolute() for m in range(1,CUT+1)),I(0))+15*tail1(P,n))
    dp=sum((max(F(0),f[m].re.upper()) for m in range(1,CUT+1)),F(0))+(15*tail0(P,n)).upper()
    scalar=-sum((f[m].re.lower()/m for m in range(1,CUT+1)),F(0))+(15*tail0(P,n)/n).upper()
    assert scalar<0
    # Exact smoothing weights, including the exceptional m=1 term.
    Ck=ceilq((2*Atwo+2*Aone+f[1].re.absolute()/4).upper(),10**6)
    Ct=ceilq((Bone+Bzero/2).upper(),10**6)
    expsafe=ceilq(ev.upper(),10**8)
    linear=F(3,2)+ceilq(dp,10**6)+ETA*Ct+ETA*ETA*Ck+4*remsafe+ETA*ETA*(3*expsafe/4+2)
    info={'first_source_real_upper':str(g+1),'source_ratio_at_two_upper':str(ceilq(ratio.upper(),10**9)),
          'force_finite_row_upper':str(ceilq(max(force_rows),10**9)),
          'force_infinite_row_upper':str(ceilq(ft.upper(),10**9)),
          'hessian_finite_row_upper':str(ceilq(max(hessian_rows),10**9)),
          'hessian_infinite_row_upper':str(ceilq(ht.upper(),10**9)),
          'hessian_safe_bound':str(HESSIAN),'remainder_coefficient':str(remsafe),
          'remainder_head_upper':str(ceilq(rem.upper(),10**12)),
          'remainder_tail_upper':str(ceilq(remtail.upper(),10**16)),
          'exp_factor_upper':str(expsafe),'smoothing_K_upper':str(Ck),'smoothing_T_upper':str(Ct),
          'positive_source_sum_upper':str(ceilq(dp,10**9)),
          'SU_log_prefactor_upper':str(ceilq(scalar,10**9)),
          'finite_rank_linear_bound':str(linear)}
    return g,d,delta,a,diagonal,edge,remsafe,expsafe,linear,info


def padd(a,b):
    out=[I(0) for _ in range(max(len(a),len(b)))]
    for k,x in enumerate(a):out[k]=out[k]+x
    for k,x in enumerate(b):out[k]=out[k]+x
    return out


def pmul(a,b):
    out=[I(0) for _ in range(len(a)+len(b)-1)]
    for j,x in enumerate(a):
        for k,y in enumerate(b):out[j+k]=out[j+k]+x*y
    return out


def pscale(a,c):return [x*c for x in a]


def peval(a,r):
    val=I(0)
    for v in a[::-1]:val=val*r+v
    return val


def bernstein(a,lo,hi):
    n=len(a)-1
    shift=[sum((a[k]*comb(k,j)*lo**(k-j) for k in range(j,n+1)),I(0))*(hi-lo)**j for j in range(n+1)]
    return [sum((shift[k]*F(comb(j,k),comb(n,k)) for k in range(j+1)),I(0)) for j in range(n+1)]


def polynomial(t,g,d,delta,a,diag,edge,rem,ex,b1):
    u=t['u'];M=48
    D0=[sum((delta[m]*u[m]*u[m+1] for m in range(2,M)),I(0)),b1+delta[1]*u[2]]
    J0=[-a[1]+(2*a[1]-a[2])*u[2]+sum((diag[n]*u[n]**2+edge[n]*u[n]*u[n+2] for n in range(2,M+1)),I(0)),
        (2*a[2]-a[1]-a[3])*u[3],a[1]-a[2]]
    base=[I(-t['intercept']),I(-t['slope']),I(g)]
    base=padd(base,[I(0)]+pscale(D0,ETA))
    base=padd(base,[I(0),I(0)]+pscale(J0,ETA*ETA/4))
    base=padd(base,[I(0),I(0),I(0),I(rem*(1-u[2]))])
    base=padd(base,[I(0),I(0),I(ETA*ETA*ex/4),I(0),I(ETA*ETA*ex/4)])
    norm=[I(0)]*7
    for n in range(2,M+3):
        ell=[delta[n-1]*u[n-1]+delta[n]*u[n+1]]
        if n==2:ell=[delta[2]*u[3],delta[1]]
        jc=2*diag[n]*u[n]+edge[n]*u[n+2] if n+2<len(u) else 2*diag[n]*u[n]
        if n>=4:jc=jc+edge[n-2]*u[n-2]
        if n==2:jc=jc+2*a[1]-a[2]
        jl=[jc]
        if n==3:jl.append(2*a[2]-a[1]-a[3])
        tt=padd([I(0)]+pscale(ell,ETA),[I(0),I(0)]+pscale(jl,ETA*ETA/4))
        if n==2:tt=padd(tt,[I(0),I(0),I(0),I(-rem)])
        norm=padd(norm,pscale(pmul(tt,tt),1/d[n]))
    den=[I(1),I(-3*ETA),I(-HESSIAN*ETA*ETA/4)]
    assert 1-3*ETA-HESSIAN*ETA*ETA/4>0
    minus=[I(CAP)-base[0]]+[-v for v in base[1:]]
    return padd(pmul(minus,den),pscale(norm,F(-1,4)))


def panel_check(poly):
    assert all(len(p)==7 for p in poly)
    selected=[];mn=None
    for j in range(PANEL_COUNT):
        lo,hi=F(j,PANEL_COUNT),F(j+1,PANEL_COUNT);mid=(lo+hi)/2
        order=sorted(range(len(poly)),key=lambda k:peval(poly[k],mid).lower(),reverse=True)
        for k in order:
            margin=min(x.lower() for x in bernstein(poly[k],lo,hi))
            if margin>0:
                selected.append(k);mn=margin if mn is None else min(mn,margin)
                break
        else:raise AssertionError(f'failed panel {j}; best midpoint {float(peval(poly[order[0]],mid).lower())}')
    runs=[]
    for j,k in enumerate(selected):
        if runs and runs[-1]['dual']==k:runs[-1]['last']=j
        else:runs.append({'first':j,'last':j,'dual':k})
    return {'panel_count':PANEL_COUNT,'polynomial_degree':6,'positive_Bernstein_count':7*PANEL_COUNT,
            'smallest_Bernstein_lower':str(F((mn*10**12).__floor__(),10**12)),'selected_dual_run':runs}


def certify(data_path):
    assert blob(ROOT/'script/interval_source.py')=='7be943f4efc8f73c3e5f65f1ded611ee917719e3'
    data=json.loads(data_path.read_text())
    f,P=complete_adams_source()
    g,d,delta,a,diag,edge,rem,ex,linear,info=all_source(f,P)
    support,repair=positive_dual(data,d)
    support=[{'intercept':F(0),'slope':F(0),'u':[F(0)]*52}]+support
    polys=[polynomial(t,g,d,delta,a,diag,edge,rem,ex,f[1].im) for t in support]
    panels=panel_check(polys)
    assert linear<22
    return {'status':'PASS','arithmetic':'exact integer/Fraction and outward 120-bit intervals',
            'previous_attempt_commit':'f84483b43449090d79777cc0af7d8883d6edf6d4',
            'source_commit':'fa83ee2114784bf15feb4deebdc192b9a7d71d37',
            'phase_box_halfwidth':str(WIDTH),'eta':str(ETA),'signed_pressure_cap':str(CAP),
            'linear_rank_safe_bound':'22','complete_source':info,'continuum':panels,
            'dual_candidate_count':len(support)-1,'maximum_dual_repair':str(max(repair)),
            'interval_source_git_blob':blob(ROOT/'script/interval_source.py'),
            'candidate_data_sha256':hashlib.sha256(data_path.read_bytes()).hexdigest(),
            'verifier_git_blob':blob(Path(__file__)),
            'finite_rank_result':f'|I_N(omega)| <= exp(({CAP})*N^2+22*N), N>=2',
            'scope':'Closed four-independent-phase box; fixed original moduli, full SU source; no coefficient-window or gravity crossing.'}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--data',type=Path,default=ROOT/'script/curvature-dual-data.json')
    p.add_argument('--output',type=Path,default=ROOT/'output/signed-curvature-certificate.json')
    args=p.parse_args();start=time.monotonic();result=certify(args.data)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2));print('Execution seconds:',time.monotonic()-start)
