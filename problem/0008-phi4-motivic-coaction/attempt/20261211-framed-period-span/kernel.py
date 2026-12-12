# /// script
# dependencies = ["networkx==3.7", "python-flint==0.9.0"]
# ///
"""Kernel-line incidence at three fixed terminals."""
from itertools import combinations
import flint
import networkx as nx
from potential import det
from affine import Calculation,Limit


def partitions(n,word=(0,)):
    if len(word)==n:
        yield word
    else:
        for j in range(max(word)+2):
            yield from partitions(n,word+(j,))


def system(K,T,word,S,chart=0):
    vertices=list(T)+sorted(set(K)-set(T))
    E=sorted(K.edges())
    m=max(word)
    eq=[j for j,(i,k) in enumerate(E) if word[vertices.index(i)]==word[vertices.index(k)]]
    H=K.copy()
    H.remove_edges_from(E[i] for i in eq)
    if T==[0,1,2] and S==[1,2,3] and word==(0,1,1,1,0,2):
        cycles=[[7,3,6,1],[7,2,6,1],[3,7,0]]
    else:
        cycles=nx.minimum_cycle_basis(H)
    # Check that these ordered cycles give a basis of the current space.
    bases=[]
    for c in cycles:
        assert len(c)==len(set(c)) and len(c)>=3
        assert all(H.has_edge(i,j) for i,j in zip(c,c[1:]+c[:1]))
        bases.append(list(zip(c,c[1:]+c[:1])))
    assert len(bases)==len(H.edges)-len(H)+nx.number_connected_components(H)
    U=flint.fmpz_mat([[int(e in b)-int(e[::-1] in b) for e in E] for b in bases])
    assert U.rank()==len(bases)
    r=len(eq)+len(cycles)
    f=m-2 if m>=2 else 0
    R=flint.fmpz_mpoly_ctx.get(tuple('z'+str(i) for i in range(f+r+1)))
    Z=R.gens()
    zero=R.constant(0)
    one=R.constant(1)
    pts=[(zero,one),(one,zero)]
    if m>=2:
        pts.append((one,one))
    pts+=[(z,one) for z in Z[:f]]
    def br(u,v):
        return u[0]*v[1]-v[0]*u[1]
    unit=[br(u,v) for u,v in combinations(pts,2)]
    p={v:pts[j] for v,j in zip(vertices,word)}
    y=Z[f:f+r]
    scale=one
    used=set()
    for j,(i,k) in enumerate(E):
        if j in eq: continue
        v=br(p[i],p[k])
        if str(v) not in used and str(-v) not in used:
            scale=scale*v
            used.add(str(v))
    conduct={}
    for j,(i,k) in enumerate(E):
        if j in eq:
            val=scale*y[eq.index(j)]
        else:
            val=sum((int((i,k) in b)-int((k,i) in b))*y[h+len(eq)] for h,b in enumerate(bases))
            val=(scale//br(p[i],p[k]))*val
        conduct[i,k]=conduct[k,i]=val
    def entry(i,j):
        if i!=j:
            return -conduct.get((i,j),zero)
        k=1 if p[i][1] else 0
        assert p[i][k]==1
        return sum(conduct[i,h]*p[h][k] for h in K[i])
    for i in K:
        for j in range(2):
            assert not sum(entry(i,h)*p[h][j] for h in K)
    wordM=vertices[3:]
    V=[[entry(i,k) for k in wordM] for i in wordM]
    ix=list(range(f,f+r))
    if S is None:
        return det(V)+zero,unit,ix
    abc=[p[i] for i in S]
    if abc[0]==abc[1]==abc[2]:
        vs=[one,Z[-1],-1-Z[-1]] if chart==0 else [zero,one,-one]
    else:
        if chart: return
        vs=[br(abc[(i+1)%3],abc[(i+2)%3]) for i in range(3)]
    t=next(t for t in T if len({str(p[i]) for i in T if i!=t})==2)
    adj=wordM+[t]
    B=[[entry(i,j) for j in adj] for i in adj]
    b=[vs[S.index(i)] if i in S else R.constant(0) for i in adj]
    e=[R.constant(0)]*3+[R.constant(1)]
    def border(M,x,y):
        return -det([list(row)+[v] for row,v in zip(M,x)]+[list(y)+[R.constant(0)]])
    F=det(B)+zero
    k=det(V)+zero
    F1=border(B,b,b)+zero
    k1=border(V,b[:3],b[:3])+zero
    g=border(B,b,e)+zero
    assert k*F1-F*k1==g**2
    return F,k,F1,k1,g,unit,ix


def extra(F1,g,unit):
    """A different homogeneous chart when the free terminal values coincide."""
    A,B,C,D,t=F1.context().gens()
    Y=B*t+C*(t+1)
    assert F1==(A+D)*Y**2-A*D*(B*t+(t-1)*Y)
    assert g==-Y*(A*B-A*D+B*D)
    assert all(u.is_constant() and u for u in unit)
    k=Calculation(1000)
    assert k.prove([],[A+D-A*D*(B*t+t-1),A*B-A*D+B*D,t+1])
    assert k.prove([],[F1.subs({4:-1,1:1}),g.subs({4:-1,1:1})])
    return k.visited


def verify(G,x,v):
    T,S=sorted(G[x]),sorted(G[v])
    assert len(T)==len(S)==3 and x not in S and x!=v
    K=G.copy()
    K.remove_nodes_from([x,v])
    assert len(K)==6 and K.number_of_edges()==9
    assert not any(K.has_edge(a,b) for triple in (T,S) for a,b in combinations(triple,2))
    if T==S:
        code=275
    elif not set(T)&set(S):
        code=71
        assert all(K.has_edge(i,j) for i in T for j in S)
    else:
        code=269
        assert T==[0,1,2] and S==[1,2,3]
        assert sorted(tuple(sorted(e)) for e in K.edges())==[(0,3),(0,6),(0,7),(1,6),(1,7),(2,6),(2,7),(3,6),(3,7)]
    steps=checked=handled=additional=0
    for word in partitions(6):
        if len(set(word[:3]))<2:
            continue
        skip=(code==71 and len(set(word[3:]))==3) or (
            code==269 and word[1]!=word[2] and word[4]!=word[5])
        for chart in (0,1):
            data=system(K,T,word,S,chart)
            if not data:
                continue
            F,k,F1,k1,g,unit,ix=data
            for case,(X,Y) in enumerate((([],[F1,g]),([F,F1,k1],[k]))):
                if not case and skip:
                    handled+=1
                    continue
                if not case and not chart and code==269 and word in [(0,1,1,1,0,2),(0,1,1,1,2,0)]:
                    if word[-1]==2:
                        steps+=extra(F1,g,unit)
                    # The other stratum is its image under exchange of nodes 6 and 7.
                    additional+=1
                    continue
                checked+=1
                for j,q in enumerate(ix):
                    spec={i:0 for i in ix[:j]}
                    spec[q]=1
                    solver=Calculation(10000)
                    assert solver.prove([h.subs(spec) for h in X],unit+[h.subs(spec) for h in Y]),(code,word,chart,case,j)
                    steps+=solver.visited
    print("kernel",code,checked,handled,additional,steps,flush=True)
    return steps
