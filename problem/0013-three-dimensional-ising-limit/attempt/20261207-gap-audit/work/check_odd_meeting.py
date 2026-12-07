"""Same-observation empirical errors, exact chain parity case and spin-enumeration checks."""
from itertools import product
from pathlib import Path
import numpy as np
import sys

BETA=.221654626

def exact_chain():
    t=np.tanh(BETA)
    even=1-1/np.cosh(BETA)
    src=[]
    for x in (0,2,4):
        for y in (1,3):
            lo,hi=sorted((x,y))
            odd=set(range(lo,hi))
            for part in product((0,1),repeat=4-len(odd)):
                extra={e for e,b in zip(sorted(set(range(4))-odd),part) if b}
                pos=odd|extra
                def group(edges):
                    a,b=x,x
                    while a-1 in edges:a-=1
                    while b in edges:b+=1
                    return set(range(a,b+1))
                weight=t**len(odd)/6*even**len(extra)*(1-even)**(4-len(odd)-len(extra))
                src.append((x,group(odd),group(pos),pos,weight))
    total=np.zeros(4)
    for xa,oa,fa,pa,wa in src:
        for xb,ob,fb,pb,wb in src:
            lo,hi=sorted((xa,xb));p=pa|pb
            total+=wa*wb*np.array([1, bool(oa&ob), bool(fa&fb),all(z in p for z in range(lo,hi))])
    return total[0],total[1:]/total[0]

def exact_spin(w):
    layers=5 if w==1 else 3
    n=w*w*layers
    conf=2*((np.arange(2**n)[:,None]>>np.arange(n))&1)-1
    b=[]
    for v in range(n):
        x,y,z=v%w,v//w%w,v//(w*w)
        if x+1<w:b.append((v,v+1))
        if y+1<w:b.append((v,v+w))
        if z+1<layers:b.append((v,v+w*w))
    energy=sum(conf[:,a]*conf[:,j] for a,j in b)
    p=np.exp(BETA*energy);p/=p.sum()
    X=conf[:,[0,2,4]].mean(axis=1) if w==1 else conf[:,:4].mean(axis=1)
    Y=conf[:,[1,3]].mean(axis=1) if w==1 else conf[:,-4:].mean(axis=1)
    G=p@(X*Y)
    minus_kappa=(p@(X*X))*(p@(Y*Y))+2*G**2-p@(X*X*Y*Y)
    return G**2,minus_kappa/(2*G**2)


def exact_column_odd():
    # High-temperature expansion of the 2x2x3 column; independent of the FK sampler.
    w=2
    edges=[]
    for v in range(12):
        if v%2==0:edges.append((v,v+1))
        if v//2%2==0:edges.append((v,v+2))
        if v<8:edges.append((v,v+4))
    boundary=np.zeros(1<<len(edges),dtype=np.uint16)
    size=np.zeros(1<<len(edges),dtype=np.uint8)
    for e,(u,v) in enumerate(edges):
        i=1<<e
        boundary[i:2*i]=boundary[:i]^((1<<u)|(1<<v))
        size[i:2*i]=size[:i]+1
    possible=np.zeros(4096,dtype=bool)
    for u in range(4):
        for v in range(8,12):possible[(1<<u)|(1<<v)]=True
    mass=np.zeros(4096)
    t=np.tanh(BETA)
    for m in np.flatnonzero(possible[boundary]):
        root=int(boundary[m])&15
        old=0
        while root!=old:
            old=root
            for j,(u,v) in enumerate(edges):
                if int(m)&(1<<j):
                    edge=(1<<u)|(1<<v)
                    if root&edge:root|=edge
        mass[root]+=t**int(size[m])
    mass/=mass.sum()
    subset=mass.copy()
    for v in range(12):
        width=1<<v
        chunks=subset.reshape(-1,2*width)
        chunks[:,width:]+=chunks[:,:width]
    return 1-mass@subset[::-1]

def stat(x):
    steps,active,wt,wt2,odd,full,union=x[:,:7].sum(axis=0)
    values=[wt/steps,wt*wt/wt2,odd/wt,full/wt,union/wt,
            odd/union,(full-odd)/wt,(union-full)/wt]
    if x.shape[1]==9 and np.isfinite(x[:,7:]).all():
        mid_odd,mid_full=x[:,7:].sum(axis=0)
        values.extend([mid_odd/wt,mid_full/wt,mid_odd/odd])
    return np.array(values)

def errors(x,groups):
    labels=np.unique(groups)
    drop=np.array([stat(x[groups!=l]) for l in labels])
    return np.sqrt((len(labels)-1)/len(labels)*((drop-drop.mean(axis=0))**2).sum(axis=0))

def report(paths):
    allrows=np.concatenate([np.loadtxt(p,ndmin=2) for p in paths])
    for w in np.unique(allrows[:,0]):
        a=allrows[allrows[:,0]==w]
        x=a[:,3:]; e=np.maximum(errors(x,a[:,1]),errors(x,np.arange(len(x))))
        print(int(w),int(x[:,0].sum()),stat(x),e)

if __name__=='__main__':
    print('chain enumeration',exact_chain())
    for w in (1,2):print('spin enumeration',w,exact_spin(w))
    print('column odd parity enumeration',exact_column_odd())
    report(sys.argv[1:] if len(sys.argv)>1 else [Path(__file__).resolve().parents[1]/'output'/'odd-meeting-batch.tsv'])
