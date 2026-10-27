"""Search for a positive-energy obstruction to the first residual relaxation.

Floating diagnostic only. Failure to find such a density proves nothing.
"""
import json,time
from pathlib import Path
import numpy as np
from scipy.optimize import minimize

def run():
 start=time.monotonic();K=96;J=48
 m=np.arange(1,K+2);a=.3209109977740863;b=-1.6732632256093569
 f=1-(1-np.exp(-m+1j*m*b))**3/((1-np.exp(-m/17+1j*m*a))*(1-np.exp(-50*m/17+1j*m*(3*b-a))))
 A=f.real;B=f.imag;dA=np.diff(A)[:-1];dB=np.diff(B)[:-1]
 t=np.linspace(0,np.pi,J+1);C=np.cos(np.outer(m[:-1],t))*(1-m[:-1,None]/(K+1));ec=(A[:-1]-1)/m[:-1]
 def data(w):
  z=C@w;der=z[1:,None]*C[:-1]+z[:-1,None]*C[1:]
  E=float(ec@(z*z));R=float((1-A[0])*z[0]-dA@(z[:-1]*z[1:]));D=float(B[0]*z[0]+dB@(z[:-1]*z[1:]))
  return z,E,R,D,2*(ec*z)@C,(1-A[0])*C[0]-dA@der,B[0]*C[0]+dB@der
 baseline=json.loads(Path(__file__).with_name('debit_probe.json').read_text())
 starts=[np.array(baseline['maximizer_weights'])]+[np.array(r['mixture_weights'])for r in baseline['records'][:6]]
 for seed in range(3):
  rng=np.random.default_rng(7300+seed);w=rng.dirichlet(np.ones(J+1)*.3);starts.append(w)
 rec=[]
 for num,w in enumerate(starts):
  res=minimize(lambda w:-data(w)[1],w,jac=lambda w:-data(w)[4],method='SLSQP',bounds=[(0,1)]*(J+1),constraints=[{'type':'eq','fun':lambda w:w.sum()-1,'jac':lambda w:np.ones(J+1)},{'type':'eq','fun':lambda w:data(w)[2],'jac':lambda w:data(w)[5]},{'type':'eq','fun':lambda w:data(w)[3],'jac':lambda w:data(w)[6]}],options={'maxiter':350,'ftol':1e-12})
  z,E,R,D,*_=data(res.x);row={'start':num,'success':bool(res.success),'message':res.message,'energy':E,'R1':R,'D1':D,'r1':z[0],'moments_first12':z[:12].tolist(),'weights':res.x.tolist()};rec.append(row);print({k:v for k,v in row.items()if k not in ['weights','moments_first12']},flush=True)
 out={'status':'floating search only; feasible points require certification; failure of search is not a theorem','cutoff':K,'half_grid':J,'records':rec,'elapsed_seconds':time.monotonic()-start}
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':run()
