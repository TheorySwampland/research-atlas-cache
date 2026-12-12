# /// script
# dependencies = ["networkx==3.7", "python-flint==0.9.0"]
# ///
"""Exact finite test at nine loops."""
from collections import defaultdict,Counter
from itertools import combinations
from pathlib import Path
from math import factorial
from importlib import import_module
import networkx as nx
import json
import sys
from six import count
from move import solve,twisted,dual
import nine


def signature(G):
    return tuple(sorted((nx.triangles(G,i),tuple(sorted(len(set(G[q])&set(G[i])) for q in G[i]))) for i in G))


def examine(table,check=True):
    gs={i:nx.from_graph6_bytes(row[0].encode()) for i,row in enumerate(table)}
    seen=defaultdict(list)
    total=0
    classes=Counter()
    marker={}
    links=nx.Graph()
    for i,G in gs.items():
        assert len(G)==11 and set(dict(G.degree).values())=={4}
        sig=signature(G)
        assert all(not nx.is_isomorphic(G,H) for H in seen[sig])
        seen[sig].append(G)
        aut=sum(1 for p in nx.algorithms.isomorphism.GraphMatcher(G,G).isomorphisms_iter())
        total+=factorial(11)//aut
        row=table[i][1]
        if not nine.candidate(G):
            assert row is None
            classes['excluded']+=1
        elif row is not None:
            if check:assert nine.trace_prime(G,*row)
            classes['prime'+str(row[-1])]+=1
        else:
            witness=solve(G)
            if witness:
                assert str(witness).count("'port'")<=1
                classes['port' if "port" in str(witness) else 'peel']+=1
                marker[i]=witness
            links.add_node(i)
    assert total==count((4,)*11)
    print('orbit',total,dict(classes),flush=True)
    for i in list(links.nodes):
        for typ,op in [('twist',twisted),('dual',dual)]:
            for Q,via in op(gs[i]):
                sig=signature(Q)
                for j in links:
                    if j==i or links.has_edge(i,j) or signature(gs[j])!=sig:continue
                    if nx.is_isomorphic(gs[j],Q):
                        links.add_edge(i,j,method=typ)
    result=[]
    for comp in nx.connected_components(links):
        if comp&marker.keys():
            continue
        rep=min(comp)
        result.append(sorted(comp))
    print('port and peel',sorted(marker),flush=True)
    print('links',sorted((i,j,attrs['method']) for i,j,attrs in links.edges(data=True)),flush=True)
    print('left',len(result),result,flush=True)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    table=json.loads(Path(__file__).with_name("nine.json").read_text())
    import_module('torus-reduction').check()
    examine(table)
