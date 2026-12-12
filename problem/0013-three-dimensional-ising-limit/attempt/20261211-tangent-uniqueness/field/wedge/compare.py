import numpy as np
rng=np.random.default_rng(3827)
def model(s,A,J):
 S=np.diag(s)
 I=np.eye(len(s))
 E=S@S
 B=np.sqrt(I-E)
 T=S@A@B+B@J@S
 R=T.T@T
 H=I-R/4
 X=4*E-T.T@(I-E)@T
 Y=H@(4*E@(I-E)-R)@H
 return X,Y
def reflection(t):
 c=(1-t*t)/(1+t*t)
 s=2*t/(1+t*t)
 return np.array([[c,s],[s,-c]])
if __name__=='__main__':
 for it in range(20000):
  n=2
  s=rng.random(n)**3
  A=reflection(rng.standard_cauchy())
  J=reflection(rng.standard_cauchy())
  X,Y=model(s,A,J)
  V=np.linalg.eigh(X)
  if V[0][0]>=0:continue
  w=np.sqrt(-V[0][0]/V[0][1])
  h=V[1][:,0,None]+np.linspace(-.999,.999,101)[None,:]*w*V[1][:,1,None]
  q=(h*(Y@h)).sum(axis=0)
  if q.max()>1e-10:
    x=h[:,np.argmax(q)]
    print(s,A,J,x,x@X@x,x@Y@x,flush=True)
    break
 else:print('pass')
