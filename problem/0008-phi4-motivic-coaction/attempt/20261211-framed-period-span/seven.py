# /// script
# dependencies = ["networkx==3.7", "sympy==1.14.0"]
# ///
"""Exact combinatorial and polynomial certificates for loop number seven."""
from collections import Counter
from itertools import combinations
from math import factorial
from pathlib import Path
import json
import networkx as nx
import sympy as s
from six import count,edge,power

V=range(1,10)
graphs={int(name[3:]):nx.Graph(es)
        for name,es in json.loads(Path(__file__).with_name("seven-input.json").read_text()).items()}


def family(labels):
    edges=set(combinations(range(4),2))
    active=list(range(3))
    for k,z in enumerate(labels,4):
        a,b=[x for i,x in enumerate(active) if i!=z]
        edges.remove(edge(a,b))
        edges.update(edge(k,i) for i in active)
        active[z]=k
    edges.update(edge(i,8) for i in active+[3])
    return nx.Graph(list(edges))


def glue(a,b):
    c=next(S for S in combinations(sorted(a),3) if a.subgraph(S).number_of_edges()==3)
    d=next(S for S in combinations(sorted(b),3) if b.subgraph(S).number_of_edges()==3)
    rel=dict(zip(d,c))
    for i in sorted(set(b)-set(d)):
        rel[i]=1+max([*a,*rel.values()])
    G=nx.compose(a,nx.relabel_nodes(b,rel))
    G.remove_edges_from(combinations(c,2))
    return G


