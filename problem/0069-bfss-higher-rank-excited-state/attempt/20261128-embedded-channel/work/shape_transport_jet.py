#!/usr/bin/env python3
"""Exact finite Taylor certificate for an actual isosceles shape perturbation.

All coefficients are in Q(i,sqrt(2),sqrt(3)). There is no numerical
integration, spectral discretization, or sampling of a parameter.
See shape-transport-jet.md for the actual Hamilton equations, frame
convention, and the proof relating these identities to the orbit.
"""
import sympy as s
q=s.sqrt(3); q2=s.sqrt(2); q6=s.sqrt(6)
i2=s.eye(2);x=s.Matrix([[0,1],[1,0]]);z=s.diag(1,-1);j=s.Matrix([[0,1],[-1,0]])
g3=s.I*x;g4=s.I*z
G1=s.kronecker_product(z,i2);G2=s.kronecker_product(x,i2);G3=s.kronecker_product(j,g3);G4=s.kronecker_product(j,g4)
T=(s.kronecker_product(z,g4)-s.kronecker_product(x,g3))/2
S1=s.Matrix.vstack(i2,s.zeros(2)); S2=s.Matrix.vstack(i2/2,q*i2/2);S3=s.Matrix.vstack(i2/2,-q*i2/2)
K=s.diag(g4/2,-g4/4-q*g3/4,-g4/4+q*g3/4)
b=s.Matrix([[1,-s.Rational(1,4),-s.Rational(1,4)],[0,-q/4,q/4],[0,q/4,-q/4],[0,s.Rational(3,4),s.Rational(3,4)]])
B=s.kronecker_product(b,i2)
M=(-q*K).row_join(q2*B.T).col_join((-q2*B).row_join(-q*s.kronecker_product(i2,T)))
K1=s.diag(q6*g4,(-7*q6*g4+15*q2*g3)/8,(-7*q6*g4-15*q2*g3)/8)
T1=q6*(s.kronecker_product(z,g4)+s.kronecker_product(x,g3))
d=s.Matrix([[-1,s.Rational(1,4),s.Rational(1,4)],[0,-q/4,q/4],[0,-q/4,q/4],[0,s.Rational(3,4),s.Rational(3,4)]])
D=s.kronecker_product(d,i2)
M1=(-K1).row_join(D.T).col_join((-D).row_join(-s.kronecker_product(i2,T1)))
h=s.Matrix([-1,1,1])/q;w=s.Matrix([2,1,1])/q6
R=s.kronecker_product(h,i2).col_join(s.zeros(8,2));R1=s.kronecker_product(w,i2).col_join(s.zeros(8,2))
simp=lambda X:X.applyfunc(s.simplify)
A=q2*s.Matrix.hstack(S1,S2,S3); C=(q*G3/2).row_join(q*G4/2); L=A.row_join(C)
Lrad=s.zeros(4,6).row_join((G1/q2).row_join(-G2/q2))
Ldot=s.Matrix.hstack(S1,-S1,-S1).row_join((-q*G3/q2).row_join(q*G4/q2))
assert simp(M*Lrad.H-Ldot.H+Lrad.H*(q*T)) == s.zeros(14,4)
V0=[s.eye(14)]; V1=[s.zeros(14)]
nu2=s.Rational(21,2)
assert simp(M1*L.H+M*Ldot.H+nu2*Lrad.H
            +Ldot.H*(q*T)+L.H*T1) == s.zeros(14,4)
f=lambda n:s.S.Zero if n%2==0 else (-nu2)**((n-1)//2)
Z0=[]; Z1=[]
for n in range(5):
 if n:
  V0.append(simp(-V0[-1]*M))
  term=s.zeros(14)
  for k in range(n): term+=s.binomial(n-1,k)*V0[k]*f(n-1-k)*M1
  V1.append(simp(-V1[-1]*M-term))
 Z0.append(simp(V0[n]*R))
 term=s.zeros(14,2)
 for k in range(n+1):term+=s.binomial(n,k)*V0[k]*f(n-k)*R1
 Z1.append(simp(V1[n]*R+term))
Cyc=s.Matrix.hstack(*Z0[:4])

F1=simp(4*Z1[4]+33*Z1[2]+27*Z1[0])
F1_closed=simp((9*M1-4*M1*M**2-8*M*M1*M-12*M**2*M1)*R
               +(102*M-16*M**3)*R1)
assert F1 == F1_closed
Cyc=simp(s.Matrix.hstack(*Z0[:4]))
Pcyc=simp(Cyc*(Cyc.H*Cyc).inv()*Cyc.H)
Fperp=simp(F1-Pcyc*F1)
W=s.Matrix.vstack(
 2*q2*g4, q2*g4-q6*g3, q2*g4+q6*g3,
 -2*q*i2, 2*q*j, -2*q*j, -2*q*i2
)
assert simp(Fperp-s.Rational(153,8)*W) == s.zeros(14,2)
assert simp(W.H*W) == 72*i2
assert simp(L*F1) == s.zeros(4,2)
assert simp(Fperp.H*Fperp) == s.Rational(210681,8)*i2
assert simp(M*W-W*(q*g4/2)) == s.zeros(14,2)

# Horizontal residual frame. Its connection is delta*f(t)*ar+O(delta^2).
ar=simp(-(R1.H*M*R+R.H*M*R1+R.H*M1*R))
assert ar == -3*q6*g4/4
ff=lambda n:s.S.Zero if n<2 or n%2 else (-nu2)**((n-2)//2)
ZH1=[]
for n in range(5):
 cor=s.zeros(14,2)
 for k in range(n+1):
  cor+=s.binomial(n,k)*Z0[k]*ff(n-k)*ar
 ZH1.append(simp(Z1[n]-cor))
gram04=simp(Z0[0].H*ZH1[4]+ZH1[0].H*Z0[4])
gram13=simp(Z0[1].H*ZH1[3]+ZH1[1].H*Z0[3])
assert gram04 == 9*q6*g4/2
assert gram13 == -9*q6*g4/4

print("Exact source/charge, new-direction, and horizontal-Gram identities hold.")
print("new-direction Gram = (210681/8) I2")
print("horizontal fourth jet = (9 sqrt(6)/2) g4")

