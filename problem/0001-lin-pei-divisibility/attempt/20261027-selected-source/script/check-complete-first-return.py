#!/usr/bin/env python3
"""Explicit forest formula for the remaining full primary first return."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from functools import lru_cache
from math import comb
from pathlib import Path
import argparse, importlib.util, json, sys
from collections import defaultdict
sys.dont_write_bytecode=True


def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec);sys.modules[name]=mod
    spec.loader.exec_module(mod);return mod


def partitions(items):
    if not items:
        yield ();return
    first,*rest=items
    for size in range(2,len(items)+1):
        for more in combinations(rest,size-1):
            block=(first,)+more
            remaining=tuple(x for x in rest if x not in more)
            for tail in partitions(remaining):yield (block,)+tail


@lru_cache(None)
def forests(N):
    out=[]
    for parts in partitions(tuple(range(N))):
        roots=[];choices=[]
        for block in parts:
            roots.append((block[-2],block[-1],2))
            for index,i in enumerate(block[:-2]):
                choices.append([(i,j,1) for j in block[index+1:]])
        for selected in product(*choices):
            out.append(tuple(sorted(roots+list(selected))))
    return tuple(out)


def bracket(alg,x,y):
    out={}
    for a,c in x.items():
        for b,d in y.items():
            for z,e in alg.bracket.get((a,b),{}).items():out[z]=out.get(z,0)+c*d*e
    return {a:c for a,c in out.items() if c}


def forest_tensor(alg,edges,labels):
    values={i:{x:F(1)} for i,x in enumerate(labels)}
    answer=F(1)
    for i,j,d in edges:
        if d==1:
            values[j]=bracket(alg,values[i],values[j]);del values[i]
            if not values[j]:return F(0)
        else:
            answer*=sum(c*v*alg.metric.get((a,b),0) for a,c in values[i].items() for b,v in values[j].items())
            del values[i];del values[j]
            if not answer:return F(0)
    assert not values
    return answer


def source_tensors(alg):
    H={(a,b):d for a,(b,d) in alg.dual.items()}
    T={}
    for perm in permutations(range(3)):
        parity=(-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
        val=F(-2*alg.levels[0]*parity);labels=[]
        for x in perm:
            a,d=alg.dual[x];labels.append(a);val*=d
        T[tuple(labels)]=val
    return H,T


def invariant(alg,edges,left,right):
    return sum(c*d*forest_tensor(alg,edges,x+y) for x,c in left.items() for y,d in right.items())


@lru_cache(None)
def decorated(edges,N,r,s):
    """Expand each H Euler difference; no derivative remains in the formula."""
    states={(edges,(1,)*N):1}
    for group in ((0,1) if r==2 else None,(r,r+1) if s==2 else None):
        if group is None:continue
        new={}
        sigma={group[0]:1,group[1]:-1}
        for (es,nums),coef in states.items():
            assert sum(sigma.get(v,0)*a for v,a in enumerate(nums))==0
            for at,(i,j,d) in enumerate(es):
                for vertex,orientation in ((i,1),(j,-1)):
                    if vertex not in sigma:continue
                    weight=-d*sigma[vertex]*orientation
                    ee=list(es);ee[at]=(i,j,d+1)
                    nn=list(nums);nn[vertex]+=1
                    key=(tuple(ee),tuple(nn));new[key]=new.get(key,0)+coef*weight
        states={key:value for key,value in new.items() if value}
    return tuple((es,nums,value) for (es,nums),value in states.items())


class RootCoefficient:
    def __init__(self,low,ring,m,inverses):
        self.low,self.ring,self.m=low,ring,m
        self.inv=inverses
    def mon(self,k):return self.low.Root(self.ring,self.ring.monomial(k))
    @lru_cache(None)
    def invdiff(self,i,j):return -self.mon(-j)*self.inv[(i-j)%self.m]
    @lru_cache(None)
    def binomial_coefficient(self,N,exponents):
        if N<0:return self.mon(0)*0
        coeff=[self.mon(0)]+[self.mon(0)*0 for _ in range(N)]
        for root,d in exponents:
            block=[comb(k+d-1,d-1)*self.mon(root*k) for k in range(N+1)]
            coeff=[sum(coeff[j]*block[k-j] for j in range(k+1)) for k in range(N+1)]
        return coeff[N]
    @lru_cache(None)
    def monomial_coefficient(self,pos,r,edges,nums):
        m=self.m;power=sum(nums[r:]);factor=self.mon(sum(a*i for a,i in zip(nums,pos)))
        crossing={}
        for i,j,d in edges:
            if (i<r)==(j<r):
                for _ in range(d):factor*=self.invdiff(pos[i],pos[j])
                if i>=r:power-=d
            else:
                assert i<r<=j
                factor*=self.mon(-d*pos[i])
                root=(pos[j]-pos[i])%m
                crossing[root]=crossing.get(root,0)+d
        return factor*self.binomial_coefficient(m-power,tuple(sorted(crossing.items())))
    def kernel(self,pos,r,s,edges):
        return sum(c*self.monomial_coefficient(tuple(pos),r,ee,nums)
                   for ee,nums,c in decorated(edges,r+s,r,s))


def build_fixture(low,top,returns,m,n,level,c):
    dims=[1,3,9][:n+1];epsilon=(-1)**(n*m)
    ring,bdim,inv,psi,Z=top.root_vectors(returns.engine,m,dims)
    rr=lambda v:low.Root(ring,v)
    mon=lambda r:rr(ring.monomial(r))
    inv=list(map(rr,inv));psi=list(map(rr,psi));Z=list(map(rr,Z))
    q=[0]+[rr(ring.q(r)) for r in range(1,m)]
    w=[0]+[q[r]*(1+mon(r))*inv[r] for r in range(1,m)]
    diff=lambda i,j:-mon(-j)*inv[(i-j)%m]
    tau={0:F(0),1:F(-4),2:F(-24)}
    f={};phi={}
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
    xx={(i,j):Z[(j-i)%m] for i,j in permutations(range(m),2)}
    alg=low.Algebra((level,))
    Q={word:value*F(epsilon*c,m**3) for word,value in alg.state(m,xx,f).items()}
    return {'m':m,'n':n,'level':level,'c':c,'ring':ring,'inv':inv,'psi':psi,'Z':Z,
            'q':q,'w':w,'f':f,'phi':phi,'xx':xx,'alg':alg,'Q':Q,'dims':dims}


def shell_value(low,data):
    alg=data['alg'];m=data['m'];c=data['c'];f=data['f'];Z=data['Z']
    H,T=source_tensors(alg);kerns=RootCoefficient(low,data['ring'],m,data['inv'])
    sources={2:[(pos,Z[pos[1]-pos[0]]) for pos in combinations(range(m),2)],
             3:[(pos,2*f[pos][0]) for pos in combinations(range(m),3)]}
    tensors={2:H,3:T};value=0;records=[]
    for r,s in ((2,2),(2,3),(3,2),(3,3)):
        invs=[(ff,invariant(alg,ff,tensors[r],tensors[s])) for ff in forests(r+s)]
        invs=[(ff,v) for ff,v in invs if v]
        block=0
        for left,lc in sources[r]:
            for right,rc in sources[s]:
                coefficient=sum(v*kerns.kernel(left+right,r,s,ff) for ff,v in invs)
                block+=lc*rc*coefficient
        value+=block
        records.append({'left_slots':r,'right_slots':s,'uncontracted_forests':len(forests(r+s)),
                        'nonzero_contracted_forests':len(invs),'unscaled_shell_coefficient':str(block.rational())})
        print('shell block passed',r,s,str(block.rational()),flush=True)
    return value*F(c*c,m**12),records


def complete_check(low,physical,data,shell):
    alg,m,c,n,Q=data['alg'],data['m'],data['c'],data['n'],data['Q']
    roots=RootCoefficient(low,data['ring'],m,data['inv'])
    product1=low.state_product(alg,Q,Q,1)
    groups=defaultdict(dict)
    for word,value in product1.items():
        weights={i:sum(d for s,d,a in word if s==i) for i,_,_ in word}
        groups[tuple(sorted(weights.values(),reverse=True))][word]=value
    profiles=[];direct4=0
    for profile,states in sorted(groups.items()):
        value=physical.physical4(alg,m,{i:roots.mon(i) for i in range(m)},roots.invdiff,states)
        assert all(isinstance(coefficient,F) for coefficient in value.v)
        profiles.append({'slot_weights':profile,'PBW_terms':len(states),'physical_value':str(value.rational())})
        direct4+=value
    direct2=low.physical2(alg,m,data['q'],low.state_product(alg,Q,Q,3))
    assert direct4-direct2==shell,('full physical Q1Q-Q3Q',direct4-direct2,shell)
    D=data['dims'][-1];psi,q=data['psi'],data['q'];level=data['level']
    half=range(1,(m+1)//2)
    X1=sum(psi[r]*q[r] for r in half)
    X2=sum(psi[r]*psi[r] for r in half)
    X3=sum(psi[r]*psi[r]*q[r] for r in half)
    Xstar=sum(sum(psi[s]*psi[(r-s)%m] for s in range(m))*q[r] for r in half)
    A=c*c*(F(n*D*D*(m*m-1),72*m)+F(D,m**3)*X1+F(m*m-1,2*m**5)*X2-F(12,level*m**5)*X3+F(6,m**5)*Xstar)
    y={(i,j):data['w'][(j-i)%m] for i,j in permutations(range(m),2)}
    G={pos:[v] for pos,v in data['phi'].items()}
    R={word:value/F(m**3) for word,value in alg.state(m,y,G).items()}
    ellQ=alg.pairing(R,Q)/2
    graphpsi=sum(psi[j-i]*low.graph(m,(level,),i,j,y,G,data['xx'],data['f']) for i,j in combinations(range(m),2))
    M=F(((-1)**(n*m))*c*D,4)*ellQ-F(c*c,m**8)*graphpsi
    P=(M-A)/2;U=(shell-A-8*P)/4;V=(direct2-6*A)/4
    def valuation(x,p):
        x=F(x)
        if not x:return 10**9
        a,b,v=abs(x.numerator),x.denominator,0
        while a%p==0:a//=p;v+=1
        while b%p==0:b//=p;v-=1
        return v
    costs=[]
    for p in (2,3):
        dc=max(0,-valuation(F(1,level),p),-valuation(F(1,2*level),p))
        dw=max(0,-valuation(F(1,2*level**3),p))
        gamma=max(dc,dw-valuation(2,p))
        observed=valuation(shell.rational()/c**2,p)
        assert observed+2*gamma>=0
        costs.append({'p':p,'delta_cur':dc,'delta_wedge3':dw,'gamma':gamma,
                      'valuation_of_S_over_original_c_squared':observed,'cleared_valuation':observed+2*gamma})
    return {'independent_physical_weight_four_profiles':profiles,'full_Q1Q_terms':len(product1),
            'ell_Q1Q':str(direct4.rational()),'T_Q':str(direct2.rational()),
            'S':str(shell.rational()),'A':str(A.rational()),'P':str(P.rational()),
            'U':str(U.rational()),'V':str(V.rational()),'original_exterior_metric_costs':costs,
            'full_original_U_formula':'passed'}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--support-dir',type=Path,default=Path(__file__).parent)
    p.add_argument('--physical-module',type=Path,default=Path(__file__).with_name('physical_weight_four.py'))
    p.add_argument('--output',type=Path)
    args=p.parse_args()
    low=module('low_returns',args.support_dir/'check-current-low-returns.py')
    top=module('odd_top',args.support_dir/'check-odd-primary-top.py')
    returns=module('neutral',args.support_dir/'check-neutral-return.py')
    physical=module('physical4',args.physical_module)
    assert [len(forests(N)) for N in range(2,7)]==[1,2,9,44,265]
    fixture=build_fixture(low,top,returns,5,1,6,2)
    result,record=shell_value(low,fixture)
    print('S shell =',result.rational(),flush=True)
    independent=complete_check(low,physical,fixture,result)
    data={'status':'passed','scope':'complete nonabelian current coefficient fixture, no holomorphic VOA claim',
          'fixture':{'m':5,'n':1,'affine_sl2_level':6,'original_c':2,'complete_Q_terms':len(fixture['Q'])},
          'forest_counts':[1,2,9,44,265],'shell_blocks':record,'S_shell':str(result.rational()),
          'independent_weight_four_check':independent}
    if args.output:args.output.write_text(json.dumps(data,indent=2)+'\n')
    print('passed: complete forest S equals direct physical Q1Q-Q3Q; original U =',independent['U'])
