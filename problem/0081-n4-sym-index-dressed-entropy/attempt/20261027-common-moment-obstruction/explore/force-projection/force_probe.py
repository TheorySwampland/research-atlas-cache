"""Full imaginary-force diagnostic on genuine positive finite densities.

No minimum below is certified; finite quadrature is exact for the represented
trigonometric polynomials apart from floating evaluation.
"""
import json,time
from pathlib import Path
import numpy as np
from scipy.optimize import minimize

def run():
    start=time.monotonic()
    baseline=json.loads(Path(__file__).with_name('debit_probe.json').read_text())
    K=96;J=48;M=512
    m=np.arange(1,K+2);a=.3209109977740863;b=-1.6732632256093569
    f=1-(1-np.exp(-m+1j*m*b))**3/((1-np.exp(-m/17+1j*m*a))*(1-np.exp(-50*m/17+1j*m*(3*b-a))))
    A=f.real;B=f.imag;curv=baseline['curvature_float'];eps=.0001
    t=np.linspace(0,np.pi,J+1)
    C=np.cos(np.outer(m[:-1],t))*(1-m[:-1,None]/(K+1))
    ec=(A[:-1]-1)/m[:-1];dA=np.diff(A)[:-1]
    p=np.arange(M)*2*np.pi/M
    cos=np.cos(np.outer(m[:-1],p));sin=np.sin(np.outer(m[:-1],p))
    def evaluate(w):
      z=C@w
      E=float(np.sum(ec*z*z));gE=2*(ec*z)@C
      R=float((1-A[0])*z[0]-dA@(z[:-1]*z[1:]))
      gR=(1-A[0])*C[0]-dA@(z[1:,None]*C[:-1]+z[:-1,None]*C[1:])
      density=1+2*z@cos;v=-2*(B[:-1]*z)@sin
      L=float(np.mean(density*v*v))
      gLz=2*cos@(v*v)/M-4*B[:-1]*(sin@(density*v))/M
      gL=gLz@C
      val=R*R/(8*(1+curv))+eps*L
      grad=2*R*gR/(8*(1+curv))+eps*gL
      return z,E,gE,R,L,val,grad
    records=[]
    for threshold in [.306827,.7,1,1.5]:
      starts=[]
      for row in baseline['records']:
       if row['threshold']==threshold:starts.append(np.array(row['mixture_weights']))
      starts.append(np.array(baseline['maximizer_weights']))
      best=None
      for w in starts:
        res=minimize(lambda w:evaluate(w)[5],w,jac=lambda w:evaluate(w)[6],method='SLSQP',bounds=[(0,1)]*(J+1),constraints=[{'type':'eq','fun':lambda w:w.sum()-1,'jac':lambda w:np.ones(J+1)},{'type':'ineq','fun':lambda w:evaluate(w)[1]-threshold,'jac':lambda w:evaluate(w)[2]},{'type':'ineq','fun':lambda w:C[0]@w,'jac':lambda w:C[0]}],options={'maxiter':250,'ftol':1e-12})
        if res.success and (best is None or res.fun<best.fun):best=res
      if best is None:
        records.append({'threshold':threshold,'status':'no successful point'});continue
      z,E,_,R,L,val,_=evaluate(best.x)
      zz=np.r_[1,z,np.zeros(K+1)];mm=m[:-1]
      D=np.array([sum(B[:-1]*(z*zz[abs(n-mm)]-z*zz[n+mm])) for n in range(1,5)])
      S=np.array([[(zz[abs(n-k)]-zz[n+k])/2 for n in range(1,5)]for k in range(1,5)])
      L4=float(D@np.linalg.solve(S,D))
      row={'threshold':threshold,'epsilon':eps,'energy':E,'R1':R,'force_L':L,'trial_debit':val,'D1_to_4':D.tolist(),'sine_Gram4_lower':L4,'moments_first12':z[:12].tolist(),'mixture_weights':best.x.tolist(),'optimizer_message':best.message}
      records.append(row);print({k:v for k,v in row.items()if k not in ['mixture_weights','moments_first12']},flush=True)
    result={'status':'floating feasible trials, no minimum lower certificate','density':'positive degree96 Fejer mixture on49 symmetric angular nodes','full_source_modes':'every mode that survives the exact finite-density moment cutoff','mode_cutoff':K,'quadrature':M,'records':records,'elapsed_seconds':time.monotonic()-start}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':run()
