"""Exact Bernstein certificate for 2 + t*dE_4(s,t)/dt >= 0, 0<s<=t<1.

Standard-library Gaussian-integer and rational arithmetic. A failed positivity
or reconstruction check raises AssertionError rather than publishing a PASS.
"""
from fractions import Fraction as F
from math import comb, lcm
from pathlib import Path
import argparse, json

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--constant',type=int,default=2)
parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'))
args=parser.parse_args()

class GI:
    """Gaussian integer; no floating arithmetic occurs in the certificate."""
    __slots__=('a','b')
    def __init__(self,a=0,b=0):
        assert isinstance(a,int) and isinstance(b,int)
        self.a,self.b=a,b
    @staticmethod
    def coerce(z):return z if isinstance(z,GI) else GI(z)
    def __add__(self,z):
        z=GI.coerce(z);return GI(self.a+z.a,self.b+z.b)
    __radd__=__add__
    def __neg__(self):return GI(-self.a,-self.b)
    def __sub__(self,z):return self+-GI.coerce(z)
    def __rsub__(self,z):return GI.coerce(z)+-self
    def __mul__(self,z):
        z=GI.coerce(z);return GI(self.a*z.a-self.b*z.b,self.a*z.b+self.b*z.a)
    __rmul__=__mul__
    def __pow__(self,n):
        if n<0:
            assert self.a*self.a+self.b*self.b==1
            return self.conjugate()**(-n)
        z=GI(1)
        for _ in range(n):z=z*self
        return z
    def conjugate(self):return GI(self.a,-self.b)
    def __eq__(self,z):
        z=GI.coerce(z);return self.a==z.a and self.b==z.b
    def __repr__(self):return f'GI({self.a},{self.b})'

def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def add(a,b):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a):c[i]+=x
    for i,x in enumerate(b):c[i]+=x
    return trim(c)
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return trim(c)
def scale(a,c):return trim([c*x for x in a])
def power(a,n):
    b=[1]
    for _ in range(n):b=mul(b,a)
    return b
def div(a,b):
    r=list(map(F,trim(a)));b=list(map(F,trim(b)))
    q=[F(0)]*max(1,(len(r)-len(b)+1))
    while len(r)>=len(b) and any(r):
        j=len(r)-len(b);c=r[-1]/b[-1];q[j]+=c
        for i,x in enumerate(b):r[i+j]-=c*x
        r=trim(r)
    return trim(q),trim(r)
def exact(a,b):
    q,r=div(a,b)
    assert not any(r)
    return q
def pgcd(a,b):
    while any(b):a,b=b,div(a,b)[1]
    return scale(a,1/F(a[-1]))
def integer(a):
    den=lcm(*(F(x).denominator for x in a))
    return [int(x*den) for x in a],den
def real(a):
    return [GI.coerce(z).a for z in a]
def conj(a):return [GI.coerce(z).conjugate() for z in a]

D=[1,0,1];P=[0,GI(0,1),2,GI(0,-1)]
# The physical spin fugacity is P(s)/D(s)=is(1-is)/(1+is).
assert real(mul(P,conj(P))) == [0,0] + power(D,2)
mode=[]
for m in range(1,5):
    B=GI(0,-1)**m;V=add(power(D,m),scale(power(P,m),-1))
    CV2=power(conj(V),2)
    Q=real(power(mul(V,conj(V)),2))
    C=mul(power(P,2*m),CV2);H=mul(power(D,2*m),CV2)
    ns={-2*m:real(scale(C,-2*B**-2)),
        -m:real(scale(C,2*B**-1)),
        m:real(scale(H,2*B)),
        2*m:real(scale(H,-2*B**2))}
    common=Q
    for a in ns.values():common=pgcd(common,a)
    q=exact(Q,common);ns={k:exact(a,common) for k,a in ns.items()}
    print('mode',m,'reduced denominator degree',len(q)-1,flush=True)
    mode.append((F(comb(8,4-m),70)**2,q,ns))

