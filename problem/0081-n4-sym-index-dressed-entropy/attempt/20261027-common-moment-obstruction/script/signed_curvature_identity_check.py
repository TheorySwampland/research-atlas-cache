#!/usr/bin/env python3
"""Exact Gaussian-rational regression of source sign, Hessian and smoothing.

Finite fixtures test the derived identities, not the general proof or physical
phase box. No trigonometric floating evaluation is used.
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib, json


def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def scale(x,t):return x[0]*t,x[1]*t
def conj(x):return x[0],-x[1]
def norm2(x):return x[0]*x[0]+x[1]*x[1]
def power(x,n):
    if n<0:return power(conj(x),-n)
    out=(Q(1),Q(0))
    for _ in range(n):out=mul(out,x)
    return out
ZERO=(Q(0),Q(0))


def moments(nodes,weights,limit):
    return [tuple(sum((weights[j]*power(z,m)[k] for j,z in enumerate(nodes)),Q(0)) for k in (0,1)) for m in range(limit+1)]


def check(nodes,weight,A,b):
    M=len(A)-1
    z=moments(nodes,weight,M+4)
    def Z(n):return z[n] if n>=0 else conj(z[-n])
    h=[mul(w,conj(z[1]))[1] for w in nodes]
    assert sum((x*w for x,w in zip(h,weight)),Q(0))==0
    Tpair=Q(0);Kpair=Q(0)
    for i,w in enumerate(nodes):
        for j,v in enumerate(nodes):
            x=mul(w,conj(v));diff=h[i]-h[j];p=weight[i]*weight[j]
            for m in range(1,M+1):
                phase=power(x,m)
                Tpair+=p*b[m]*phase[1]*diff
                Kpair+=p*m*A[m]*phase[0]*diff*diff/2
    D=ZERO;K=Q(0)
    for m in range(1,M+1):
        D=add(D,scale(sub(mul(Z(m),Z(1-m)),mul(conj(Z(m)),Z(1+m))),b[m]))
        hmoment=mul((Q(0),Q(-1,2)),sub(mul(conj(z[1]),Z(m+1)),mul(z[1],Z(m-1))))
        h2moment=sub(scale(Z(m),norm2(z[1])/2),
                    scale(add(mul(power(conj(z[1]),2),Z(m+2)),mul(power(z[1],2),Z(m-2))),Q(1,4)))
        K+=m*A[m]*(mul(h2moment,conj(Z(m)))[0]-norm2(hmoment))
    assert Tpair==mul(conj(z[1]),D)[0]
    assert Kpair==K
    # Generic exact Poisson multiplier; the bound is valid for any 0<s<1.
    t=Q(3,5);s=t*t
    zz=[scale(v,t**m) for m,v in enumerate(z)]
    def kval(v):
        def w(n):return v[n] if n>=0 else conj(v[-n])
        out=Q(0)
        for m in range(1,M+1):
            hm=mul((Q(0),Q(-1,2)),sub(mul(conj(v[1]),w(m+1)),mul(v[1],w(m-1))))
            h2=sub(scale(w(m),norm2(v[1])/2),scale(add(mul(power(conj(v[1]),2),w(m+2)),mul(power(v[1],2),w(m-2))),Q(1,4)))
            out+=m*A[m]*(mul(h2,conj(w(m)))[0]-norm2(hm))
        return out
    CK=sum((m*abs(A[m])*(2*m+2) for m in range(1,M+1)),Q(0))+abs(A[1])/4
    assert abs(K-kval(zz))<=(1-s)*CK
    if z[1][1]==0:
        r=z[1][0]
        a=[Q(0)]+[m*A[m] for m in range(1,M+1)]+[Q(0)]*5
        J=-a[1]+(a[1]-a[2])*r*r+(2*a[1]-a[2])*z[2][0]+(2*a[2]-a[1]-a[3])*r*z[3][0]
        for n in range(2,M+3):
            J+=(2*a[n]-a[n-1]-a[n+1])*norm2(z[n])
            J+=(2*a[n+1]-a[n]-a[n+2])*mul(conj(z[n]),z[n+2])[0]
        assert K==r*r*J/4
        return True
    return False


def main():
    nodes=[(Q(1),Q(0)),(Q(3,5),Q(4,5)),(Q(-5,13),Q(-12,13)),
           (Q(7,25),Q(24,25)),(Q(8,17),Q(-15,17)),(Q(-20,29),Q(21,29)),
           (Q(-12,37),Q(-35,37)),(Q(9,41),Q(40,41))]
    for z in nodes:assert norm2(z)==1
    count=0;aligned=0
    for N in range(3,9):
        for M in (1,2,3,5,8):
            A=[Q(0)]+[Q((-1)**m*(m+3),7*m+5) for m in range(1,M+1)]
            b=[Q(0)]+[Q((-1)**(m+1)*(2*m+1),5*m+3) for m in range(1,M+1)]
            w=[Q(1,N)]*N
            aligned+=check(nodes[:N],w,A,b);count+=1
            pos=sum((z[1] for z in nodes[:N] if z[1]>0),Q(0))
            neg=-sum((z[1] for z in nodes[:N] if z[1]<0),Q(0))
            w=[pos/neg if z[1]<0 else Q(1) for z in nodes[:N]]
            total=sum(w);w=[x/total for x in w]
            assert sum((x*z[1] for x,z in zip(w,nodes[:N])),Q(0))==0
            aligned+=check(nodes[:N],w,A,b);count+=1
    assert count==60 and aligned>=30
    data=Path(__file__).read_bytes()
    result={'status':'PASS','arithmetic':'exact Gaussian-rational operations',
            'fixture_count':count,'real_first_moment_fixture_count':aligned,
            'checks':['zero mean displacement','first-variation sign','second-variation factor',
                      'signed distance-two Hessian identity','Poisson smoothing bound'],
            'verifier_git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest(),
            'scope':'Finite algebra regression, not a replacement for the general proof or phase certificate.'}
    target=Path(__file__).resolve().parents[1]/'output/signed-curvature-identity-check.json'
    target.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))


if __name__=='__main__':main()
