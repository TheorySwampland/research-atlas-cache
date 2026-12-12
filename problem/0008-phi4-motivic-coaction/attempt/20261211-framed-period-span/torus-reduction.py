# /// script
# dependencies = ["networkx==3.7", "python-flint==0.9.0"]
# ///
"""Torus-stratum reductions over a two-parameter base."""
from itertools import combinations
from functools import cache
from affine import Calculation,Limit
import networkx as nx
import flint
import sys


def distance(m,edges):
    # Internal nodes 0 to m-1, marks m to m+2, infinity m+3.
    E=[(i,j) for i,j in edges if m+3 not in (i,j)]
    assert len(E)==2*m+2
    R=flint.fmpz_mpoly_ctx.get(tuple(['x'+str(i) for i in range(len(E))]+['z','w']))
    *variables,z,w=R.gens()
    terms=[{} for _ in range(3)]
    for F in combinations(range(len(E)),m+1):
        tags=list(range(m+3))
        for i in F:
            a,b=E[i]
            a,b=tags[a],tags[b]
            if a==b:break
            tags=[a if l==b else l for l in tags]
        else:
            roots=tags[m:]
            if len(set(roots))==2:
                k=next(i for i,r in enumerate(roots) if roots.count(r)==1)
                terms[k][tuple(int(i in F) for i in range(len(E)+2))]=1
    p,q,r=[R.from_dict(T) for T in terms]
    return (1-z)*(1-w)*p+z*w*q+r


class OverBase(Calculation):
    def __init__(self,limit=8000,ok=None):
        super().__init__(limit)
        self.ok=ok if ok else {'z - w'}
        self.bound=set()
        self.reason=None

    def reduce(self,F):
        rows={}
        for f in F:
            if not f:continue
            part={}
            for k,h in self.factors(f).items():
                deg=h.degrees()
                if not any(deg[:-2]):
                    if k not in self.ok and all(deg[-2:]):
                        self.bound.add(k)
                        self.reason=k
                        return False
                    continue
                if len(h)==1:continue
                part[k]=h
            if not part:return True
            rows[frozenset(part)]=part
        if not rows:return True
        rows={s:v for s,v in rows.items() if not any(t<s for t in rows)}
        key=frozenset(rows)
        if key in self.memo:return self.memo[key]
        self.visited+=1
        if self.visited>self.limit:raise Limit
        self.memo[key]=False
        H=list(rows.values())
        def product(part):
            out=1
            for h in part.values():out=out*h
            return out
        for j,fs in enumerate(H):
            if len(fs)==1:continue
            h=next(iter(fs.values()))
            g=product({k:f for k,f in fs.items() if f!=h})
            left=[product(row) for i,row in enumerate(H) if i!=j]
            ok=all(self.reduce(left+add) for add in [[h],[g],[h,g]])
            self.memo[key]=ok
            return ok
        G=[next(iter(p.values())) for p in H]
        deg=[f.degrees()[:-2] for f in G]
        possible=[]
        for k,d in enumerate(zip(*deg)):
            if max(d)==1:
                fixed=[g for g,i in zip(G,d) if not i]
                pairs=[(g.derivative(k),g.subs({k:0})) for g,i in zip(G,d) if i]
                A,B=map(list,zip(*pairs))
                delta=[a*e-b*c for (a,b),(c,e) in combinations(pairs,2)]
                possible.append((sum(len(f) for f in delta+A),k,fixed,A,B,delta))
        if not possible:self.reason=[str(g)[:130] for g in G]
        for _,k,fixed,A,B,delta in sorted(possible):
            if all(self.reduce(fixed+add) for add in [delta,A,B,A+B]):
                self.memo[key]=True
                return True
        return False


def minor(P,cal):
    seen=set()
    def rec(h):
        if not h or str(h) in seen:return True
        seen.add(str(h))
        if not cal.reduce([h]):return False
        for i,d in enumerate(h.degrees()[:-2]):
            if d and not (rec(h.derivative(i)) and rec(h.subs({i:0}))):return False
        return True
    return rec(P),len(seen)


def check():
    E=[(3,0),(3,1),(4,1),(4,2),(5,1),(5,2),(0,6),(0,1),(0,2),(6,2)]
    # Swap labels 4 and 6 so that the vertex originally labelled 4 is infinity.
    labels=[0,1,2,3,6,5,4]
    p=distance(3,[(labels[i],labels[j]) for i,j in E])
    cal=OverBase(30000,{'z - w','z + w - 1'})
    result,count=minor(p,cal)
    assert result
    print("relative",count,cal.visited,flush=True)


if __name__=="__main__":
    check()
