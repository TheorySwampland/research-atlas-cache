"""Bounded floating exploration of the full-source transport-residual debit.

Every trial is an actual positive mixture of finite Fejer densities.  Outputs
are feasible upper values of a minimization, never certified lower bounds.
"""
import json
import math
import time
from pathlib import Path
import numpy as np
from scipy.optimize import minimize

def run():
    start=time.monotonic()
    cutoff=96
    grid=48
    modes=np.arange(1,cutoff+2)
    alpha=0.3209109977740863
    beta=-1.6732632256093569
    p=np.exp(-modes/17+1j*modes*alpha)
    q=np.exp(-50*modes/17+1j*modes*(3*beta-alpha))
    x=np.exp(-modes+1j*modes*beta)
    f=1-(1-x)**3/((1-p)*(1-q))
    A=f.real;b=f.imag
    tt=np.linspace(0,np.pi,grid+1)
    C=np.cos(np.outer(modes[:-1],tt))*(1-modes[:-1,None]/(cutoff+1))
    ecoef=(A[:-1]-1)/modes[:-1]
    aa=np.diff(A)[:-1];bb=np.diff(b)[:-1]
    allm=np.arange(1,1025)
    ff=1-(1-np.exp(-allm+1j*allm*beta))**3/((1-np.exp(-allm/17+1j*allm*alpha))*(1-np.exp(-50*allm/17+1j*allm*(3*beta-alpha))))
    curvature=float(np.sum(allm*abs(ff.real)))
    def data(w):
        z=C@w
        energy=float(np.sum(ecoef*z*z))
        ge=2*(ecoef*z)@C
        pair=z[:-1]*z[1:]
        deriv=z[1:,None]*C[:-1]+z[:-1,None]*C[1:]
        R=float((1-A[0])*z[0]-aa@pair)
        D=float(b[0]*z[0]+bb@pair)
        gR=(1-A[0])*C[0]-aa@deriv
        gD=b[0]*C[0]+bb@deriv
        return z,energy,ge,R,D,gR,gD
    rows=[]
    weights=[]
    for kap in [1,2,4,8]:
        w=np.exp(kap*np.cos(tt));w[[0,-1]]*=.5;w/=w.sum();weights.append(w)
    maxres=minimize(lambda w:-data(w)[1],weights[2],jac=lambda w:-data(w)[2],method='SLSQP',bounds=[(0,1)]*(grid+1),constraints=[{'type':'eq','fun':lambda w:w.sum()-1,'jac':lambda w:np.ones(grid+1)}],options={'maxiter':300,'ftol':1e-12})
    weights.append(maxres.x)
    print('located real energy',data(maxres.x)[1],flush=True)
    for eps in [.0001,.001]:
      for threshold in [.306827,.5,.7,1,1.3,1.5]:
        if threshold>data(maxres.x)[1]:continue
        def obj(w):
            z,E,gE,R,D,gR,gD=data(w)
            den=1-z[0]**2
            val=R*R/(8*(1+curvature))+eps*D*D/den
            grad=2*R*gR/(8*(1+curvature))+eps*(2*D*gD/den+2*z[0]*D*D*C[0]/den**2)
            return val,grad
        best=None
        for w in weights:
            res=minimize(lambda w:obj(w)[0],w,jac=lambda w:obj(w)[1],method='SLSQP',bounds=[(0,1)]*(grid+1),constraints=[{'type':'eq','fun':lambda w:w.sum()-1,'jac':lambda w:np.ones(grid+1)},{'type':'ineq','fun':lambda w:data(w)[1]-threshold,'jac':lambda w:data(w)[2]},{'type':'ineq','fun':lambda w:C[0]@w,'jac':lambda w:C[0]}],options={'maxiter':300,'ftol':1e-12})
            if res.success and (best is None or res.fun<best.fun):best=res
        if best is None:
            rows.append({'epsilon':eps,'threshold':threshold,'status':'no successful constrained point'});continue
        z,E,_,R,D,_,_=data(best.x)
        row={'epsilon':eps,'threshold':threshold,'trial_debit':best.fun,'energy':E,'R1':R,'D1':D,'moments_first12':z[:12].tolist(),'mixture_weights':best.x.tolist(),'optimizer_message':best.message,'iterations':best.nit}
        rows.append(row)
        print({k:v for k,v in row.items() if k not in ['mixture_weights','moments_first12']},flush=True)
    result={'status':'floating feasible trials only; not minimization lower certificates','phase_exact_decimal':{'alpha':'0.3209109977740863','beta':'-1.6732632256093569'},'density':'positive even mixture of normalized degree-96 Fejer kernels centered on 49 angular nodes','cutoff':cutoff,'angular_grid_half_circle_subdivision':grid,'curvature_float':curvature,'located_real_energy_max':data(maxres.x)[1],'maximizer_weights':maxres.x.tolist(),'records':rows,'elapsed_seconds':time.monotonic()-start}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':run()
