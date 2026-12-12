# /// script
# dependencies = ["networkx==3.7", "python-flint==0.9.0"]
# ///
"""Vertex peeling, twist and graph dual certificates."""
import networkx as nx
from itertools import combinations
from functools import cache
def solve(G):
  marked=nx.Graph([(3,0),(3,1),(4,1),(4,2),(5,1),(5,2),(0,6),(0,1),(0,2),(6,2)])
  nx.set_node_attributes(marked,{i:i<3 for i in marked},'internal')
  @cache
  def rec(I):
    if len(I)==0:return []
    if len(I)==3:
        O=sorted({j for i in I for j in G[i] if j not in I})
        W=G.subgraph(set(I)|set(O)).copy()
        W.remove_edges_from(combinations(O,2))
        nx.set_node_attributes(W,{j:j in I for j in W},'internal')
        mat=nx.algorithms.isomorphism.GraphMatcher(marked,W,node_match=lambda a,b:a==b)
        iso=next(mat.isomorphisms_iter(),None)
        if iso is not None:return ['port',[iso[i] for i in range(7)]]
    cc=list(nx.connected_components(G.subgraph(I)))
    if len(cc)>1:
        s=[rec(tuple(sorted(C))) for C in cc]
        if all(a is not None for a in s):return s
    J={j for i in I for j in G[i] if j not in I}
    assert len(J)==4
    for j in sorted(J):
        K=set(G[j]) & set(I)
        if len(K)!=1:continue
        t=rec(tuple(i for i in I if i not in K))
        if t is not None:return [j,t]
    return None
  for O in combinations(G,4):
    sol=rec(tuple(i for i in G if i not in O))
    if sol is not None:return O,sol
  return None

def partitions4(G):
    for O in combinations(sorted(G),4):
        R=set(G)-set(O)
        parts=list(nx.connected_components(G.subgraph(R)))
        for l in range(1,len(parts)):
            for A in combinations(parts,l):
                yield O,set().union(*A)


def twisted(G):
    for O,A in partitions4(G):
        for v in range(1,4):
            i,j=O[0],O[v]
            k,l=sorted(set(O)-{i,j})
            P={i:j,j:i,k:l,l:k}
            H=nx.Graph()
            for u,w in G.edges():
                if u in O and w in O:continue
                H.add_edge(P.get(u,u) if w in A else u,P.get(w,w) if u in A else w)
            d=[4-H.degree[u] for u in O]
            if min(d)<0 or max(d)>3:continue
            # Edge count and three opposite-edge sums agree with the untwisted graph.
            for E in combinations(list(combinations(O,2)),G.subgraph(O).number_of_edges()):
                if any(sum(u in e for e in E)!=q for u,q in zip(O,d)):continue
                if not all(sum(int(G.has_edge(*e)) for e in [p,tuple(sorted(set(O)-set(p)))])==
                           sum(int(e in E) for e in [p,tuple(sorted(set(O)-set(p)))])
                           for p in [(i,w) for w in O[1:]]):continue
                Q=H.copy();Q.add_edges_from(E)
                if not nx.is_isomorphic(G,Q):
                    yield Q,[list(O),sorted(A),v,list(E)]


def dual(G):
    for v in G:
        H=G.copy()
        H.remove_node(v)
        ok,P=nx.check_planarity(H)
        if not ok:continue
        darts={}
        faces=[]
        for i,j in P.edges():
            if (i,j) in darts:continue
            f=list(P.traverse_face(i,j))
            for a,b in zip(f,f[1:]+f[:1]):darts[a,b]=len(faces)
            faces.append(f)
        if max(map(len,faces))>4:continue
        Q=nx.Graph([(darts[a,b],darts[b,a]) for a,b in H.edges()])
        Q.add_edges_from((len(faces),i) for i,f in enumerate(faces) if len(f)==3)
        if len(Q)!=len(G) or Q.number_of_edges()!=G.number_of_edges():continue
        if not nx.is_isomorphic(G,Q):
            yield Q,[v,faces]
