"""Compare a narrow finite graph to spin transfer with the same exterior windows."""
from math import comb
from pathlib import Path
import subprocess
import tempfile

import numpy as np

W, K, BETA = 3, 5, .221654626
A = W*W
LAYERS = 2*W + K-1
X, Y = 4, 31
ROOT = {4,13,14,23,22,31}
SPIN = 1-2*((np.arange(1<<A)[:,None] >> np.arange(A)) & 1)
ROOT_FULL = {v+W*A for v in ROOT}


def stage(a,b):
    touched = {a,b} & ROOT_FULL
    if not touched:
        return 0
    depth = max(v//A - W for v in touched)
    return 1 if depth<2 else 2 if depth<4 else 3


def transfer(level,tip,r,hard=False):
    ox = min(max(tip%W-r//2,0),W-r)
    oy = min(max(tip%A//W-r//2,0),W-r)
    oz = W-r if tip==X else W+K-1
    patch = [i+j*W for j in range(oy,oy+r) for i in range(ox,ox+r)]
    previous = None
    for z in range(LAYERS):
        planar = sum((SPIN[:,a]*SPIN[:,b] for a in range(A)
                      for b in [a+1,a+W] if b<A and abs(a%W-b%W)+abs(a//W-b//W)==1
                      and stage(z*A+a,z*A+b)<=level), start=np.zeros(1<<A))
        local = np.exp(BETA*planar)
        if hard and z in (W-1,W+K-1):
            local[1:]=0
        if previous is None:
            incoming = np.zeros((1<<A,5))
            incoming[:,0] = 1
        else:
            vert=[i for i in range(A) if stage((z-1)*A+i,z*A+i)<=level]
            transition=np.exp(BETA * (SPIN[:,vert]@SPIN[:,vert].T))
            incoming=transition@previous
        zz=SPIN[:,patch].sum(axis=1) if oz<=z<oz+r else np.zeros(1<<A)
        previous=np.column_stack([sum(comb(l,j)*zz**(l-j)*incoming[:,j] for j in range(l+1))
                                  for l in range(5)]) * local[:,None]
    return previous.sum(axis=0)


def exact():
    output = {}
    for level in range(4):
        for i,(tip,r) in enumerate([(X,2),(X,3),(Y,2),(Y,3)]):
            moments=transfer(level,tip,r)
            v, m=moments[[2,4]]/moments[0]
            output[level,i]=(v,m)
    hard = []
    for level in (0,3):
        hard.append(transfer(level,X,2,hard=True)[0]/transfer(level,X,2)[0])
    return output, np.log(hard[1]/hard[0])


if __name__=="__main__":
    import sys
    with tempfile.TemporaryDirectory() as temp:
        p=Path(temp)
        key=p/"root.tsv"
        key.write_text("header\n"+"\t".join(map(str,[W,K,0,0,0,0,0,0,0,1,1,X,Y,",".join(map(str,sorted(ROOT)))]))+"\n")
        exact_value, real_cost=exact()
        records=[]
        for chain in range(4):
            file=p/f"chain-{chain}"
            with file.open("w") as out:
                subprocess.run([sys.argv[1],str(key),"0",str(chain),"256","32","128",str(BETA)],stdout=out,check=True)
            records.append(np.loadtxt(file))
        data=np.vstack(records)
        print("stage window quantity exact sample chain_se")
        for level,i in ((1,0),(2,1),(3,3)):
            selected=data[(data[:,6]==level)&(data[:,7]==i)]
            vals=np.array([selected[selected[:,3]==chain][:,8:].mean(axis=0) for chain in range(4)])
            v,m=exact_value[level,i]
            exact_row=[v,m,v-exact_value[level-1,i][0]]
            for name,ref,val,se in zip(("variance","fourth","gain"),exact_row,vals.mean(axis=0),vals.std(axis=0,ddof=1)/2):
                print(level,i,name,f"{ref:.7g}",f"{val:.7g}",f"{se:.4g}")
                assert abs(val-ref)<=7*se+1e-8
        print("hard_work",real_cost)