def classify():
    allg={str(n):G for n,G in graphs.items()}
    k=nx.complete_graph(5)
    w=nx.Graph(list(power(6)))
    allg.update(A=glue(k,nx.Graph(list(power(7)))),B=glue(k,glue(k,k)),C=glue(w,w))
    for j,edges in enumerate(["03 05 06 08 14 15 16 17 24 26 27 28 35 37 38 46 47 58",
                               "02 04 06 07 13 15 16 18 24 26 27 35 37 38 46 48 57 58"]):
        allg["cut"+str(j)]=nx.Graph([tuple(map(int,p)) for p in edges.split()])
    assert not any(nx.is_isomorphic(G,H) for G,H in combinations(allg.values(),2))
    result={}
    for k,G in allg.items():
        assert len(G)==9 and {d for _,d in G.degree()}=={4} and not list(nx.selfloop_edges(G))
        cut=min(len(list(nx.edge_boundary(G,S))) for j in range(2,5) for S in combinations(G,j))
        assert (cut>=6)==(not k.startswith("cut"))
        aut=sum(1 for _ in nx.algorithms.isomorphism.GraphMatcher(G,G).isomorphisms_iter())
        result[k]=dict(cut=cut,aut=aut,size=factorial(9)//aut)
    assert sum(row["size"] for row in result.values())==count((4,)*9)
    assert all(nx.is_isomorphic(family(tuple(map(int,w))),graphs[i])
               for i,w in enumerate(["0101","0102","0120"],1))
    return result


def dual(i,j,v,words):
    faces=[list(map(int,w)) for w in words]
    G=graphs[i].copy()
    G.remove_node(v)
    darts={}
    for k,c in enumerate(faces):
        assert len(set(c))==len(c)
        for a,b in zip(c,c[1:]+c[:1]):
            assert G.has_edge(a,b) and (a,b) not in darts
            darts[a,b]=k
    assert len(darts)==2*G.number_of_edges()
    for a in G:
        successor={c[c.index(a)-1]:c[(c.index(a)+1)%len(c)] for c in faces if a in c}
        S={next(iter(successor))}
        for _ in successor:
            S.update(successor[b] for b in list(S))
        assert S==set(G[a])
    assert len(G)-G.number_of_edges()+len(faces)==2
    H=nx.Graph([(darts[a,b],darts[b,a]) for a,b in G.edges()])
    assert H.number_of_edges()==G.number_of_edges()
    H.add_edges_from([(8,k) for k,d in H.degree() if d==3])
    m=next(nx.algorithms.isomorphism.GraphMatcher(H,graphs[j]).isomorphisms_iter())
    return dict(remove=v,cycles=words,dual=[m[k] for k in range(9)])


def D(*columns):
    return s.factor(s.Matrix.hstack(*columns).det())


def triple(V,ab,cd,ef):
    return D(*(V[i].cross(V[j]) for i,j in (ab,cd,ef)))


def residual(P):
    P=s.expand(P)
    assert P==0,P


def rigidity(i,triangle,labels):
    G=graphs[i]
    R=set(labels)
    assert R.isdisjoint(triangle) and len(R)==6
    assert G.subgraph(triangle).number_of_edges()==3
    assert nx.node_connectivity(nx.subgraph(G,set(V)-{triangle[0]}))>=3
    a,b,c,d=s.symbols("a b c d")
    pts=[(1,0,0),(0,1,0),(0,0,1),(1,1,1),(a,b,1),(c,d,1)]
    P=dict(zip(labels,map(s.Matrix,pts)))
    # Wedge rigidity columns and complementary h+3 equations, using common deleted rows.
    edges=sorted(edge(u,v) for u,v in G.subgraph(R).edges())
    rows=s.zeros(18,len(edges))
    for j,(u,v) in enumerate(edges):
        for l,sign in [(u,1),(v,-1)]:
            k=3*labels.index(l)
            rows[k:k+3,j]=sign*P[u].cross(P[v])
    left=s.zeros(18,9)
    for m,l in enumerate(labels):
        left[m*3:m*3+3,m]=P[l]
        left[m*3:m*3+3,6:9]=s.eye(3)
    assert (left.T*rows).applyfunc(s.expand)==s.zeros(9)
    omit=next(S for S in combinations(range(18),9)
              if all(3*j+2 in S for j in [3,4,5])
              and set(S)-{11,14,17}<=set(range(9))
              and left[list(S),:].det() in [-1,1])
    cond=s.factor(rows[sorted(set(range(18))-set(omit)),:].det())
    pairs=[tuple(sorted(set(G[v])&R)) for v in triangle]
    extra=s.factor(triple(P,*pairs))
    f=a*d-a-b*c+b+c-d
    g=c-a*d
    h=a-b-c+d

    Q=a*b*c-a*b*d-a*c*d+a*d+b*c*d-b*c
    def compare(x,y):
        residual((x-y)*(x+y))
    if i in (6,11):
        compare(cond,f*g)
    if i in (8,9):
        compare(cond,Q)
        compare(extra,g)
    if i==6:
        compare(extra,h)
    if i==11:
        compare(extra,b-a*d)
    res=lambda u,v,x:s.factor(u.diff(x)*v-u*v.diff(x))
    if i==6:
        compare(res(f,h,b),(a-c)*(c-d))
    if i==11:
        r=res(f,g,c)
        compare(res(r,b-a*d,d),a*a+a*b*b-3*a*b+b)
    if i in (8,9):
        compare(res(g,Q,c),a*d*((a+d-2)*b+1-a*d))
    return dict(triangle=triangle,labels=labels,condition=str(cond),lines=str(extra))


if __name__=="__main__":
    out=dict(classes=classify(),labelled=count((4,)*9))
    out["dual47"]=dual(4,7,7,["132","153","1465","124","2398","2864","3569","896"])
    out["dual510"]=dual(5,10,5,["132","1683","1496","124","2387","2794","698","789"])
    out["tags"]={str(i):rigidity(i,t,list(p)) for i,t,p in [
      (6,(3,5,7),(1,2,4,6,8,9)),
      (8,(1,2,3),(4,6,8,5,7,9)),
      (9,(1,2,3),(4,6,7,5,8,9)),
      (11,(1,2,3),(4,5,6,7,8,9))]}
    print(json.dumps(out,indent=2))
