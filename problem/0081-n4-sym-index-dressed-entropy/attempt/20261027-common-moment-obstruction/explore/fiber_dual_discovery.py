#!/usr/bin/env python3
"""Floating discovery only. All resulting integer data require the independent verifier.

Run from the attempt root with NumPy and SciPy installed. Discovery outputs are
written beside this script, not over the published verified data.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'script'))
"""Floating discovery only: fixed-first-moment dual polynomials."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.optimize import minimize
from pathlib import Path
import json,time
from fractions import Fraction as F
from interval_source import source
def discover_dual():
    start=time.monotonic();K=48
    fs,P=source(K, F(1,10**6))
    g=float(fs[1].re.upper()-1)
    d=np.array([float((1-fs[m].re).lower()/m) for m in range(2,K+1)])
    n=np.arange(2,K+1)
    theta=np.linspace(0,np.pi,1025);ct=np.cos(theta);cm=np.cos(np.outer(theta,n))
    # x=(s_2,...,s_K,a,b).  2s cos-a-b cos>=0.
    mat=np.column_stack([2*cm,-np.ones(len(theta)),-ct])
    x0=np.zeros(K+1);out=[]
    for r in np.linspace(.87,.98,23):
     def objective(x):return np.sum(x[:-2]**2/d)-x[-2]-x[-1]*r
     def jac(x):return np.r_[2*x[:-2]/d,-1.,-r]
     res=minimize(objective,x0,jac=jac,constraints=[{'type':'ineq','fun':lambda x:mat@x,'jac':lambda x:mat}],method='SLSQP',options={'maxiter':300,'ftol':1e-11})
     x0=res.x
     rec={'r':float(r),'a':res.x[-2],'b':res.x[-1],'s':res.x[:-2].tolist(),'lower':-res.fun,'g_r2_minus_lower':g*r*r+res.fun,'ok':bool(res.success),'min_constraint':float((mat@res.x).min()),'nit':int(res.nit)}
     out.append(rec);print({k:v for k,v in rec.items() if k!='s'},flush=True)
    Path(__file__).with_name('dual-discovery.json').write_text(json.dumps({'scope':'floating discovery only','K':K,'g':g,'d':d.tolist(),'record':out,'elapsed':time.monotonic()-start},indent=2)+'\n')

"""Floating search for a manifestly positive Jackson-mixture witness."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json,time
from pathlib import Path
from scipy.optimize import minimize
from interval_source import source
def discover_witness():
    st=time.monotonic();M=128;K=2*M-2
    tri=np.r_[np.arange(1,M),M,np.arange(M-1,0,-1)].astype(np.int64)
    conv=np.convolve(tri,tri);jack=conv[K:]/conv[K]
    n=np.arange(1,K+1);j=np.arange(0,145);t=j/256.;theta=2*np.arctan(t)
    C=jack[1:,None]*np.cos(np.outer(n,theta))
    f,P=source(K);A=np.array([(x.re.display()[0]+x.re.display()[1])/2 for x in f[1:]])
    ec=(A-1)/n
    Q=(C.T*ec)@C
    w=np.exp(14*np.cos(theta));w[0]/=2;w/=w.sum()
    r=minimize(lambda w:-(w@Q@w),w,jac=lambda w:-2*Q@w,bounds=[(0,1)]*len(w),constraints=[{'type':'eq','fun':lambda w:w.sum()-1,'jac':lambda w:np.ones(len(w))}],method='SLSQP',options={'maxiter':400,'ftol':1e-12})
    w=np.maximum(0,r.x);wi=np.rint(w*10**10).astype(np.int64)
    z=C@(wi/wi.sum())
    print({'success':bool(r.success),'energy':float(ec@(z*z)),'r1':float(z[0]),'nit':r.nit,'nonzero':int((wi>0).sum()),'sum_integer':int(wi.sum()),'elapsed':time.monotonic()-st},flush=True)
    out={'scope':'floating discovery; positivity follows from nonnegative rational mixture, but energy must be interval certified','kernel_order':M,'node_denominator':256,'weight':{str(a):int(b) for a,b in zip(j,wi) if b},'diagnostic_energy':float(ec@(z*z)),'diagnostic_r1':float(z[0])}
    Path(__file__).with_name('witness-data.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    discover_dual()
    discover_witness()
    p=Path(__file__).parent
    x=json.loads((p/'dual-discovery.json').read_text())
    w=json.loads((p/'witness-data.json').read_text())
    S=10**9
    data={'status':'candidate data, requires fiber_dual_certificate.py',
          'coefficient_scale':S,'degree':48,'angle_subdivision':4096,
          'moment_subdivision':1000,
          'dual':[[int(round(t['a']*S)),int(round(t['b']*S))]+
                  [int(round(v*S)) for v in t['s']] for t in x['record']],
          'witness':{'kernel_order':w['kernel_order'],
                     'node_denominator':w['node_denominator'],'weight':w['weight']}}
    (p/'fiber-dual-candidate.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
