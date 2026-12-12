# /// script
# dependencies = ["networkx==3.7", "python-flint==0.9.0"]
# ///
"""Verify the graph list and replay the chosen Hodge reductions over Q."""
from collections import Counter,defaultdict
from functools import cache
from itertools import combinations
from math import factorial
from pathlib import Path
import json
import sys
import networkx as nx
import diagonal as graph
from affine import attempt
import exchange
import potential
import kernel


@cache
def labelled(bounds,edges):
    n=len(bounds)
    if n==0:
        return int(edges==0)
    if edges>n*(n-1)//2 or 2*edges<sum(bounds) or bounds[-1]>=n:
        return 0
    ans=0
    for k in range(bounds[-1],min(n-1,edges)+1):
        for neighbors in combinations(range(n-1),k):
            need=tuple(sorted(max(0,v-int(i in neighbors)) for i,v in enumerate(bounds[:-1])))
            ans+=labelled(need,edges-k)
    return ans


def verify(n):
    path=Path(__file__).with_name(f"diagonal-{n}.json")
    table=json.loads(path.read_text())
    seen=defaultdict(list)
    sizes=Counter()
    types=Counter()
    steps=0
    for name,entry in table.items():
        G=nx.from_graph6_bytes(name.encode())
        m=len(G)
        assert 4<=m<=2*n//3 and min(dict(G.degree).values())>=3
        assert G.number_of_edges()==n and nx.number_of_selfloops(G)==0
        sig=tuple(sorted((G.degree[x],nx.triangles(G,x),tuple(sorted(G.degree[y] for y in G[x]))) for x in G))
        assert all(not nx.is_isomorphic(G,H) for H in seen[sig])
        seen[sig].append(G)
        aut=sum(1 for _ in nx.algorithms.isomorphism.GraphMatcher(G,G).isomorphisms_iter())
        sizes[m]+=factorial(m)//aut
        if entry[0]=="cut":
            assert not nx.is_biconnected(G)
            types["cut"]+=1
        elif entry[0]=="twins":
            _,u,v=entry
            assert u!=v and set(G[u])|{u}==set(G[v])|{v}
            types["twins"]+=1
        else:
            if entry[0]=="exchange":
                _,x,v,target=entry
                assert table[target][0]!="exchange"
                H=G.copy()
                S=sorted(H[v])
                assert len(S)==3 and not any(H.has_edge(i,j) for i,j in combinations(S,2))
                H.add_edges_from(combinations(S,2))
                H.remove_node(v)
                assert nx.is_isomorphic(H,nx.from_graph6_bytes(target.encode()))
                left=exchange.trial(G,tuple(x) if isinstance(x,list) else x,v,False,False,50000,0)
                assert left[0] is True
                steps+=left[1]
                types["exchange"]+=1
                if isinstance(x,list):
                    assert len(set(x))==3 and v not in x
                    right=exchange.trial(G,tuple(x),v,True,False,50000,10,True)
                elif nx.triangles(G,x):
                    assert x!=v and v not in G[x] and G.degree[x]==3
                    right=potential.trial(G,v,x,1,0,0,0 if name=="GCxvbo" else 10,50000)
                else:
                    steps+=kernel.verify(G,x,v)
                    continue
                assert right[0] is True
                steps+=right[1]
                continue
            x,k,torus,reverse,*mode=entry
            assert nx.is_biconnected(G)
            triangle=isinstance(x,list)
            if triangle:
                assert len(set(x))==3 and all(G.has_edge(u,v) for u,v in combinations(x,2))
            else:
                assert G.degree[x]==3
            assert 0<=k<n-3-(0 if triangle else nx.triangles(G,x))
            res=attempt(G,x,k,200000,torus,reverse,*mode)
            assert res[0] is True,(n,name,entry,res[:2])
            types["triangle" if triangle else "star"]+=1
            steps+=res[1]
    for m in range(4,2*n//3+1):
        assert sizes[m]==labelled((3,)*m,n),(m,sizes[m],labelled((3,)*m,n))
    print(n,len(table),dict(types),steps,dict(sizes),flush=True)


def generate(n):
    import subprocess
    choices={13: {47:(2,False)},14: {50:(2,False),81:(1,False),135:(0,True),
                          147:(0,True),153:(0,True),168:(0,True),172:(0,True)}}
    table={}
    for i,(s,G) in enumerate(graph.network(n)):
        entry=graph.fast(G)
        if entry[0]!="twins":
            x=entry[0]
            k,r=choices[n].get(i,(0,False))
            entry=[x,k,False,r]
        table[s]=entry
    for m in range(4,2*n//3+1):
        if n>m*(m-1)//2:
            continue
        lines=subprocess.check_output(["geng","-q","-d3",str(m),f"{n}:{n}"]).splitlines()
        for line in lines:
            if not nx.is_biconnected(nx.from_graph6_bytes(line)):
                table[line.decode()]=["cut"]
    p=Path(__file__).with_name(f"diagonal-{n}.json")
    assert not p.exists()
    p.write_text("{\n"+",\n".join("  "+json.dumps(k)+": "+json.dumps(v) for k,v in table.items())+"\n}\n")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for arg in sys.argv[1:]:
        if arg.startswith("make-"):
            generate(int(arg.split("-")[1]))
        else:
            verify(int(arg))
