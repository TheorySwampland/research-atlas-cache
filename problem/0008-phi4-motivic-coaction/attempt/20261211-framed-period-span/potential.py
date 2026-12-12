# /// script
# dependencies = ["networkx==3.7", "python-flint==0.9.0"]
# ///
"""Linear boundary equations for the electrical response."""
from itertools import combinations,permutations
import flint
import networkx as nx
from affine import Calculation,Limit


def det(M):
    if len(M)==1:
        return M[0][0]
    return sum((-1)**i*p*det([row[:i]+row[i+1:] for row in M[1:]]) for i,p in enumerate(M[0]) if p)


def system(G,v,x,ex=0,order=0,pin=0):
    H=G.copy()
    T=sorted(H[x])
    assert len(T)==3
    H.remove_node(x)
    if ex:
        S=sorted(H[v])
        assert len(S)==3 and x not in G[v]
        assert all(not G.has_edge(a,b) for a,b in combinations(S,2))
        H.remove_node(v)
    M=sorted(set(H)-set(T))
    m=len(M)
    avoid=[(i,j) for i,j in combinations(T,2) if not H.has_edge(i,j)]
    H.remove_edges_from(combinations(T,2))
    edges=sorted(H.edges())
    seq=sorted((seq for seq in permutations(T) if all(seq[0] in ij for ij in avoid) or len(avoid)==3))
    assert seq
    t1,t2,t3=seq[order%len(seq)]
    both=len(avoid)==3
    N=len(edges)+(1 if ex else -1)+m*(2 if both else 1)
    R=flint.fmpz_mpoly_ctx.get(tuple("v"+str(i) for i in range(N)))
    one=R.constant(1)
    Y=list(R.gens())
    p=Y[:m]
    q=Y[m:m*2] if both else []
    y=Y[m*(2 if both else 1):]
    units=[]
    if ex:
        z=y.pop()
        coeff=[z,-1-z,-z*(1+z)]
        if ex==2:
            units=[z,z+1]
        edges+=list(combinations(S,2))
        y+=coeff
    else:
        y.insert(pin,one)
    assert len(y)==len(edges)
    W={}
    for (i,j),c in zip(edges,y):
        W[i,j]=W[j,i]=c
    def weight(i,j):
        return W.get((i,j),R.constant(0))
    B=[[weight(i,j) for i in M] for j in (t1,t2,t3)]
    D=[[(sum(weight(i,a) for a in H) if i==j else -weight(i,j)) for j in M] for i in M]
    def dot(a,b):
        return sum(u*v for u,v in zip(a,b))
    F=[dot(row,p)-u for row,u in zip(D,B[0])]
    F+=[dot(p,B[j])+weight(t1,k) for j,k in [(1,t2),(2,t3)] if tuple(sorted([t1,k])) in avoid]
    if both:
        F+=[dot(row,q)-u for row,u in zip(D,B[1])]
        F+=[dot(q,B[2])+weight(t2,t3)]
    return F,[det(D)]+units


def trial(G,v,x,ex,order,pin,mode,limit):
    F,nonzero=system(G,v,x,ex,order,pin)
    k=Calculation(limit,mode)
    try:
        res=k.prove(F,nonzero)
    except Limit:
        return "limit",k.visited
    return res,k.visited
