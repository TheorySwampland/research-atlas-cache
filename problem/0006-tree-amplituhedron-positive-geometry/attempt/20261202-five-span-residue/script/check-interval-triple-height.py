"""Exact angular blowup and realization of the two off-sector pole branches."""
from itertools import combinations
from math import comb
import sympy as s

Q = s.Rational
t, u = s.symbols("t u")
K = s.Matrix([(-1)**i*comb(8,i) for i in range(9)])
T1,T2,T3,P,R,S = (2-48*t,2+120*t,2-420*t,1+28*t,2-8*t,1+t)
factors = (T1,T2,T3,P,S,R-u*P)
roots = (-Q(1,60),-Q(1,28),-1)
parts = [
    s.cancel(1/(s.diff(factors[i],t)*s.prod(f.subs(t,r)
               for j,f in enumerate(factors) if j != i)))
    for i,r in zip((1,3,4),roots)
]
at0 = [p.subs(u,0) for p in parts]
assert at0 == [Q(125,422912),-Q(343,3055104),Q(1,672246000)]
assert sum(at0) == Q(7658531,41781376000)
g = s.cancel(sum(parts)/u)
directions = (0,4,-Q(10,27),s.oo)
residues = [s.residue(g,u,k) if k != s.oo else
            s.residue(-g.subs(u,1/u)/u**2,u,0) for k in directions]
assert residues == [sum(at0),-at0[0],-at0[2],-at0[1]]
assert sum(residues) == 0

Z = s.eye(8).col_join(-K[:8,0].T)
assert K.T*Z == s.zeros(1,8)

def source(h7,h8,s7,s9,shift):
    C = s.Matrix([
        (1,0,0,0),(3,1,0,3),(2,2,0,4),(1,3,0,3),(0,1,0,0),
        (0,0,1,0),(0,0,h7,s7),(0,0,h8,2),(0,0,0,s9),
    ]).T
    return C+s.Matrix([0,0,0,1])*shift*K.T

def audit(C):
    minors = [C[:,I].det() for I in combinations(range(9),4)]
    assert min(minors) == 0
    assert C.rank() == (C*Z).rank() == 4
    return sum(1 for m in minors if m > 0)

assert audit(source(0,0,1,1,0)) == 40
t0 = -Q(1,120)
h = Q(1,1000)
k = h*Q(62,23)
CS = source(h,k,1,Q(1,120),t0)
assert CS[:,8] == s.zeros(4,1) and CS[2:4,6:8].det() == 0
assert audit(CS) > 0
assert audit(source(h,k/2,1,Q(1,120),t0+Q(1,10000))) > 0
CP = source(0,h,Q(7,30),1,t0)
assert CP[:,6] == s.zeros(4,1)
assert audit(CP) > 0
assert audit(source(h,h,Q(7,30),1,t0+Q(1,10000))) > 0
print("Four exact directional residues; genuine S-root and P-root angular facets verified.")
