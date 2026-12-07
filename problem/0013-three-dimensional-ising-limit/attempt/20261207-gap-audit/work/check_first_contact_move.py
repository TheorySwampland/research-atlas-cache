"""Exact labelled rerooting and witness multiplicities, including receiver origins outside D."""
from itertools import product
from collections import Counter

marks=(0,1,2,3)
edges=((0,4),(1,4),(2,4),(3,4),(0,1))
units=(0,1,2,3,4,1,0,2,2)
D={0,1,2}  # site 4 is deliberately excluded as a donor, allowed as a receiver
incident=[[i for i,p in enumerate(edges) if v in p] for v in range(5)]
roles=((1,2,3),(2,1,3),(3,1,2))

def boundary(assign):
    bd=[0]*4
    for color,e in zip(assign,units):
        v,w=edges[e]
        bd[color]^=(1<<v)^(1<<w)
    return tuple(bd)

def source_at(bd,x):
    return all(bd[i]==(1<<x)^(1<<a) for i,a in enumerate(marks))

def plan(values,x,role):
    j,k,l=role
    n=[[0]*4 for _ in edges]
    for c,e in zip(values,units):n[e][c]+=1
    def tree(start,colors,deleted):
        parent={start:None};queue=[start]
        for v in queue:
            for e in incident[v]:
                if e in deleted or not any(n[e][c] for c in colors):continue
                u=sum(edges[e])-v
                if u not in parent:parent[u]=(v,e);queue.append(u)
        return parent
    blue=tree(marks[k],(k,l),set())
    v=marks[0];checked=set();past=set()
    while v not in blue:
        past.add(v)
        for e in incident[v]:
            if e in checked:continue
            checked.add(e)
            if n[e][0]%2:v=sum(edges[e])-v;break
        else: raise AssertionError('missing first contact')
    assert x in blue
    return v,past,checked,blue,tree(v,(0,j),checked)

def reroot(assignment,x,role):
    j,k,l=role
    z,past,read,blue,red=plan(assignment,x,role)
    assert x in red
    # BFS from fixed blue terminal gives a canonical tree for both orientations.
    def tree_path(par,a,b):
        def ancestors(v):
            result={}
            while par[v] is not None:
                old,e=par[v];result[v]=e;v=old
            result[v]=None;return result
        aa=ancestors(a);bb=ancestors(b)
        common=next(v for v in aa if v in bb)
        out=[]
        for v in (a,b):
            while v!=common:
                v,e=par[v];out.append(e)
        return out
    out=list(assignment)
    for colors,par in (((0,j),red),((k,l),blue)):
        for e in tree_path(par,z,x):
            idx=next(i for i,label in enumerate(units) if label==e and out[i] in colors)
            out[idx]=sum(colors)-out[idx]
    good=marks[j] not in past and marks[j] in red
    return tuple(out),z,good

def main():
    counts=Counter();donors=0;outside=0
    for cols in product(range(4),repeat=len(units)):
        bd=boundary(cols)
        x=next((v for v in D if source_at(bd,v)),None)
        if x is None:continue
        donors+=1;eligible=0
        for role in roles:
            out,z,good=reroot(cols,x,role)
            assert source_at(boundary(out),z)
            hit,_,_,_,_=plan(out,z,role)
            assert hit==z
            back,z2,good2=reroot(out,x,role)
            assert back==cols and z2==z and good==good2
            eligible+=good;outside+=z not in D
            counts[role,z,out]+=1
        assert eligible>=2
    maximum=max(counts.values())
    assert maximum<=len(D) and outside>0
    print('donor coloured unit assignments',donors,sep='\t')
    print('pairwise reroot and exact reverse checks',3*donors,sep='\t')
    print('receiver outside original origin set',outside,sep='\t')
    print('largest observed inverse multiplicity without old label',maximum,sep='\t')
    print('every donor has >=2 receivers with native output partner transmissible')
if __name__=='__main__': main()
