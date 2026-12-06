# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Exact wired-patch lower bound for a seam pair with a singleton and at most three sites."""
import argparse
import json
from fractions import Fraction
from itertools import product
from pathlib import Path
import numpy as np


def neighbors(v):
    for i in range(3):
        for step in (-1,1):
            w=list(v);w[i]+=step
            yield tuple(w)


def key(a,b):
    return tuple(sorted((a,b)))


def animals(origin, sites, positive):
    level={frozenset([origin])}
    out=set(level)
    for _ in range(2):
        level={s|{w} for s in level for v in s for w in neighbors(v)
               if w not in s and w in sites and (w[0]>=0)==positive}
        out.update(level)
    return out


class Patch:
    def __init__(self,shape,p,q):
        width,height,self.length=shape
        self.p,self.q=p,q
        self.slice_size=width*height
        xmin=-width//2
        self.sites={(x+xmin,y-height//2,z-self.length//2)
                    for x,y,z in product(range(width),range(height),range(self.length))}
        self.in_slice=[[] for _ in range(self.length)]
        self.between=[[] for _ in range(self.length-1)]
        idx=np.arange(1<<self.slice_size)
        self.ones=np.ones(len(idx),dtype=object)
        for v in sorted(self.sites):
            k=v[2]+self.length//2
            col=(v[0]-xmin)*height+v[1]+height//2
            for w in neighbors(v):
                e=key(v,w)
                if w not in self.sites:
                    self.in_slice[k].append((e,(idx>>col&1)==0))
                elif v<w and v[2]==w[2]:
                    j=(w[0]-xmin)*height+w[1]+height//2
                    self.in_slice[k].append((e,((idx>>col ^ idx>>j)&1)==0))
                elif v<w and v[2]<w[2]:
                    self.between[k].append((e,col))
        self.field=[]
        for terms in self.in_slice:
            weight=self.ones.copy()
            for _,aligned in terms:weight*=np.where(aligned,p,q)
            self.field.append(weight)

    def partition(self,forced):
        values=self.ones.copy()
        p,q=self.p,self.q
        for k in range(self.length):
            weight=self.field[k]
            if forced:
                weight=weight.copy()
                for edge,aligned in self.in_slice[k]:
                    mode=forced.get(edge)
                    if mode:
                        weight//=np.where(aligned,p,q)
                        weight*=q if mode=="closed" else np.where(aligned,p-q,0)
            values*=weight
            if k+1==self.length:break
            for edge,bit in self.between[k]:
                mode=forced.get(edge)
                same,diff=(q,q) if mode=="closed" else ((p-q,0) if mode=="open" else (p,q))
                block=1<<bit
                m=values.reshape(-1,2,block)
                a,b=m[:,0].copy(),m[:,1].copy()
                m[:,0]=same*a+diff*b
                m[:,1]=diff*a+same*b
        return sum(values)

    def constrain(self,s):
        positive=next(iter(s))[0]>=0
        return {key(v,w):"open" if w in s else "closed" for v in s for w in neighbors(v)
                if (w[0]>=0)==positive}


def run(shape,p,q):
    graph=Patch(shape,p,q)
    den=graph.partition({})
    left=(-1,0,0);right=(0,0,0)
    A,B=animals(left,graph.sites,False),animals(right,graph.sites,True)
    numer=[0]*4
    for a in A:
        for b in B:
            if min(len(a),len(b))!=1:continue
            # Both restricted components are completely inside, and every
            # same-side boundary edge is explicitly closed, even on the patch boundary.
            num=graph.partition(graph.constrain(a)|graph.constrain(b))
            numer[max(len(a),len(b))]+=num
    frac=Fraction(sum(numer),den)
    ans=dict(shape=shape,ratio=[p,q],normalizer=str(den),by_size=list(map(str,numer[1:])),
             probability=[str(frac.numerator),str(frac.denominator)],decimal=float(frac))
    print(shape,p,q,ans["decimal"],[float(Fraction(n,den)) for n in numer[1:]],flush=True)
    return ans


def verify():
    # An independent spin sum on four sites. Conditional on the spins,
    # enumerate both possible within-side bonds. Require every escape from
    # either discovered component closed. The edges to the wired spin still
    # occur separately in this probability, one per physical lattice bond.
    p,q=19,12
    sites=[(-1,0,0),(-1,-1,0),(0,0,0),(0,-1,0)]
    escape=[sum(w not in sites and (w[0]>=0)==(v[0]>=0) for w in neighbors(v)) for v in sites]
    ztot=0
    success=Fraction(0)
    for spins in product((-1,1),repeat=4):
        weight=1
        for i,v in enumerate(sites):
            for w in neighbors(v):
                if w in sites and sites.index(w)<=i:continue
                other=spins[sites.index(w)] if w in sites else 1
                weight*=p if spins[i]==other else q
        ztot+=weight
        for l,r in product((0,1),repeat=2):
            if l and r:continue
            prob=Fraction(1)
            for first,opened in [(0,l),(2,r)]:
                coin=Fraction(p-q,p) if spins[first]==spins[first+1] else Fraction(0)
                prob*=coin if opened else 1-coin
                for j in range(first,first+1+opened):
                    if spins[j]==1:prob*=Fraction(q,p)**escape[j]
            success+=weight*prob
    small=run((2,2,1),p,q)
    assert int(small["normalizer"])==ztot
    assert Fraction(*map(int,small["probability"]))==success/ztot


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--shape",type=int,nargs=3,default=[4,3,5])
    parser.add_argument("--ratio",type=int,nargs=2,default=[8,5])
    parser.add_argument("--output",type=Path)
    parser.add_argument("--verify",action="store_true")
    args=parser.parse_args()
    if args.verify:verify()
    if args.shape[0]%2 or min(args.shape)<1 or not args.ratio[0]>args.ratio[1]>0:
        parser.error("even normal width and positive ferromagnetic rational weight needed")
    data=run(args.shape,*args.ratio)
    if args.verify and args.shape==[4,4,5] and args.ratio==[19,12]:
        numerator,denominator=map(int,data["probability"])
        if 1000*numerator<=102*denominator:
            raise ArithmeticError("wired patch failed the stated rational bound")
    if args.output:args.output.write_text(json.dumps(data,indent=2)+"\n")
