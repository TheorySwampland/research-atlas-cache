"""Direct rational two-sheet spin sum and exact pinned SW transfer on four sites."""
from fractions import Fraction as F
from itertools import product

nodes=range(4)
edges=((0,1,1),(1,2,2),(2,3,1),(0,2,1))
vertical={0:2,3:1}
mass=(1,3,2,1)
spins=tuple(product((-1,1),repeat=4))
bonds=tuple(product((0,1),repeat=len(edges)))
def weight(s):
    value=1
    for u,v,b in edges:
        if s[u]==s[v]: value*=1+b
    return value
def mag(s): return sum(a*b for a,b in zip(mass,s))
def joint(s,links):
    val=1
    for op,(u,v,b) in zip(links,edges):
        if op and s[u]!=s[v]:return 0
        if op:val*=b
    return val
def roots(links):
    groups=list(nodes)
    for op,(u,v,_) in zip(links,edges):
        if op:
            a,b=groups[u],groups[v];groups=[a if c==b else c for c in groups]
    return groups
def dot(p,values):return sum(a*b for a,b in zip(p,values))
def verify(pins):
    state=[s for s in spins if all(s[u]==v for u,v in pins.items())]
    joint_weight={m:[joint(s,m) for s in state] for m in bonds}
    edge=[m for m in bonds if any(joint_weight[m])]
    js=[[F(a) for a in joint_weight[m]] for m in edge]
    bond_weight=[sum(row) for row in js]
    spin_weight=list(map(sum,zip(*js)));z=sum(bond_weight)
    assert spin_weight==[weight(s) for s in state]
    bond_law=[v/z for v in bond_weight]
    spin_law=[v/z for v in spin_weight]
    lower=[]; observable=[]
    for m,row in zip(edge,js):
        root=roots(m); sign={root[u]:v for u,v in pins.items()}
        cluster={r:sum(mass[u] for u in nodes if root[u]==r) for r in set(root)}
        lower.append(sum(y*y for r,y in cluster.items() if r not in sign))
        observable.append(sum(y*sign[r] for r,y in cluster.items() if r in sign))
        supported=[s for s,w in zip(state,row) if w]
        assert F(sum(map(mag,supported)),len(supported))==observable[-1]
    pure=dot(bond_law,lower)
    mean=dot(bond_law,observable)
    mixed=dot(bond_law,[v*v for v in observable])-mean*mean
    true=dot(spin_law,[mag(s)**2 for s in state])-dot(spin_law,[mag(s) for s in state])**2
    assert pure+mixed==true
    value=observable.copy();previous=0;credit={}
    for k in range(1,9):
        spin_mean=[sum(row[i]*y for row,y in zip(js,value))/spin_weight[i] for i in range(len(state))]
        value=[dot(row,spin_mean)/w for row,w in zip(js,bond_weight)]
        change=sum(p*y*(y-v) for p,y,v in zip(bond_law,observable,value))
        assert previous<=change<=mixed
        if k in (1,2,4,8):credit[k]=change
        previous=change
    return z,true,pure,mixed,credit

direct_z=direct_d=0
for s,t in product(spins,repeat=2):
    w=weight(s)*weight(t)
    for u,b in vertical.items():
        if s[u]==t[u]:w*=1+b
    direct_z+=w;direct_d+=w*F((mag(s)-mag(t))**2,2)
total=delta=pure=mixed=F(0)
credit={k:F(0) for k in (1,2,4,8)}
for marks in product((-1,0,1),repeat=len(vertical)):
    pins={u:x for u,x in zip(vertical,marks) if x}
    z,d,b,m,c=verify(pins)
    w=z*z
    for u in pins:w*=vertical[u]
    total+=w;delta+=w*d;pure+=w*b;mixed+=w*m
    for k in credit:credit[k]+=w*c[k]
assert total==direct_z and delta==direct_d==pure+mixed
assert 0<credit[1]<credit[2]<credit[4]<credit[8]<mixed
print("direct M-N",delta/total,"pure",pure/total,"mixed",mixed/total)
print("credits",*(f"{float(credit[k]/total):.9f}" for k in credit))

# Check the independent-pin elimination and its Walsh truncation for each pair
# of horizontal FK partitions. No Ising assumption is used in this algebra.
from math import prod
def partitions(v):
    if not v:
        yield ()
    else:
        a,*rest=v
        for blocks in partitions(rest):
            yield (frozenset((a,)),)+blocks
            for i,C in enumerate(blocks):
                yield blocks[:i]+(C|{a},)+blocks[i+1:]
B=frozenset(range(4))
p=(F(1,3),F(2,3),F(1,2),F(3,4))
sub=[frozenset(i for i in nodes if bits>>i&1) for bits in range(16)]
probs={P:prod(p[i] if i in P else 1-p[i] for i in B) for P in sub}
def escape(C):return prod(1-p[i] for i in C)
def weight_mass(C):return sum(mass[i] for i in C)
def L(part,I):return sum(weight_mass(C)*escape(C) for C in part if I<=C)
def unpinned(part,P):return sum(weight_mass(C) for C in part if not C&P)
count=0
for left,right in product(partitions(list(nodes)),repeat=2):
    exact=sum(prob*(unpinned(left,P)-unpinned(right,P))**2 for P,prob in probs.items())
    gains=[prod(p[i]/(1-p[i]) for i in I)*(L(left,I)-L(right,I))**2 for I in sub]
    assert exact==sum(gains) and min(gains)>=0
    for C in left:
        for m in range(4):
            tail=escape(C)*sum(prob for P,prob in probs.items() if len(P&C)>m)
            assert tail<=F(1,2)**(m+1)
    count+=1
print(count,"paired horizontal partitions, 16 pin reports each, exact Parseval and tail")
