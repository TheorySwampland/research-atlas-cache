# /// script
# dependencies = ["networkx==3.7", "python-flint==0.9.0"]
# ///
"""Exceptional loci in a star-triangle exchange."""
from itertools import combinations
from functools import lru_cache
import flint
import networkx as nx
from affine import Calculation,Limit


@lru_cache(maxsize=12)
def exceptional(G,x,v,triangle_side,reverse=False,invert=False,pin=-1):
    # The second triple for projection at x is an original star or triangle.
    triangle = isinstance(x,tuple)
    S=sorted(G[v])
    assert len(S)==3
    T=sorted(x if triangle else G[x])
    assert len(T)==3 and v not in T
    H=nx.Graph(G)
    if triangle:
        assert all(G.has_edge(i,j) for i,j in combinations(T,2))
        H.remove_edges_from(combinations(T,2))
    else:
        assert v!=x
        H.remove_node(x)
    H.remove_node(v)
    missing=[i for i in range(3) if not H.has_edge(T[(i+1)%3],T[(i+2)%3])]
    H.remove_edges_from(combinations(T,2))
    common=sorted(H.edges())
    if triangle_side:
        moved=list(combinations(S,2))
        assert not any(G.has_edge(a,b) for a,b in moved)
    else:
        H.add_node(v)
        moved=[(v,j) for j in S]
    E=common+moved
    N=len(common)
    R=flint.fmpz_mpoly_ctx.get(tuple(["z"]+["x"+str(i) for i in range(N)]))
    terms=[dict() for _ in range(5)]
    z=R.gen(0)
    coeff=(z,-1-z,-z*(1+z)) if triangle_side else (R.constant(1),z,-1-z)
    if invert:
        assert triangle_side
        coeff=(z,-1-z,R.constant(1))
    assert pin<0 or (triangle_side and not invert)
    weights={}
    for j in range(4):
        for inds in combinations(range(3),j):
            p=R.constant(1)
            for i in inds:
                p=p*coeff[i]
            weights[inds]=[(int(mon[0]),int(val)) for mon,val in p.terms()]
    for j in range(3):
        for F in combinations(range(len(E)),len(H)-1-j):
            root={u:u for u in H}
            for i in F:
                a,b=E[i]
                a,b=root[a],root[b]
                if a==b:
                    break
                root={u:(a if w==b else w) for u,w in root.items()}
            else:
                mark=[root[t] for t in T]
                if len(set(mark))!=j+1:
                    continue
                slot=0 if not j else 4 if j==2 else 1+next(i for i in range(3) if mark.count(mark[i])==1)
                m=tuple(int((i in F)!=reverse) for i in range(N))
                for exponent,value in weights[tuple(j for j in range(3) if ((j+N in F)!=invert))]:
                    if pin>=0:
                        m=list(m)
                        m[pin]=sum(i>=N for i in F)
                        m=tuple(m)
                    mon=(exponent,)+m
                    terms[slot][mon]=terms[slot].get(mon,0)+value
    A,p,q,r,k=[R.from_dict({mon:t for mon,t in row.items() if t}) for row in terms]
    assert A*k==p*q+q*r+p*r
    return [u for j,u in enumerate((p,q,r)) if j in missing], (A if triangle else k),z


def trial(G,x,v,side,rev,limit,mode,invert=False,free=False):
    F,f,z=exceptional(G,x,v,side,rev,invert)
    if free:
        assert side and not invert
    k=Calculation(limit,mode)
    try:
        res=k.prove(F,[f] if free else [f,z,z+1])
    except Limit:
        return "limit",k.visited
    return res,k.visited
