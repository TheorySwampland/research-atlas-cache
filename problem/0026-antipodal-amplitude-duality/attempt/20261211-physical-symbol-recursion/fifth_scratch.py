"""In-memory calculations at suspension. Exploratory algebra only.

The two excerpts were run separately. The geometric and spectral inputs
require review. This is not a certificate for the five-slot comparison.
"""
import sys
sys.dont_write_bytecode = True

import sympy as s
from collections import defaultdict
n,b=s.symbols("n b",commutative=False)
q,p,p2,t0,t1,t2,t3,t4=s.symbols("q p p2 t0 t1 t2 t3 t4")
d=t0*b-t1-t0**2/2
R=-1
K=-b**2-p*b-q-(p**2-p2)/2-t0*b+t1+t0**2/2
vals={'r':s.Integer(-1),'rer':K,'eerer':d*K}
ident={
'r':{'rn':1},
'rer':{'rbbn':-1,'rbne':2,'rnbe':-2,'rnbb':1,'rern':1},
'eerer':{'rbbnbe':1,'rbbnbn':1,'rbnbee':-2,'rbnbne':-2,'rnbbee':2,'rnbbbe':-1,'rnbnbe':2,'rnbnbb':-1,'rernbe':-1,'rernbn':-1}
}
def reduce(exp):
 out=0
 # sorted n b^k n relations
 f=[t0,t1+t0**2/2,t2+t0*t1+t0**3/6,t3+t0*t2+t1**2/2+t0**2*t1/2+t0**4/24]
 for term in s.Add.make_args(s.expand(exp)):
  scales,ops=term.args_cnc()
  w="".join(str(v.as_base_exp()[0])*int(v.as_base_exp()[1]) for v in ops)
  if w.count("n")>1:
   gaps=w.split("n")
   scales.extend(f[len(x)] for x in gaps[1:-1])
   w=gaps[0]+"n"+gaps[-1]
  out+=s.prod(scales)*s.prod(n if v=="n" else b for v in w)
 return s.expand(out)
def read(w):
 for prefix in sorted(vals,key=len,reverse=True):
  if w.startswith(prefix):
   x=vals[prefix]
   for v in w[len(prefix):]:
    if v=='N': x=x*n
    if v=='n': x=n*x
    if v=='e': x=-t0*x
    if v=='b': x=b*x+(p-t0)/2*x-q*x.diff(p)
    if v=='r': raise ValueError
   return x
for z,t in ident.items():
 delta=read(z+'N')-sum(v*read(w) for w,v in t.items())
 print(z,reduce(delta))


# Second excerpt, sharing the marker definitions above.
from check_fifth_suffix import Suffix,letters
from math import comb
C=s.Rational
S=Suffix(5,5,4)
S.build(5)
letters["t"]=letters["x"]-letters["z"]
letters["c"]=-letters["Y"]
a=n-b
p3=s.Symbol("p3")
M,Md,Mt,Mc=s.symbols("M Md Mt Mc")
def op(h,u):
    v=u.subs(M,0)
    assert not v.has(Md,Mt,Mc)
    w=u.diff(M)
    if h=="l":return reduce(-t0*v)+w*Md
    if h=="t":
        j=b-n/2
        return reduce(j*v+v*j+p*v-2*q*v.diff(p))+w*Mt
    if h=="c":return reduce((n*v+v*n)/2)+w*Mc
    if h=="e":return reduce(op("t",u)-op("c",u))
def D(u,m):
    for _ in range(m):u=op("l",u)
    return u
def col(*data):return s.Matrix.vstack(*data)
def mark1(k,r):
    if not k:return {"r":1,"s":1,"y":2}[r]*s.S.One
    if r=="y":
        return reduce(sum(comb(k,i)*(b**i*a**(k-i)+a**i*b**(k-i)) for i in range(k+1)))
    coeffs=[t0,t1+t0**2/2,t2+t0*t1+t0**3/6,
               t3+t0*t2+t1**2/2+t0**2*t1/2+t0**4/24]
    x=sum(c*comb(k-1,j)*a**(k-j-1) for j,c in enumerate(coeffs[:k]))
    if r=="s":x=x.subs({b:n-b,t1:-t1,t3:-t3},simultaneous=True)
    return reduce(x)
