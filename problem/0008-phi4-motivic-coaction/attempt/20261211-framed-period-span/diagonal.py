# /// script
# dependencies = ["networkx==3.7", "python-flint==0.9.0"]
# ///
"""Exact reductions of projective zero sets modulo diagonal Hodge types."""
from itertools import combinations

from pathlib import Path
import subprocess
import sys
import json
import flint
import networkx as nx


def network(nedges):
    for n in range(4, 2*nedges//3+1):
        if n*(n-1)//2 < nedges:
            continue
        out = subprocess.run(["geng", "-q", "-C", "-d3", str(n), f"{nedges}:{nedges}"],
                             stdout=subprocess.PIPE, check=True)
        for line in out.stdout.splitlines():
            yield line.decode(), nx.from_graph6_bytes(line)


def determine_star(G, center):
    triangle = isinstance(center, (tuple,list))
    terminals = sorted(center if triangle else G[center])
    assert len(terminals)==3
    H = nx.Graph(G)
    if triangle:
        assert all(G.has_edge(a,b) for a,b in combinations(terminals,2))
        H.remove_edges_from(combinations(terminals,2))
    else:
        H.remove_node(center)
    missing = [i for i in range(3) if not H.has_edge(terminals[(i+1)%3],terminals[(i+2)%3])]
    H.remove_edges_from(combinations(terminals,2))
    E = sorted(H.edges())
    R = flint.fmpz_mpoly_ctx.get(tuple("x"+str(i) for i in range(len(E))))
    terms = [dict() for _ in range(5)]
    for j in range(3):
        for S in combinations(range(len(E)),len(H)-j-1):
            root = {v:v for v in H}
            for i in S:
                u,v=E[i]
                a,b=root[u],root[v]
                if a==b:
                    break
                root={w:(a if z==b else z) for w,z in root.items()}
            else:
                mark=[root[v] for v in terminals]
                if len(set(mark))!=1+j:
                    continue
                k = 0 if not j else (4 if j==2 else 1+next(i for i in range(3) if mark.count(mark[i])==1))
                terms[k][tuple(int(i in S) for i in range(len(E)))] = 1

    a,p,q,r,c = [R.from_dict(v) for v in terms]
    assert a*c==p*q+q*r+r*p
    return [f for i,f in enumerate((p,q,r)) if i in missing],(a if triangle else c)


class Limit(Exception):
    pass


def twins(G):
    return next(((u,v) for u,v in G.edges if set(G[u])|{u} == set(G[v])|{v}),None)


def centers(G):
    return sorted([v for v in G if G.degree[v]==3],
                  key=lambda v:(-nx.triangles(G,v), sum(G.degree[u] for u in G[v]), v))


def triangles(G):
    return [s for s in combinations(sorted(G.nodes()),3)
            if all(G.has_edge(u,v) for u,v in combinations(s,2))]


def fast(G):
    t=twins(G)
    if t:
        return ["twins",*t]
    cs=centers(G)
    return [cs[0],0] if cs else [triangles(G)[0],0]


def run():
    from affine import attempt
    n=int(sys.argv[1])
    lo,hi,limit=map(int,sys.argv[2:5])
    for k,(s,G) in enumerate(network(n)):
        if k<lo or k>=hi:
            continue
        p=fast(G)
        if p[0]=="twins":
            continue
        res=attempt(G,*p,limit)
        if res[0]!=True:
            print(k,s,p,res[:2],flush=True)


if __name__=="__main__":
    run()
