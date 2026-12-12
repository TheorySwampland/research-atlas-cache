# /// script
# dependencies = ["networkx==3.7", "python-flint==0.9.0"]
# ///
"""Affine elimination at uv=1 for the three-terminal response."""
from diagonal import determine_star, network, Limit
import networkx as nx
import flint
import sys


class Calculation:
    def __init__(self,limit,mode=0):
        self.mode=mode%10
        self.project=(mode//10)%10
        self.memo={}
        self.fact={}
        self.limit=limit
        self.fail=None
        self.visited=0

    def factors(self,f):
        if f.is_constant():
            return {}
        key=str(f)
        if key not in self.fact:
            pairs=f.factor()[1]
            product=f.context().constant(1)
            for factor,e in pairs:
                product=product*factor**int(e)
            assert f*product.leading_coefficient()==product*f.leading_coefficient()
            self.fact[key]={str(a):a for a,b in pairs}
        return self.fact[key]

    def prove(self,F,G):
        if any(g.is_zero() for g in G):
            return True
        pos={}
        for g in G:
            pos.update(self.factors(g))
        neg={}
        for f in F:
            if f.is_zero():
                continue
            sub={k:h for k,h in self.factors(f).items() if k not in pos}
            if not sub:
                return True
            neg[frozenset(sub)]=sub
        neg={s:v for s,v in neg.items() if not any(t<s for t in neg)}
        key=(frozenset(neg),frozenset(pos))
        if key in self.memo:
            return self.memo[key]
        if not neg and not pos:
            return True
        self.memo[key]=False
        self.visited+=1
        if self.visited>self.limit:
            raise Limit
        C=(*pos.values(),*(p for d in neg.values() for p in d.values()))
        deg=[list(map(int,p.degrees())) for p in C]
        active=[i for i,v in enumerate(zip(*deg)) if max(v)]
        if len(active)<=1 or max(int(p.total_degree()) for p in C)<=1 or (len(C)==1 and C[0].total_degree()<=2):
            self.memo[key]=True
            return True
        if any(len(a)>1 for a in neg):
            s=min((k for k in neg if len(k)>1),key=lambda k: (len(k),min(k)))
            v=min(neg[s].values(),key=lambda f:(f.total_degree(),len(f),str(f)))
            w=1
            for h in neg[s].values():
                if h!=v:
                    w=w*h
            others=[]
            for t,p in neg.items():
                if t!=s:
                    f=1
                    for q in p.values():
                        f=f*q
                    others.append(f)
            answer=self.prove(others+[v],list(pos.values())) and self.prove(others+[w],list(pos.values())+[v])
            self.memo[key]=answer
            return answer
        G=list(pos.values())
        F=list(C[len(G):])
        # A single affine non-vanishing condition on a free variable.
        indices=[tuple(j for j,l in enumerate(deg) if l[i]) for i in range(len(deg[0]))]
        for i in active:
            if len(indices[i])==1 and indices[i][0]<len(G) and deg[indices[i][0]][i]==1:
                k=indices[i][0]
                a=G[k].derivative(i)
                if a.is_constant() or str(a) in pos:
                    self.memo[key]=True
                    return True
                answer=self.prove(F+[a],G[:k]+G[k+1:]+[G[k].subs({i:0})])
                self.memo[key]=answer
                return answer
        # The variety splits off a multiplicative coordinate off the fixed set.
        if not any(p.total_degree()==1 and len(p)==1 for p in F):
            W=[]
            for p in C:
                if len(p)>1:
                    mons=p.monoms()
                    W += [[u[j]-mons[0][j] for j in active] for u in mons[1:]]
            if not W:
                self.memo[key]=True
                return True
            mat=flint.fmpz_mat(W)
            K,n=mat.nullspace()
            assert (mat*K).is_zero()
            if n>0:
                sub={i:0 for j,i in enumerate(active) if any(K[j,k] for k in range(n))}
                assert sub
                answer=self.prove([p.subs(sub) for p in F],[p.subs(sub) for p in G])
                self.memo[key]=answer
                return answer
        moves=[]
        for j,f in enumerate(F):
            for i in active:
                if deg[len(G)+j][i]!=1:
                    continue
                a=f.derivative(i)
                b=f.subs({i:0})
                unit=a.is_constant() or all(k in pos for k in self.factors(a))
                rest=[k for k in indices[i] if k!=len(G)+j]
                est=sum(len(C[k]) for k in rest)*max(1,len(a)+len(b))
                cost=(0 if unit else 1,est+len(a)+len(b),len(rest),-len(a),i,j)
                moves.append((cost,i,j,a,b,unit))
        if self.mode and moves and len(active)>=4:
            rank=[]
            unit_exists=any(item[-1] for item in moves)
            for prev,i,j,a,b,unit in moves:
                if unit_exists and not unit:
                    continue
                f=F[j]
                others=G+F[:j]+F[j+1:]
                if prev[1]>200000:
                    continue
                terms=[f.resultant(g,i) if g.degrees()[i] else g for g in others]
                length=sum(len(g) for g in terms)
                if length>2000:
                    continue
                vals=[[int(v) for v in g.degrees()] for g in terms if g]
                bad=sum(1 for w in zip(*vals) if max(w)>1)
                pivot=(bad, length+len(b),prev)
                if self.mode==2:
                    pivot=(length+len(b),bad,prev)
                if self.mode==3:
                    pivot=(len(a)+len(b),bad,length,prev)
                rank.append((pivot,i,j,a,b,unit))
            if rank:
                moves=rank
        for _,i,j,a,b,unit in sorted(moves)[:2]:
            rest=F[:j]+F[j+1:]
            f=F[j]
            def res(p):
                return f.resultant(p,i) if p.degrees()[i] else p
            if not unit and self.project and any(p.degrees()[i] for p in G):
                def lead(p):
                    for _ in range(int(p.degrees()[i])):
                        p=p.derivative(i)
                    return p
                if (self.prove([res(p) for p in rest],[res(p) for p in G])
                        and self.prove([lead(p) for p in rest]+[a],[lead(p) for p in G]+[b])
                        and self.prove(rest+[a,b],G)):
                    self.memo[key]=True
                    return True
                continue
            if (unit or self.prove(rest+[a,b],G)) and self.prove([res(p) for p in rest],[res(p) for p in G]+[a]):
                self.memo[key]=True
                return True
        if moves:
            return False
        if len(G)>0:
            # [X,g != 0] = [X] - [X,g = 0].
            for h in sorted(G,key=lambda g:(g.total_degree(),len(g),str(g)),reverse=True)[:2]:
                if not any(k==1 for k in h.degrees()):
                    continue
                shorter=[g for g in G if g!=h]
                if self.prove(F,shorter) and self.prove(F+[h],shorter):
                    self.memo[key]=True
                    return True
        if self.fail is None:
            self.fail=(list(map(str,F)),list(map(str,G)))
        return False


def attempt(G,x,k,limit,torus=False,reverse=False,mode=0):
    ps,c=determine_star(G,x)
    shape=mode//100
    if shape and len(ps)==2:
        ps=[ps[0]+ps[1],ps[shape%2]]
    if shape and len(ps)==3:
        p,q,r=ps
        ps=[[p+q,p+r,q+r],[p+q,q+r,q],[p+q,p,r],[p+q,p+r,r]][(shape-1)%4]
    variables=c.context().gens()
    if reverse:
        P=variables[0].context()
        def reverse_poly(p):
            choose=set(range(len(variables))) if reverse is True else set(reverse)
            return P.from_dict({tuple(1-i if j in choose else i for j,i in enumerate(mon)):val for mon,val in p.terms()})
        ps=[reverse_poly(p) for p in ps]
        c=reverse_poly(c)
    F=[p.subs({k:1}) for p in ps]
    active=set(range(len(variables))) if torus is True else set(torus or [])
    Z=[c.subs({k:1})]+[y for j,y in enumerate(variables) if j in active and j!=k]
    calc=Calculation(limit,mode)
    try:
        answer=calc.prove(F,Z)
    except Limit:
        return ['limit',calc.visited]
    return [answer,calc.visited,calc.fail]


if __name__=="__main__":
    n=int(sys.argv[1])
    sel=list(map(int,sys.argv[2].split(',')))
    for num,(name,G) in enumerate(network(n)):
        if num not in sel:
            continue
        centers=sorted((x for x in G if G.degree[x]==3),key=lambda x:(-nx.triangles(G,x),x))
        if not centers:
            continue
        x=centers[0]
        for torus,rev in [(False,False),(True,False),(False,True)]:
            data=attempt(G,x,0,int(sys.argv[3]),torus,rev)
            print(num,name,x,torus,rev, str(data)[:240],flush=True)
            if data[0]==True:
                break
