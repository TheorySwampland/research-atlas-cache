#!/usr/bin/env python3
"""Exact complete P,V low-return graph and physical-coordinate checks.

PBW current modes and the actual seed-vacuum coordinate independently evaluate
all new scalars. Coefficient fixtures are not holomorphic VOA claims.
"""
import argparse, importlib.util, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb

BR={(0,1):{0:-2},(1,0):{0:2},(0,2):{1:1},(2,0):{1:-1},(1,2):{2:-2},(2,1):{2:2}}

def add(out, data, scale=1):
    for k,v in data.items():
        out[k]=out.get(k,0)+scale*v
        if not out[k]:del out[k]
    return out

def parity(values):
    return (-1)**sum(values[i]>values[j] for i in range(len(values)) for j in range(i+1,len(values)))

class Algebra:
    def __init__(self,levels):
        self.levels=levels
        self.labels=range(3*len(levels))
        self.metric={}
        self.dual={}
        self.bracket={}
        for b,lev in enumerate(levels):
            s=3*b
            self.metric[s,s+2]=self.metric[s+2,s]=F(lev)
            self.metric[s+1,s+1]=F(2*lev)
            self.dual[s]=(s+2,-F(1,lev))
            self.dual[s+2]=(s,-F(1,lev))
            self.dual[s+1]=(s+1,-F(1,2*lev))
            for (x,y),v in BR.items():self.bracket[s+x,s+y]={s+z:c for z,c in v.items()}

    @lru_cache(None)
    def normal(self,word):
        for i in range(len(word)-1):
            a,b=word[i:i+2]
            if a>b:
                out=dict(self.normal(word[:i]+(b,a)+word[i+2:]))
                if a[0]==b[0]:
                    for z,c in self.bracket.get((a[2],b[2]),{}).items():
                        add(out,self.normal(word[:i]+((a[0],a[1]+b[1],z),)+word[i+2:]),c)
                return out
        return {word:F(1)}

    @lru_cache(None)
    def mode(self,slot,x,k,word):
        if k<0:return self.normal(((slot,-k,x),)+word)
        if not word:return {}
        head,tail=word[0],word[1:]
        out={}
        for w,c in self.mode(slot,x,k,tail).items():add(out,self.normal((head,)+w),c)
        if head[0]==slot:
            for z,c in self.bracket.get((x,head[2]),{}).items():add(out,self.mode(slot,z,k-head[1],tail),c)
            if k==head[1]:add(out,{tail:k*self.metric.get((x,head[2]),0)})
        return out

    @lru_cache(None)
    def gram(self,left,right):
        states={right:F(1)}
        for slot,d,x in left:
            out={}
            for w,c in states.items():add(out,self.mode(slot,x,d,w),-c)
            states=out
        return states.get((),F(0))

    def pairing(self,X,Y):
        out=F(0)
        def profile(word):
            weights={}
            for slot,d,_ in word:weights[slot]=weights.get(slot,0)+d
            return weights
        for u,c in X.items():
            for v,d in Y.items():
                if profile(u)!=profile(v):continue
                out+=c*d*self.gram(u,v)
        return out

    def edge(self,i,j,Y):
        out={}
        for w,c in Y.items():
            weights={s:sum(d for t,d,x in w if t==s) for s in (i,j)}
            for x,(y,dy) in self.dual.items():
                for k in range(-weights[j],weights[i]+1):
                    for v,d in self.mode(j,y,-k,w).items():
                        add(out,self.mode(i,x,k,v),c*d*dy)
        return out

    def state(self,m,x,f):
        out={}
        for i,j in permutations(range(m),2):
            for a,(b,db) in self.dual.items():
                add(out,self.normal(((i,2,a),(j,1,b))),x[i,j]*db)
        for pos in combinations(range(m),3):
            for block,lev in enumerate(self.levels):
                for pp in permutations(range(3)):
                    cov=-2*lev*parity(pp)*f[pos][block]
                    word=[];coefficient=2*cov
                    for slot,label in zip(pos,pp):
                        dual,dd=self.dual[3*block+label];word.append((slot,1,dual));coefficient*=dd
                    add(out,self.normal(tuple(word)),coefficient)
        return out

def fget(f,i,j,k):
    if len({i,j,k})<3:return [F(0)]*len(next(iter(f.values())))
    s=parity((i,j,k))
    return [s*v for v in f[tuple(sorted((i,j,k)))]]

