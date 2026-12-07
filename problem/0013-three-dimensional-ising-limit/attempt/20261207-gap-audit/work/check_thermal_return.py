"""Rational verification on a five-bond physical spin-domain graph."""
from fractions import Fraction as F
from itertools import product
from math import prod

p=F(2,5); n=5; nodes=range(4); edges=((0,1),(1,2),(2,3),(0,2),(1,3))
mass=(F(1,6),F(1,3),F(1,4),F(1,4)); escape=(F(1,2),1,1,F(1,3))
states=list(product((0,1),repeat=n))
def law(bits,probabilities):
    return prod(q if bit else 1-q for bit,q in zip(bits,probabilities))
def observe(bits):
    group=list(nodes)
    for op,(u,v) in zip(bits,edges):
        if op:
            a,b=group[u],group[v];group=[a if c==b else c for c in group]
    return sum(sum(mass[i] for i in nodes if group[i]==r)*prod(escape[i] for i in nodes if group[i]==r)
               for r in set(group))
pi={x:law(x,[p]*n) for x in states}
value={x:observe(x) for x in states}
mean=sum(pi[x]*value[x] for x in states)
v=sum(pi[x]*(value[x]-mean)**2 for x in states)
def spectrum():
    energies={}
    for I in states:
        inside=[i for i,x in enumerate(I) if x]
        if not inside:continue
        raw=sum(pi[x]*value[x]*prod(x[i]-p for i in inside) for x in states)
        energies[tuple(inside)]=raw**2/(p*(1-p))**len(inside)
    return energies
energy=spectrum();assert sum(energy.values())==v
# Fixed nontrivial stage allocation. Conditional expectation on a prefix or on prefix plus one new bond.
levels=(0,1,2,1,2)
def projection(x,indices):
    allowed=[z for z in states if all(z[i]==x[i] for i in indices)]
    return sum(pi[z]*value[z] for z in allowed)/sum(pi[z] for z in allowed)
def score(x):
    h=0
    for lev in sorted(set(levels)):
        previous=[i for i,l in enumerate(levels) if l<lev]
        anchor=projection(x,previous)
        for e,l in enumerate(levels):
            if l==lev:h+=projection(x,previous+[e])-anchor
    return h
H={x:score(x) for x in states}
a=sum(pi[x]*H[x]**2 for x in states)
assert sum(pi[x]*H[x] for x in states)==0
assert a==sum(pi[x]*H[x]*(value[x]-mean) for x in states)
assert a==sum(w for I,w in energy.items() if sum(levels[i]==max(levels[j] for j in I) for i in I)==1)
# Any common positive scale is allowed in the pair of likelihoods.
plus={x:1+max(0,H[x]) for x in states}
minus={x:1+max(0,-H[x]) for x in states}
z=sum(pi[x]*plus[x] for x in states)
assert z==sum(pi[x]*minus[x] for x in states)
dp={x:(plus[x]-minus[x])/z for x in states}
assert sum(pi[x]*value[x]*dp[x] for x in states)**2==a*sum(pi[x]*dp[x]**2 for x in states)
for weight in (plus,minus):
    for x in states:
        by_chain=F(1)
        for j in range(n):
            num=sum(pi[y]*weight[y] for y in states if y[:j+1]==x[:j+1])
            den=sum(pi[y]*weight[y] for y in states if y[:j]==x[:j])
            by_chain*=num/den
        assert by_chain==pi[x]*weight[x]/z
# Random dyadic labels: exact unique-last chance for each original subset.
stage_p=(F(1,2),F(1,4),F(1,8),F(1,8))
for k in range(1,n+1):
    direct=sum(prod(stage_p[j] for j in idx) for idx in product(range(4),repeat=k) if idx.count(max(idx))==1)
    analytic=sum(k*q*sum(stage_p[:j])**(k-1) for j,q in enumerate(stage_p))
    assert direct==analytic>=F(1,2)*F(7,8)**k
# Inhomogeneous symmetric finite probabilities for the fixed initial graph.
d=(F(1,20),F(1,25),F(1,36),F(1,42),F(1,60))
diff={x:(law(x,[p+e for e in d])-law(x,[p-e for e in d]))/pi[x] for x in states}
cost=sum(pi[x]*diff[x]**2 for x in states)
u2=[z*z/(p*(1-p)) for z in d]
assert cost==2*(prod(1+z for z in u2)-prod(1-z for z in u2))
assert sum(pi[x]*value[x]*diff[x] for x in states)**2<=v*cost
print("5 bonds, 32 original configurations; variance",v,"three-stage return",a)

# Four-source switching cap on an actual ferromagnetic Ising donor, summed with all repeated sites.
# Use bonds with rational exp(-2J), common spin-normalization cancels.
sites=range(5)
donor_edges=((0,1,F(1,2)),(1,2,F(1,3)),(2,3,F(2,5)),(0,3,F(1,4)),(3,4,F(1,2)))
spins=list(product((-1,1),repeat=len(sites)))
magnetic=(F(1,11),F(2,11),F(4,11),F(3,11),F(1,11))
law_spin={s:prod(1 if s[u]==s[v] else t for u,v,t in donor_edges) for s in spins}
Z=sum(law_spin.values())
def correlation(indices):
    return sum(weight*prod(s[j] for j in indices) for s,weight in law_spin.items())/Z
def magnet(s):
    return sum(w*x for w,x in zip(magnetic,s))
g={(x,y):correlation((x,y)) for x,y in product(sites,repeat=2)}
var=sum(law_spin[s]*magnet(s)**2 for s in spins)/Z
m4=sum(law_spin[s]*magnet(s)**4 for s in spins)/Z
deficit=3*var**2-m4
separation=F(0)
near=F(0)
far=F(0)
M=sum(w for w in magnetic)
endpoint={x:magnetic[x]*sum(magnetic[y]*g[x,y] for y in sites) for x in sites}
assert sum(endpoint.values())==var
for x,y,z,t in product(sites,repeat=4):
    P=g[x,y]*g[z,t]
    Q=g[x,z]*g[y,t]
    R=g[x,t]*g[y,z]
    connected=P+Q+R-correlation((x,y,z,t))
    weight=magnetic[x]*magnetic[y]*magnetic[z]*magnetic[t]
    assert 0<=connected<=2*min(P,Q,R)
    if abs(x-z)<=1:
        near+=2*weight*P
    else:
        far+=2*weight*Q
    separation+=weight*connected
assert separation==deficit<=near+far
assert near==2*sum(endpoint[x]*endpoint[z] for x,z in product(sites,repeat=2) if abs(x-z)<=1)
assert far==2*var*sum(magnetic[x]*magnetic[z]*g[x,z] for x,z in product(sites,repeat=2) if abs(x-z)>1)
# Geometric mean cap equals trace of the entrywise square-root kernel to the fourth power.
from math import sqrt
A={(x,z):sqrt(float(magnetic[x]*magnetic[z]*g[x,z]/var)) for x,z in product(sites,repeat=2)}
trace4=sum(A[x,y]*A[y,t]*A[t,z]*A[z,x] for x,y,z,t in product(sites,repeat=4))
assert float(deficit/(2*var**2))<=trace4<=1+1e-14
print("5-spin ferromagnetic donor; all 625 ordered source tuples satisfy collision caps")
