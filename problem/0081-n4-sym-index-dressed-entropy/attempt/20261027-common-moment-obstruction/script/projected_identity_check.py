#!/usr/bin/env python3
"""Exact finite-fixture regression for the projected-contour identities.

These rational checks catch normalization/sign errors; they do not replace
any general analytic theorem or infinite-tail certificate.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(a,s): return (a[0]*s,a[1]*s)
def conj(a): return (a[0],-a[1])
def power(a,m):
    if m<0: return power(conj(a),-m)
    out=(F(1),F(0))
    for _ in range(m): out=mul(out,a)
    return out

def total(items):
    out=(F(0),F(0))
    for a in items: out=add(out,a)
    return out


def check():
    cases=0
    for N in range(2,8):
        node=[(F(49-j*j,49+j*j),F(14*j,49+j*j)) for j in range(-2,N-2)]
        M=5
        source=[None]+[(F(3-m,2*m+1),F((-1)**m*(m+2),3*m+1)) for m in range(1,M+1)]
        b=[F(0)]+[s[1] for s in source[1:]]+[F(0)]
        z={m:scale(total(power(x,m) for x in node),F(1,N)) for m in range(-M-1,M+2)}
        r2=mul(z[1],conj(z[1]))[0]
        h=[mul(x,conj(z[1]))[1] for x in node]
        assert sum(h)==0
        R=(r2-mul(power(conj(z[1]),2),z[2])[0])/2
        assert sum(v*v for v in h)/N==R
        D=total(scale(sub(mul(z[m],z[1-m]),mul(conj(z[m]),z[1+m])),b[m]) for m in range(1,M+1))
        Dtel=add(scale(z[1],b[1]),total(scale(mul(conj(z[m]),z[m+1]),b[m+1]-b[m]) for m in range(1,M+1)))
        assert D==Dtel
        T=mul(conj(z[1]),D)[0]
        deriv=total(scale(mul(source[m],power(mul(node[j],conj(node[k])),m)),-(h[j]-h[k]))
                    for m in range(1,M+1) for j in range(N) for k in range(N))
        assert deriv[0]==N*N*T
        assert sum((h[j]-h[k])**2 for j in range(N) for k in range(N))==2*N*N*R
        # Exact off-diagonal Haar chord quotient, including diagonal correction.
        haar=F(0)
        for j in range(N):
            for k in range(j):
                delta=sub(node[j],node[k]);chord=mul(delta,conj(delta))[0]
                assert chord>0
                haar+=(h[j]-h[k])**2/chord
        diagonal=sum(mul(x,conj(z[1]))[0]**2 for x in node)
        assert haar==N*N*(r2+r2*r2)/4-diagonal/2
        H=[]
        for j in range(N):
            row=[]
            for k in range(N):
                value=-mul(node[j],conj(node[k]))[0]/N if j!=k else sum(mul(node[j],conj(node[l]))[0] for l in range(N) if l!=j)/N
                row.append(value)
            assert sum(row)==0 and sum(abs(x) for x in row)<=2
            H.append(row)
        assert all(H[j][k]==H[k][j] for j in range(N) for k in range(N))
        cases+=1
    return {'status':'PASS','arithmetic':'exact Gaussian rational arithmetic',
            'case_count':cases,'rank_range':[2,7],'source_mode_count':5,
            'check':['determinant-preserving mean-zero displacement','telescoped full finite-source D1',
                     'sign and N-squared normalization of the first source variation',
                     'pair-variance second-order normalization','Haar chord distortion with diagonal term',
                     'real symmetric Jacobian, zero row sum, row norm at most two'],
            'scope':'Finite-fixture regression, not a replacement for the analytic all-mode proof.'}


if __name__=='__main__':
    out=check()
    path=Path(__file__).resolve().parents[1]/'output/projected-identity-check.json'
    path.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