def graph(m,levels,i,j,x,f,y,g):
    xis=[F(12,k) for k in levels]
    lam=[F(4,k) for k in levels]
    xi=sum(xis);dim=3*len(levels)
    pair=lambda a,b:sum(u*v*z for u,v,z in zip(a,b,xis))
    weighted=lambda a,b:sum(u*v*z*t for u,v,z,t in zip(a,b,xis,lam))
    tf=lambda a:sum(u*z for u,z in zip(a,xis))
    ks=[k for k in range(m) if k not in (i,j)]
    value=xi*x[i,j]*y[i,j]-3*dim*sum(x[i,k]*y[j,k]+x[j,k]*y[i,k] for k in ks)
    for k in ks:
        Fk,Gk=fget(f,i,j,k),fget(g,i,j,k)
        value+=(x[j,k]-x[i,k])*tf(Gk)+(y[j,k]-y[i,k])*tf(Fk)+weighted(Fk,Gk)
    for k,l in combinations(ks,2):
        value-=2*(pair(fget(f,i,k,l),fget(g,j,k,l))+pair(fget(f,j,k,l),fget(g,i,k,l)))
    return value


def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec);sys.modules[name]=mod
    spec.loader.exec_module(mod);return mod


class Root:
    def __init__(self,ring,v):self.r,self.v=ring,v
    def lift(self,x):return x if isinstance(x,Root) else Root(self.r,self.r.number(x))
    def __add__(self,x):return Root(self.r,self.r.add(self.v,self.lift(x).v))
    __radd__=__add__
    def __neg__(self):return Root(self.r,self.r.scale(self.v,-1))
    def __sub__(self,x):return self+-self.lift(x)
    def __rsub__(self,x):return self.lift(x)+-self
    def __mul__(self,x):
        return Root(self.r,self.r.mul(self.v,x.v)) if isinstance(x,Root) else Root(self.r,self.r.scale(self.v,x))
    __rmul__=__mul__
    def __truediv__(self,x):return self*F(1,x)
    def __bool__(self):return self.v!=self.r.zero
    def __eq__(self,x):return self.v==self.lift(x).v
    def rational(self):return self.r.rational(self.v)
    def __repr__(self):return repr(self.v)


def state_product(alg,X,Y,index):
    """Actual tensor current modes; each left input has at most one field per slot."""
    out={}
    for left,lc in X.items():
        target=index+1-sum(d for s,d,x in left)
        assert len({s for s,d,x in left})==len(left)
        for right,rc in Y.items():
            weights={s:sum(d for ss,d,x in right if ss==s) for s,d,x in left}
            uppers=[weights[s] for s,d,x in left]
            lowers=[target-sum(uppers)+u for u in uppers]
            small={}
            for prefix in product(*(range(lo,hi+1) for lo,hi in zip(lowers[:-1],uppers[:-1]))):
                last=target-sum(prefix)
                if not lowers[-1]<=last<=uppers[-1]:continue
                modes=prefix+(last,)
                states={right:F(1)}
                for (slot,degree,label),k in zip(left,modes):
                    derivative=degree-1
                    factor=1 if derivative==0 else -(k+1)
                    assert derivative<=1
                    if not factor:states={};break
                    new={}
                    for word,v in states.items():add(new,alg.mode(slot,label,k,word),v*factor)
                    states=new
                add(small,states)
            if small:add(out,small,lc*rc)
    return out


def physical2(alg,m,q,states):
    """True seed-vacuum root-coordinate scalar; it is not the ordinary U_0 trace."""
    total=0
    for word,value in states.items():
        assert sum(d for _,d,_ in word)==2
        if len(word)==1:continue # single derivative current
        assert len(word)==2
        (i,a,x),(j,b,y)=word
        assert a==b==1
        scalar=alg.metric.get((x,y),0)
        factor=F(m*m-1,12*m*m) if i==j else q[(j-i)%m]/(m*m)
        total+=value*scalar*factor
    return total


def t(alg,x,y,z):
    return sum(v*alg.metric.get((a,z),0) for a,v in alg.bracket.get((x,y),{}).items())


def physical3_odd(alg,m,q,w,phi,states):
    """Full derivative-current coordinate includes the -(q/m^2) term."""
    total=0
    for word,value in states.items():
        assert sum(d for _,d,_ in word)==3
        slots=sorted({s for s,d,x in word})
        assert len(slots)>1,("unexpected one-slot term in reflection-odd state",word,value)
        if len(slots)==3:
            total+=value*t(alg,*(x for s,d,x in word))*phi[tuple(slots)]/(m**3)
            continue
        heavy=next(s for s in slots if sum(d for ss,d,x in word if s==ss)==2)
        light=next(s for s in slots if s!=heavy)
        h=[(d,x) for s,d,x in word if s==heavy]
        z=next(x for s,d,x in word if s==light)
        scalar=alg.metric.get((h[0][1],z),0) if len(h)==1 else t(alg,h[0][1],h[1][1],z)/2
        r=(light-heavy)%m
        total+=value*scalar*(-q[r]/(m*m)-w[r]/(m**3))
    return total


