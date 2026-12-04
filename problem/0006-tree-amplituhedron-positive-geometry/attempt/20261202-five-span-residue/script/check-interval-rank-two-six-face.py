"""Exact resolved rank-two and exterior 678 corner replay."""
from itertools import combinations
from math import comb

import sympy as s

K=s.Matrix([(-1)**i*comb(8,i) for i in range(9)])
Z=s.eye(8).col_join(-K[:8,0].T)
B=s.Matrix([[2,-1,0],[-1,2,-1],[0,-1,2]])
edges=[{j,(j+1)%9} for j in range(9)]
physical={''.join(str(j+1) for j in sorted(E|F))
          for E,F in combinations(edges,2) if not E&F}
base=set("1234 1245 2345 6789".split())
inputs=[(0,0,0,0),(0,2,2,-1),(2,0,2,-1),(2,2,0,-1),
        (1,2,2,1),(2,1,2,1),(2,2,1,1),(3,3,3,1)]
extra=[None,{"5678","5689"},{"1679","1789"},{"1569"},
       {"4589"},{"1289"},{"1239","1349","1459"},set()]
counts=[30,84,84,86,86,86,70,90]
for k,iv in enumerate(inputs):
    a,b,U,L=[s.Rational(j,1000) for j in iv]
    r=max(0,L)
    assert r<=min(a,b,U)
    d=B.inv()*s.Matrix([48*a,0,420*b])
    C=s.Matrix([
        (1,3,2,1,0,0,0,0,0),
        (0,1,2,3,1,0,0,0,0),
        (0,0,0,0,0,1,1,1,1),
        (0,*list(d),0,0,-84*L,-84*L+36*U,1)
    ])+s.Matrix([0,0,0,1])*r*K.T
    minors=[C[:,I].det() for I in combinations(range(9),4)]
    assert min(minors)==0 and sum(1 for m in minors if m>0)==counts[k]
    assert C.rank()==(C*Z).rank()==4
    aug=C.col_join(K.T)
    zeros={w for w in physical
           if aug[:,[i for i in range(9) if str(i+1) not in w]].det()==0}
    if extra[k] is not None:
        assert zeros==base|extra[k], (k,zeros)
    else:
        assert base<=zeros and C[:,:5].rank()==2 and C[:,5:8].rank()==1

q=s.symbols("a b U")
L=s.Symbol("L")
g=(1/s.prod(j-L for j in q)-1/s.prod(q))/L
assert s.fraction(s.cancel(g))[1].subs(L,0)!=0
for i,normal in enumerate(q):
    other=[j for j in q if j!=normal]
    first=s.cancel(s.cancel(normal*g).subs(normal,0))
    second=s.cancel(s.cancel((normal-L)*g).subs(normal,L))
    assert first==-1/(L*s.prod(other))
    assert s.cancel(second-1/(L*s.prod(j-L for j in other)))==0
print("Eight source and projected fixtures, six physical zero lists, and six unit residues verified.")
