#!/usr/bin/env python3
"""Exact full-source dual pressure, high-energy force, and signed-index certificate.

Discovery data are integers only. All asserted bounds are proved with Fraction,
integer square roots, and the existing 120-bit outward interval_source module.
No numerical optimizer or floating-point number enters a certificate assertion.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import argparse, hashlib, json, time
import interval_source as physical_interval
from interval_source import I, C, SCALE, exp_exact, source


def ceilq(x, scale):
    return F(-((-x.numerator*scale)//x.denominator), scale)


def sqrt_up(x, scale=10**12):
    assert x >= 0
    if not x:
        return F(0)
    return F(isqrt(x.numerator*scale*scale//x.denominator)+1, scale)


def atan_bounds(x, terms=96):
    s=sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(terms)), F(0))
    t=(-1)**terms*x**(2*terms+1)/F(2*terms+1)
    return min(s,s+t),max(s,s+t)


def pi_bounds():
    a,b=atan_bounds(F(1,5)),atan_bounds(F(1,239))
    return 16*a[0]-4*b[1],16*a[1]-4*b[0]


def positive_dual(data, d):
    """Repair each rational candidate by a certified continuum positivity slack."""
    scale=data['coefficient_scale']; degree=data['degree']; J=data['angle_subdivision']
    assert scale==10**9 and degree==48 and J==4096
    rows=data['dual']
    assert all(len(row)==degree+1 and all(type(v) is int for v in row) for row in rows)
    coefficient=[[-row[0],-row[1]]+[2*v for v in row[2:]] for row in rows]
    pi_lo,pi_hi=pi_bounds(); mid=(pi_lo+pi_hi)/(2*J); rad=(pi_hi-pi_lo)/(2*J)
    step=exp_exact(0,mid)
    step=C(step.re+I.hull(-rad,rad),step.im+I.hull(-rad,rad))
    z=C(1); minima=[None]*len(rows)
    for j in range(J+1):
        p=C(1); lo=[SCALE];hi=[SCALE]
        for m in range(1,degree+1):
            p=p*z;lo.append(p.re.lo);hi.append(p.re.hi)
        for k,cf in enumerate(coefficient):
            lower=sum(c*(l if c>=0 else h) for c,l,h in zip(cf,lo,hi))
            minima[k]=lower if minima[k] is None else min(minima[k],lower)
        z=z*step
    support=[];slack=[]
    for row,cf,minimum in zip(rows,coefficient,minima):
        B2=F(sum(m*m*abs(c) for m,c in enumerate(cf)),scale)
        grid_min=F(minimum,SCALE*scale)
        allowance=B2*(pi_hi/J)**2/8
        correction=max(F(0),ceilq(allowance-grid_min,scale))+F(2,scale)
        assert grid_min+correction-allowance>0
        a,b=F(row[0],scale)-correction,F(row[1],scale)
        s=[F(v,scale) for v in row[2:]]
        cost=ceilq(sum((v*v/d[m] for m,v in enumerate(s,2)),F(0)),10**12)
        u=[F(0),F(0)]+[v/d[m] for m,v in enumerate(s,2)]+[F(0)]
        support.append({'intercept':a-cost,'slope':b,'u':u})
        slack.append(correction)
    return support,slack


def source_bound(f, P):
    """Positive uniform higher-mode weights and the complete force Jacobi bound."""
    M=256;scale=10**12
    ratio=(1+3*P**32+3*P**66+P**98+2*P**100)/((1-P**2)*(1-P**100))
    assert ratio.upper()<15
    d=[F(0),F(0)]
    for m in range(2,M+1):
        low=(1-f[m].re).lower()/m
        dm=F(low.numerator*scale//low.denominator,scale)
        assert 0<dm<=low
        d.append(dm)
    gamma=F(99999,100000)
    assert 15*(P**257).upper()<1-gamma
    g=ceilq(f[1].re.upper()-1,10**8)
    assert g>0
    diff=[None]+[f[m+1].im-f[m].im for m in range(1,M+1)]
    row=[]
    for m in range(2,M+1):
        left=I(0) if m==2 else diff[m-1].absolute()
        bound=(left+diff[m].absolute())/(2*d[m])
        assert bound.upper()<3
        row.append(bound.upper())
    tailrow=15*257*P**256*(1+P)**2/(2*gamma)
    assert P.upper()<F(257,258) and tailrow.upper()<3
    tail0=15*P**257/(1-P)
    tail1=15*P**257*(257-256*P)/(1-P)**2
    acurv=sum((m*f[m].re.absolute() for m in range(1,M+1)),I(0))+tail1
    B0=2*(sum((f[m].im.absolute() for m in range(1,M+1)),I(0))+tail0)
    B1=2*(sum((m*f[m].im.absolute() for m in range(1,M+1)),I(0))+tail1)
    assert acurv.upper()<185 and B0.upper()<28 and B1.upper()<372
    return g,d,diff,max(row),tailrow.upper()


def pressure_force(support,g,d,diff,b1,subdivision):
    assert subdivision==1000
    a=F(103,50);cap=F(25772,12500)
    # The zero dual polynomial supplies the elementary cap g*r^2.
    support=[{'intercept':F(0),'slope':F(0),'u':[F(0)]*50}]+support
    maxcap=F(0);minforce=None;active=0;maxq=F(0);maxD=None;active_left=F(1);active_right=F(0)
    for j in range(subdivision):
        lo,hi=F(j,subdivision),F(j+1,subdivision)
        def bound(t):
            return max(g*r*r-t['intercept']-t['slope']*r for r in (lo,hi))
        t=min(support,key=bound);upper=bound(t)
        assert upper<cap
        maxcap=max(maxcap,upper)
        if upper<a:
            continue
        active+=1;active_left=min(active_left,lo);active_right=max(active_right,hi)
        q=upper-a;maxq=max(maxq,q);r=I.hull(lo,hi);u=t['u'];K=len(u)-2
        nominal=b1*r+diff[1]*r*u[2]
        for m in range(2,K):
            nominal=nominal+diff[m]*u[m]*u[m+1]
        norm2=I(0)
        for m in range(2,K+2):
            previous=r if m==2 else I(u[m-1])
            following=I(u[m+1]) if m+1<len(u) else I(0)
            linear=diff[m-1]*previous+diff[m]*following
            norm2=norm2+linear.square()/d[m]
        Dupper=nominal.upper()+sqrt_up(norm2.upper()*q)+3*q
        assert Dupper<0
        z2lower=u[2]-sqrt_up(q/d[2])
        assert z2lower<1
        force=2*Dupper*Dupper/(1-z2lower)
        assert force>16
        minforce=force if minforce is None else min(minforce,force)
        maxD=Dupper if maxD is None else max(maxD,Dupper)
    assert active>0
    return {'pressure_cap':str(cap),'evaluated_cap_upper':str(ceilq(maxcap,10**9)),
            'energy_band':str(a),'force_floor':'16','evaluated_force_floor':str(F((minforce*10**6).__floor__(),10**6)),
            'active_panel_count':active,'panel_count':subdivision,
            'active_first_moment_enclosure':[str(active_left),str(active_right)],
            'gap_square_upper':str(ceilq(maxq,10**9)),
            'real_D1_upper':str(ceilq(maxD,10**9))}


def jackson_witness(data,f):
    """Manifestly nonnegative polynomial density; all moments above 254 vanish."""
    M=data['kernel_order'];D=data['node_denominator'];assert M==128 and D==256
    weight={int(j):w for j,w in data['weight'].items()}
    assert all(type(w) is int and w>0 and j>=0 for j,w in weight.items())
    total=sum(weight.values());K=2*M-2
    tri={j:M-abs(j) for j in range(1-M,M)}
    coefficient=[sum(v*tri.get(m-j,0) for j,v in tri.items()) for m in range(K+1)]
    assert coefficient[0]==M*(2*M*M+1)//3
    z=[I(1)]+[I(0) for _ in range(K)]
    for j,w in weight.items():
        re,im,den=D*D-j*j,2*D*j,D*D+j*j
        assert re*re+im*im==den*den
        a,b,c=1,0,1
        for m in range(1,K+1):
            a,b,c=a*re-b*im,a*im+b*re,c*den
            z[m]=z[m]+I(F(a,c))*F(w,total)
    for m in range(1,K+1):
        z[m]=z[m]*F(coefficient[m],coefficient[0])
    E=sum(((f[m].re-1)*z[m].square()/m for m in range(1,K+1)),I(0))
    assert E.lower()>F(206147,100000)
    return {'degree':K,'nonzero_weight_count':len(weight),'weight_sum':total,
            'energy_enclosure':E.bounds(),'energy_safe_lower':'206147/100000',
            'first_moment_enclosure':z[1].bounds()}


def contour_bound():
    eps=F(1,100000);shift=56*eps;rho=F(19,20)
    def exp_upper(x):
        assert 0<=x<2
        return (1+x/2)/(1-x/2)
    assert F(1,17)-shift>F(1,19)
    assert exp_upper(shift)<F(1001,1000)
    tail=15*rho**257*(257-256*rho)/(1-rho)**2
    assert tail<F(1,5)
    tilt=371*exp_upper(256*shift)+F(1,5)
    assert tilt<429
    Cbound=F(372**2,2)*F(1001,1000)+2*28**2*429
    assert Cbound<750000
    decrement=F(1,12500)
    assert 16*eps-750000*eps*eps>decrement
    assert F(103,50)+750000*eps*eps+decrement<F(206147,100000)
    linear=F(3,2)+185+4*eps*28*372+2*eps*eps*372**2
    assert linear<187 and 2*eps*28<F(1,17)
    return {'epsilon':str(eps),'tilted_source_safe_upper':'429',
            'remainder_safe_upper':'750000','decrement':str(decrement),
            'finite_rank_linear_safe_upper':'187','SU_scalar_log_safe_upper':'185',
            'combined_pressure_cap':str(F(25772,12500)-decrement)}


def certify(data_path):
    dependency=Path(physical_interval.__file__).read_bytes()
    dependency_blob=hashlib.sha1(b"blob "+str(len(dependency)).encode()+b"\0"+dependency).hexdigest()
    assert dependency_blob=="7be943f4efc8f73c3e5f65f1ded611ee917719e3"
    data_bytes=data_path.read_bytes();data=json.loads(data_bytes)
    f,P=source(257,F(1,10**6))
    g,d,diff,row,tailrow=source_bound(f,P)
    support,slack=positive_dual(data,d)
    pressure=pressure_force(support,g,d,diff,f[1].im,data['moment_subdivision'])
    witness=jackson_witness(data['witness'],f)
    contour=contour_bound()
    return {'status':'PASS','arithmetic':'exact integer/Fraction and outward 120-bit interval arithmetic',
            'source_commit':'fa83ee2114784bf15feb4deebdc192b9a7d71d37',
            'physical_phase_box_halfwidth':'1/1000000','source_cutoff':256,
            'data_sha256':hashlib.sha256(data_bytes).hexdigest(),
            'interval_source_blob':dependency_blob,
            'dual_count':len(support),'dual_degree':data['degree'],
            'maximum_positivity_repair':str(max(slack)),
            'complete_force_Jacobi_safe_bound':'3',
            'finite_Jacobi_row_upper':str(ceilq(row,10**9)),
            'infinite_Jacobi_row_upper':str(ceilq(tailrow,10**9)),
            'pressure_and_force':pressure,'positive_density_witness':witness,'contour':contour,
            'finite_rank_result':'|I_N(omega)| <= exp(N^2*(V(omega)-1/12500)+187*N+185), N>=2',
            'scope':'The same four-independent-phase box, complete source and SU normalization. No gravitational crossing or coefficient-window bound.'}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    root=Path(__file__).resolve().parents[1]
    parser.add_argument('--data',type=Path,default=root/'script/fiber-dual-data.json')
    parser.add_argument('--output',type=Path,default=root/'output/fiber-dual-certificate.json')
    args=parser.parse_args();st=time.monotonic();result=certify(args.data)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'pressure_and_force':result['pressure_and_force'],
                      'contour':result['contour'],'elapsed_seconds':time.monotonic()-st},indent=2))