def test(support):
    old=module('low_returns_engine',support/'check-contact-circle-casimir.py')
    top=module('low_returns_top',support/'check-odd-primary-top.py')
    returns=module('low_returns_neutral',support/'check-neutral-return.py')
    records=[]
    for m,n,level,c in [(5,1,1,1),(5,2,2,2),(7,1,3,1)]:
        dims=[1,3,9][:n+1];D=dims[-1];epsilon=(-1)**(n*m)
        ring,bdim,inverse,psi,Z=top.root_vectors(old,m,dims)
        rr=lambda v:Root(ring,v)
        mon=lambda r:rr(ring.monomial(r))
        psi=list(map(rr,psi));Z=list(map(rr,Z));inverse=list(map(rr,inverse))
        q=[0]+[rr(ring.q(r)) for r in range(1,m)]
        w=[0]+[q[r]*(1+mon(r))*inverse[r] for r in range(1,m)]
        diff=lambda i,j:-mon(-j)*inverse[(i-j)%m]
        tau={0:F(0),1:F(-4),2:F(-24)}
        f={};g={};phi={}
        for pos in combinations(range(m),3):
            i,j,k=pos;x,y=(i-k)%m,(j-k)%m
            phi[pos]=mon(x+y)*diff(x,y)*diff(x,0)*diff(y,0)
            numerator=0
            for u in range(2*n+3):
                for v in range(2*n+3):
                    scalar=sum(amount*((-2*level)*dims[grade] if kind=='d' else tau[grade])
                               for (kind,grade),amount in returns.pcoeff(n,u,v).items())
                    numerator+=mon(u*x+v*y)*scalar
            f[pos]=[numerator*mon(-n*(x+y))*diff(x,y)*diff(x,0)*diff(y,0)/(-2*level)]
            g[pos]=[phi[pos]]
        xx={(i,j):Z[(j-i)%m] for i,j in permutations(range(m),2)}
        yy={(i,j):w[(j-i)%m] for i,j in permutations(range(m),2)}
        alg=Algebra((level,))
        Q={word:value*F(epsilon*c,m**3) for word,value in alg.state(m,xx,f).items()}
        R={word:value/F(m**3) for word,value in alg.state(m,yy,g).items()}
        qnorm=alg.pairing(Q,Q)
        ellQ=physical3_odd(alg,m,q,w,phi,Q)
        assert ellQ==alg.pairing(R,Q)/2
        aQ={word:value*F(epsilon*c*D,4) for word,value in Q.items()}
        graphpsi=0;graphq=0
        for i,j in combinations(range(m),2):
            add(aQ,alg.edge(i,j,Q),-F(epsilon*c,m*m)*psi[j-i])
            graphpsi+=psi[j-i]*graph(m,(level,),i,j,yy,g,xx,f)
            graphq+=q[j-i]*graph(m,(level,),i,j,xx,f,xx,f)
        directM=physical3_odd(alg,m,q,w,phi,aQ)
        formulaM=F(epsilon*c*D,4)*ellQ-F(c*c,m**8)*graphpsi
        assert directM==formulaM==alg.pairing(R,aQ)/2,("M",m,n,level,directM,formulaM)
        directT=physical2(alg,m,q,state_product(alg,Q,Q,3))
        formulaT=-F(m*m-1,4*m*m)*qnorm+F(2*c*c,m**8)*graphq
        assert directT==formulaT,("T",m,n,level,directT,formulaT)
        half=range(1,(m+1)//2)
        X1=sum(psi[r]*q[r] for r in half)
        X2=sum(psi[r]*psi[r] for r in half)
        X3=sum(psi[r]*psi[r]*q[r] for r in half)
        Xstar=sum(sum(psi[s]*psi[(r-s)%m] for s in range(m))*q[r] for r in half)
        A=c*c*(F(n*D*D*(m*m-1),72*m)+F(D, m**3)*X1+F(m*m-1,2*m**5)*X2-F(12,level*m**5)*X3+F(6,m**5)*Xstar)
        B=c*c*(F(n*m*D*D,12)+F(3,m**3)*X2)
        W=-5*B-qnorm/4
        P=(directM-A)/2;V=(directT-6*A)/4
        assert 2*P+A==formulaM
        assert 2*V+3*A==F(m*m-1,2*m*m)*(W+5*B)+F(c*c,m**8)*graphq
        record={'m':m,'n':n,'affine_sl2_level':level,'original_c':c,
                'full_Q_terms':len(Q),'M':str(directM.rational()),'T_Q':str(directT.rational()),
                'P':str(P.rational()),'V':str(V.rational()),'A':str(A.rational()),
                'actual_physical_coordinate':'passed','complete_nonabelian_triples':'retained'}
        records.append(record);print(record,flush=True)
    return records


def check_graph():
    records=[]
    for m,levels in [(3,(1,)),(4,(2,)),(4,(2,3))]:
        alg=Algebra(levels)
        x={(i,j):F((i+1)*(j+2),3) if i<j else -F((j+1)*(i+2),3) for i,j in permutations(range(m),2)}
        y={(i,j):F((i+2)*(j+1),5) if i<j else -F((j+2)*(i+1),5) for i,j in permutations(range(m),2)}
        f={pos:[F((sum(pos)+1)*(b+1),7) for b in range(len(levels))] for pos in combinations(range(m),3)}
        g={pos:[F((sum(pos)+2)*(b+2),11) for b in range(len(levels))] for pos in combinations(range(m),3)}
        X,Y=alg.state(m,x,f),alg.state(m,y,g)
        zero_x={key:F(0) for key in x}
        zero_f={key:[F(0)]*len(levels) for key in f}
        typed=[('HH',x,zero_f,y,zero_f),('HT',x,zero_f,zero_x,g),
               ('TH',zero_x,f,y,zero_f),('TT',zero_x,f,zero_x,g)]
        typed_states=[(name,ax,af,by,bg,alg.state(m,ax,af),alg.state(m,by,bg))
                      for name,ax,af,by,bg in typed]
        edges=[]
        for i,j in combinations(range(m),2):
            actual=alg.pairing(X,alg.edge(i,j,Y))
            expected=2*graph(m,levels,i,j,x,f,y,g)
            assert actual==expected,(m,levels,i,j,actual,expected)
            for name,ax,af,by,bg,XX,YY in typed_states:
                typed_actual=alg.pairing(XX,alg.edge(i,j,YY))
                assert typed_actual==2*graph(m,levels,i,j,ax,af,by,bg),(name,m,levels,i,j)
            edges.append({'edge':[i,j],'exact_mode_pairing':str(actual)})
        records.append({'slots':m,'sl2_levels':levels,'edge_checks':edges,
                        'isolated_HH_HT_TH_TT_checks':4*len(edges),
                        'independent_PBW_modes':'passed'})
    return records


def check_weighted_metric():
    def matmul(a,b):
        return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
    def trace(a):return sum(a[i][i] for i in range(len(a)))
    def valuation(a,p):
        a=F(a)
        if not a:return None
        num,den,v=abs(a.numerator),a.denominator,0
        while num%p==0:num//=p;v+=1
        while den%p==0:den//=p;v-=1
        return v
    matrices=[[[F(BR.get((a,b),{}).get(c,0)) for b in range(3)] for c in range(3)] for a in range(3)]
    kill=[[trace(matmul(matrices[a],matrices[b])) for b in range(3)] for a in range(3)]
    tau={(a,b,c):trace(matmul(matmul(matrices[a],matrices[b]),matrices[c])) for a,b,c in permutations(range(3))}
    records=[]
    for level in (1,2,3,9,27):
        Ginv=[[F(0),F(0),F(1,level)],[F(0),F(1,2*level),F(0)],[F(1,level),F(0),F(0)]]
        J=matmul(Ginv,kill)
        weighted={abc:sum(J[d][abc[0]]*tau.get((d,abc[1],abc[2]),0) for d in range(3)) for abc in permutations(range(3))}
        direct=-sum(tau[a,b,c]*weighted[i,j,k]*Ginv[a][i]*Ginv[b][j]*Ginv[c][k]
                    for a,b,c in permutations(range(3)) for i,j,k in permutations(range(3)))
        trace_form=trace(matmul(matmul(J,J),matmul(J,J)))/4
        assert direct==trace_form==F(192,level**4)
        costs=[]
        for p in (2,3):
            dc=max(0,max(-valuation(x,p) for row in Ginv for x in row if x))
            dw=max(0,-valuation(F(1,2*level**3),p))
            assert valuation(direct,p)+dc+dw>=valuation(6,p)
            costs.append({'p':p,'delta_cur':dc,'delta_wedge3':dw,'value_valuation':valuation(direct,p),
                          'cleared_valuation':valuation(direct,p)+dc+dw})
        records.append({'affine_sl2_level':level,'weighted_tau1_contraction':str(direct),'original_metric_costs':costs})
    return records


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--support-dir',type=Path,default=Path(__file__).parent)
    p.add_argument('--output',type=Path)
    args=p.parse_args()
    result={'status':'passed','scope':'exact tensor current algebra fixtures; no holomorphic VOA realization claim',
            'generic_graph_checks':check_graph(),'weighted_original_metric_checks':check_weighted_metric(),
            'physical_low_returns':test(args.support_dir)}
    if args.output:args.output.write_text(json.dumps(result,indent=2)+'\n')
    print('passed: 75 generic/typed edge pairings, 10 original-metric valuations, 3 complete physical-coordinate P,V cases')


