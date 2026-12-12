# /// script
# dependencies = ["networkx==3.7", "python-flint==0.9.0"]
# ///
"""Symbolic Hodge-line tests on completed graphs."""
import networkx as nx
import flint
from collections import Counter
from itertools import combinations
import subprocess



def forests(C,u,v):
    K=C.copy()
    K.remove_nodes_from([u,v])
    T=sorted(set(C[v])-{u})
    assert len(T)==3
    E=sorted(tuple(sorted(e)) for e in K.edges())
    m=len(K)
    r=len(E)
    R=flint.fmpz_mpoly_ctx.get(tuple('x'+str(i) for i in range(r)))
    rows=[dict() for _ in range(4)]
    W=[*sorted(K.nodes)]
    es=[(W.index(i),W.index(j)) for i,j in E]
    for b in (1,2):
        for S in combinations(range(r),m-b):
            par=list(range(m))
            for i in S:
                l,k=es[i]
                while par[l]!=l:l=par[l]
                while par[k]!=k:k=par[k]
                if l==k:break
                par[l]=k
            else:
                h=0
                if b==2:
                    seen=[]
                    for t in T:
                        j=W.index(t)
                        while par[j]!=j:j=par[j]
                        seen.append(j)
                    if len(set(seen))<2:continue
                    h=1+next(j for j in range(3) if seen.count(seen[j])==1)
                rows[h][tuple(int(i not in S) for i in range(r))]=1
    return [R.from_dict(f) for f in rows]


def simplify(factors,R,active):
    parts=[]
    for f in factors:
        if not f:return 'drop'
        scalar,factors=f.factor()
        test=f.context().constant(scalar)
        for p,e in factors:
            test=test*p**int(e)
        assert test==f
        for p,e in factors:
            if e!=1 or any(p==other for other in parts):
                return 'drop'
            parts.append(p)
    if not active:return 'line'
    if sum(int(p.total_degree()) for p in parts)!=len(active):
        raise ValueError('degree')
    if any(not any(p.degrees()[j] for p in parts) for j in active):
        return 'drop'
    return parts


def eliminate(F,j):
    D=[p for p in F if p.degrees()[j]]
    others=[p for p in F if not p.degrees()[j]]
    if len(D)==1 and D[0].degrees()[j]==1:
        return others+[D[0].derivative(j)]
    if len(D)==2 and all(p.degrees()[j]==1 for p in D):
        return others+[D[0].derivative(j)*D[1].subs({j:0})-D[0].subs({j:0})*D[1].derivative(j)]
    return None


def fast_coeff(A,p):
    n=A.context().nvars()
    def encode(X):
        return [sum(int(c)<<(2*i) for i,c in enumerate(m)) for m in X.monoms()]
    a,b=encode(A),encode(p)
    ones=sum(1<<(2*i) for i in range(n))
    z=set(b)
    if sum(ones-x in z for x in a)%2:return 2
    P=Counter(x+y for x in a for y in b)
    if sum(v*P[2*ones-m] for m,v in P.items())%3:return 3
    return 0

def generated(n=11):
    for s in subprocess.check_output(['geng','-q','-d4','-D4',str(n)]).splitlines():
        yield s.decode(),nx.from_graph6_bytes(s)


def candidate(G):
    if nx.node_connectivity(G)<4:return False
    return all(sum(G.has_edge(i,j) for i,j in combinations(S,2))<=2*k-3
               for k in range(4,len(G)//2+1) for S in combinations(G,k))


def trace_prime(C,u,v,i,seq,prime):
    f,*ps=forests(C,u,v)
    assert C.has_edge(u,v) and 0<=i<3 and prime in (2,3,5)
    if not seq and prime in (2,3):
        return fast_coeff(f,ps[i])==prime
    F=[f,ps[i]]
    active=list(range(f.context().nvars()))
    for j in seq:
        F=simplify(F,f.context(),active)
        assert not isinstance(F,str)
        F=eliminate(F,j)
        assert F is not None
        active.remove(j)
    F=simplify(F,f.context(),active)
    assert not isinstance(F,str)
    P=F[0]
    for q in F[1:]:
        P=P*q
    return sparse(P,prime,active)


def sparse(P,prime,active):
    if prime==2:
        return int(P[tuple(int(i in active) for i in range(P.context().nvars()))])%2
    r=prime//2
    m=max(map(int,P.degrees()))
    base=max(prime,m*r+1)
    powers=[base**i for i in range(P.context().nvars())]
    target=(prime-1)*sum(powers[i] for i in active)
    pieces=[(sum(int(i)*p for p,i in zip(powers,mon)),int(c)%prime) for mon,c in P.terms() if c%prime]
    Z=dict(pieces)
    for i in range(1,r):
        H={}
        for a,c in pieces:
            for b,h in Z.items():
                H[a+b]=H.get(a+b,0)+c*h
        Z={k:v%prime for k,v in H.items() if v%prime}
    # Complementary digits of the two half-powers require no borrowing.
    assert m<=2
    return sum(v*Z.get(target-a,0) for a,v in Z.items())%prime
