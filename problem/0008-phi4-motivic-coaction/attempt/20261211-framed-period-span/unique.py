# /// script
# dependencies = ["networkx==3.7", "python-flint==0.9.0"]
# ///
"""Replay the off-diagonal test just for the proper minors in the K3 argument."""
from itertools import combinations
import networkx as nx
import affine
import exchange
import potential


def regular():
    from_first=[(1,3),(1,4),(1,5),(4,5)]
    rest=[(4,7),(4,6),(3,7),(3,9),(6,9),(6,10),(9,10),(7,10),(7,8),(8,9),(5,8),(5,10)]
    N=nx.Graph(from_first+rest)
    G=nx.Graph([tuple(map(int,w)) for w in
                "34 14 13 12 27 25 58 78 89 59 49 47 35 36 67 69".split()])
    P=N.copy()
    P.add_edges_from((2,v) for v,k in N.degree if k==3)
    Q=G.copy()
    Q.add_edges_from((10,v) for v,k in G.degree if k==3)
    f=[None,1,2,10,3,4,5,6,7,8,9]
    assert sorted(f[1:])==list(range(1,11))
    assert {frozenset((f[i],f[j])) for i,j in P.edges}=={frozenset(e) for e in Q.edges}
    return N


def exchange_272(G):
    x,v=0,5
    assert sorted(G[x])==[3,4,6] and sorted(G[v])==[1,2,3]
    assert not any(G.has_edge(i,j) for i,j in combinations(G[v],2))
    H=G.copy()
    H.remove_node(v)
    H.add_edges_from(combinations(G[v],2))
    assert set(H[1])|{1}==set(H[2])|{2}
    left=exchange.trial(G,x,v,False,False,20000,0)
    right=potential.trial(G,v,x,1,0,0,0,20000)
    assert left[0] is True and right[0] is True
    return left[1]+right[1]


def verify():
    N=regular()
    modes={"GCRdvw":(1,0,False),"GCrbfs":(3,0,False),
           "GCrfbw":(2,2,False),"GCpvbw":(0,0,False),
           "GCqjfs":(1,0,False),"GCZNfo":(3,0,False),
           "GCxvFo":(3,0,True),"GCxvbo":None,
           "GEhvBs":(4,0,False),"GEhuVo":(5,0,False),
           "HCQbfO]":(1,0,False),"HCQbbqM":(0,0,False),
           "HCRbdQw":(3,0,True),"HCRbcrg":(3,0,False)}
    graphs={s:nx.from_graph6_bytes(s.encode()) for s in modes}
    found={}
    for u,v in N.edges:
        for op in ("delete","contract"):
            if op=="delete":
                H=N.copy()
                H.remove_edge(u,v)
            else:
                H=nx.contracted_nodes(N,u,v,self_loops=False)
            if H.number_of_edges()<15 or min(dict(H.degree).values())<3:
                continue
            s=next(key for key,R in graphs.items() if nx.is_isomorphic(H,R))
            found[u,v,op]=s
    assert len(found)==15 and set(found.values())==set(modes)
    steps=0
    for s,G in graphs.items():
        m=modes[s]
        if m is None:
            steps+=exchange_272(G)
        else:
            x,k,r=m
            assert G.degree[x]==3
            result=affine.attempt(G,x,k,20000,False,r)
            assert result[0] is True,(s,m,result[:2])
            steps+=result[1]
    print(len(found),len(graphs),steps)
    print(found)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    verify()