def row(w):return S.read(w[::-1])
def linear():
    co=[]
    def get(w):return (row(w)*co[len(w)])[0]
    co.append(None)
    W=2*p2-p**2-4*q
    H=(p**3-3*p*p2+2*p3)/6
    for k in range(1,6):
        rows=[]
        vals=[]
        if k>=2:
            for h in 'ltc':
                rows.extend([S.left(k,h)[i,:] for i in range(S.dim[k-1])])
                vals.extend([op(h,x) for x in co[k-1]])
        for r in 'rsy':
            rows.append(row('l'*(k-1)+r))
            v=-mark1(k-1,r)/(2 if r=='y' else 1)
            for j in range(k-1):
                m=k-1-j
                v-=(-1)**m*comb(k-1,m)*D(get('l'*j+r),m)
            vals.append(reduce(v))
        if k==3:
            rows.append(row('yyy'))
            vals.append(-3*t0**2/4+q/2-W/4)
        if k==4:
            rows.append(row('yyyy'))
            vals.append(-t0**3/2+q*t0-t0*W/2+H-M)
        R=col(*rows)
        print('suffix',k,R.shape,R.rank(),flush=True)
        if k==5:break
        sel=R.T.rref()[1]
        v=s.Matrix(vals)
        g=R[sel,:].inv()*v[sel,:]
        co.append(g.applyfunc(reduce))
        for j,x in enumerate(R*co[-1]-v):
            if reduce(x):print("bad",k,j,reduce(x))
    # k is now 5. combine the desired 5-slot residual with lower terms
    target=row('llrlr')/2
    lower=0
    for i in range(5):
        u=4-i
        w="l"*i+"r"
        c=-4*C((-1)**u*comb(4,i),32)
        if u==0:target+=c*row(w)
        else:lower+=c*D(get(w),u)
        for j in range(4-i):
            u=3-i-j
            c=sum(C((-1)**u*comb(i+m,i)*comb(j+u-m,j),2**(1+i+m)) for m in range(u+1))
            for x,y,coef in (('r','r',-4),('r','y',2),('y','r',2)):
                w="l"*i+x+"l"*j+y
                if u==0:target+=coef*c*row(w)
                else:lower+=coef*c*D(get(w),u)
    piv=R.T.rref()[1]
    B=R[piv,:]
    cols=B.rref()[1]
    arow=target[:,cols]*B[:,cols].inv()
    assert arow*B==target
    kin=reduce(lower+(arow*s.Matrix(vals)[piv,:])[0])
    print("kin",kin,flush=True)
    return kin

def physical():
    W=2*p2-p**2-4*q
    H=(p**3-3*p*p2+2*p3)/6
    E1=[mark1(k,"r") for k in range(5)]
    E2=[v/2**k for k,v in enumerate(E1)]
    V=[sum(comb(k-1,j)*b**j*n*a**(k-1-j) for j in range(k)) for k in range(5)]
    Vrev=[sum(comb(k-1,j)*a**(k-1-j)*n*b**j for j in range(k)) for k in range(5)]
    k2=[reduce(-sum(E1[j]*E2[k-j] for j in range(k+1))/8) for k in range(5)]
    k1=[reduce(-E1[k]/2-sum(V[j]*E2[k-j]+E2[j]*Vrev[k-j] for j in range(k+1))/8)
                  for k in range(5)]
    def square_single(u,v,w):
        return reduce(u+2*op('e',v)+op('e',op('e',w))+(2*q-W)*w)
    ans= square_single(k1[4],k1[3],k1[2])
    ans+= 6*op('c',k2[3])+2*op('c',op('e',k2[2]))+2*op('e',op('c',k2[2]))
    ans+= E1[4]/2+op('l',E1[3])
    ans-= 4*(4*k2[4]+4*op('e',k2[3])+op('e',op('e',k2[2]))+(2*q-W)*k2[2])
    ans-= op('l',M-H)+op('c',M-H)
    return reduce(ans)
def expected():
    return reduce((t0*a+t1-t0**2/2)*(-a**2+p*a-q-(p**2-p2)/2-t0*a-t1+t0**2/2))
print("residue",reduce(linear()-physical()-expected()/2))
