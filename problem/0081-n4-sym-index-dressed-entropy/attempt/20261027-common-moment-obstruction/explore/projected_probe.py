"""Floating exploration only; no displayed number is a certificate."""
import sys,json,math,time
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'script'))
from fiber_dual_certificate import source,source_bound,positive_dual,F
root=Path(__file__).resolve().parents[1]
f,P=source(257,F(1,10**6));g,d,c,_,_=source_bound(f,P)
t,_=positive_dual(json.loads((root/'script/fiber-dual-data.json').read_text()),d)
t=[{'intercept':F(0),'slope':F(0),'u':[F(0)]*50}]+t
r=np.linspace(0,1,10001)
mm=np.arange(1,1501);alpha=.3209109977740863;beta=-1.6732632256093569
ff=1-(1-np.exp(-mm+1j*beta*mm))**3/((1-np.exp(-mm/17+1j*alpha*mm))*(1-np.exp(-50*mm/17+1j*(3*beta-alpha)*mm)))
cc=np.diff(ff.imag);records=[]
for eta in [.002,.004,.006,.008,.01,.012,.014,.016,.018,.02]:
 A=float(np.sum(mm*np.abs(ff)*np.exp(2*eta*mm)))
 bounds=[]
 for ti in t:
  u=np.array([float(x) for x in ti['u']]);dim=len(u)-2
  base=float(g)*r*r-float(ti['intercept'])-float(ti['slope'])*r
  D0=(ff[0].imag+cc[0]*u[2])*r+sum(cc[m-1]*u[m]*u[m+1] for m in range(2,dim))
  l2=cc[0]*r+cc[1]*u[3]
  coef=eta*r*l2-eta**2*A*r*r/2
  norm=coef**2/float(d[2])
  for m in range(3,dim+2):
   nxt=u[m+1] if m+1<len(u) else 0
   lm=cc[m-2]*u[m-1]+cc[m-1]*nxt
   norm+=(eta*r*lm)**2/float(d[m])
  v=base+eta*r*D0+eta**2*A*r*r*(1-u[2])/2+eta**2*math.exp(2*eta)*r*r*(1+r*r)/4+norm/(4*(1-3*eta*r))
  bounds.append(v)
 env=np.min(bounds,axis=0);i=int(env.argmax());j=int(np.argmin(np.asarray(bounds)[:,i]))
 row={'eta':eta,'tilt':A,'upper_float':float(env[i]),'r':float(r[i]),'dual':j}
 records.append(row);print(row,flush=True)
(root/'explore/projected-probe.json').write_text(json.dumps({'status':'floating diagnostic, not proof','record':records},indent=2)+'\n')