Q=[F(1)]
for _,q,_ in mode:Q=mul(Q,exact(q,pgcd(Q,q)))
ns={8:scale(Q,args.constant)}
for w,q,a in mode:
    z=exact(Q,q)
    for k,n in a.items():ns[8+k]=add(ns.get(8+k,[0]),scale(mul(z,n),w))
common=Q
for n in ns.values():common=pgcd(common,n)
Q=exact(Q,common);ns={k:exact(n,common) for k,n in ns.items()}
# Clear a shared denominator in all numerator coefficients.
den=lcm(*(x.denominator for n in ns.values() for x in n))
ns={k:[int(x*den) for x in n] for k,n in ns.items()}
print('full numerator deg s,t',max(map(len,ns.values()))-1,max(ns),flush=True)

# Substitute t=s+(1-s)*v; the polynomial becomes a polynomial on [0,1]^2.
nv={}
for k,n in ns.items():
    for j in range(k+1):
        a=mul(n,scale(power([1,-1],j),comb(k,j)))
        a=[0]*(k-j)+a
        nv[j]=add(nv.get(j,[0]),a)
# Cancel shared endpoint powers in s; these have known nonnegative signs.
factors=[]
for factor,label in [([0,1],'s'),([1,-1],'1-s'),([1,1],'1+s'),([1,0,1],'1+s^2')]:
    count=0
    while all(not any(div(a,factor)[1]) for a in nv.values()):
        nv={k:exact(a,factor) for k,a in nv.items()};count+=1
    factors.append((label,count))
print('canceled factors',factors,flush=True)
ds=max(map(len,nv.values()))-1;dv=max(nv)
# Power to Bernstein coefficient conversion, exact rationals.
bs={j:[sum(F(comb(i,k),comb(ds,k))*a[k] for k in range(min(i,len(a)-1)+1)) for i in range(ds+1)] for j,a in nv.items()}
bc=[[sum(F(comb(j,k),comb(dv,k))*bs.get(k,[0]*(ds+1))[i] for k in range(j+1)) for j in range(dv+1)] for i in range(ds+1)]
# Independent inverse binomial transforms verify both basis conversions.
for j,a in nv.items():
    for k in range(ds+1):
        reconstructed=comb(ds,k)*sum((-1)**(k-i)*comb(k,i)*bs[j][i] for i in range(k+1))
        assert reconstructed==(a[k] if k<len(a) else 0)
for i in range(ds+1):
    for k in range(dv+1):
        reconstructed=comb(dv,k)*sum((-1)**(k-j)*comb(k,j)*bc[i][j] for j in range(k+1))
        assert reconstructed==bs.get(k,[0]*(ds+1))[i]
neg=[(i,j) for i in range(ds+1) for j in range(dv+1) if bc[i][j]<0]
denominator_sample=sum(x/F(2)**i for i,x in enumerate(Q))
assert denominator_sample>0
assert not neg, 'The requested polynomial has a negative Bernstein coefficient'
print('Bernstein degree',ds,dv,'negative count',len(neg),'minimum',str(min(map(min,bc))),flush=True)
out={'status':'PASS','constant':args.constant,'degree':[ds,dv],'negative_count':len(neg),'zero_count':sum(x==0 for a in bc for x in a),'positive_count':sum(x>0 for a in bc for x in a),'basis_reconstruction':'PASS','canceled_factors':factors,'numerator_common_denominator':den,'power_coefficient':{str(k):[str(x) for x in a] for k,a in nv.items()},'denominator_polynomial':[str(x) for x in Q],'denominator_value_at_half':str(denominator_sample)}
args.output.parent.mkdir(parents=True,exist_ok=True)
with args.output.open('w',encoding='utf-8') as f:
    json.dump(out,f,indent=2)
    f.write('\n')
print('PASS: all decisions used Gaussian integers and exact rational arithmetic.')

