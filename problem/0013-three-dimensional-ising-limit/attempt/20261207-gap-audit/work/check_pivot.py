"""Summarize FK cut-site data. --simulate-bin-dir regenerates the compressed statistics."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import gzip
from itertools import product
from pathlib import Path
import subprocess

import numpy as np

PILOT={16:(.4302160780840201,.19577037162294542),
       32:(.21754715375126793,.09892407476874136),
       48:(.14196846163955668,.06462428569691961)}


def simulate(binary_dir, path, workers):
    def run(job):
        mode,w,chain=job
        binary = "pivot_probe" if mode=="geometry" else "pivot_capacity"
        warm,batches,steps=(384,24,96) if mode=="geometry" else (256,16,48)
        argv=[binary_dir/binary, str(w), str(chain), str(warm), str(batches), str(steps), *map(str,PILOT[w])]
        report=subprocess.run(argv,check=True,capture_output=True,text=True).stdout
        return "".join(mode+"\t"+line+"\n" for line in report.splitlines())
    with ThreadPoolExecutor(workers) as pool, gzip.open(path,"wt") as out:
        for batch in pool.map(run,product(("geometry","capacity"),PILOT,range(4))): out.write(batch)


def read(path):
    tables={"geometry":[],"capacity":[]}
    with gzip.open(path,"rt") as f:
        for line in f:
            mode,*row=line.split()
            tables[mode].append(list(map(float,row)))
    return {m:np.array(t) for m,t in tables.items()}


def jackknife(rows, func):
    mean=np.array(func(rows.mean(axis=0)))
    loo=np.array([func(np.delete(rows,i,axis=0).mean(axis=0)) for i in range(len(rows))])
    err=np.sqrt((len(loo)-1)*np.mean((loo-loo.mean(axis=0))**2,axis=0))
    return mean,err


def calc(epochs, transform):
    mean,se_chain=jackknife(epochs.mean(axis=1),transform)
    _,se_batch=jackknife(epochs.reshape((-1,)+epochs.shape[2:]),transform)
    return mean,np.maximum(se_chain,se_batch)


def emit(prefix, result):
    mean, err = result
    entries=[f"{a:.7g}({b:.2g})" for a,b in zip(mean,err)]
    print(*prefix,*entries,sep="\t")


def geometry(rows):
    v,xv,p,n,n_out,span,wide,boxes,kernel,second=rows
    return [v,xv,p,n,v*n,wide,span/p,n_out/n,boxes/p,v*kernel]


def capacity(rows):
    f=rows[0,0]; v=rows[0,1]; g=rows[0,2]
    present,n,den,t,j=rows[:,3:].T
    cap = np.divide(n*n,den,out=np.zeros_like(n),where=den>0).sum()
    mass = np.divide(t*t,j,out=np.zeros_like(t),where=j>0).sum()
    assert np.all((j>0)|(t==0))
    return np.array([v,g,present.sum(),v*n.sum(),v*cap,mass/(2*g),
                     8*f*mass/(v*v)])


def grouped(raw,values,has_bins):
    allrows=[]
    for chain in np.unique(raw[:,1]):
        rows=[]
        c=raw[raw[:,1]==chain]
        for batch in np.unique(c[:,2]):
            a=c[c[:,2]==batch]
            if has_bins:
                a=a[np.argsort(a[:,6])]
                assert np.array_equal(a[:,6],np.arange(4))
                rows.append(a[:,values])
            else:
                assert len(a)==1
                rows.append(a[0,values])
        allrows.append(rows)
    return np.array(allrows)


if __name__=="__main__":
    base=Path(__file__).resolve().parent
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data",type=Path,default=base/"../output/cut-site-batch.tsv.gz")
    parser.add_argument("--simulate-bin-dir",type=Path)
    parser.add_argument("--workers",type=int,default=4)
    args=parser.parse_args()
    if args.simulate_bin_dir: simulate(args.simulate_bin_dir.resolve(),args.data,args.workers)
    d=read(args.data)
    print("# geometry W normalization epsilon VF VX P(nonempty) E|S| VF*E|S| P(span>=W/8) E(span/W | nonempty) E|S_out|/E|S| E(boxes|nonempty) VF*IR_test")
    for w,k in product(PILOT,range(4)):
        r=d["geometry"]
        sub=r[(r[:,0]==w)&(r[:,4]==k)]
        emit(["geometry",w,("F","F","X","X")[k],(1/8,1/16)[k%2]],calc(grouped(sub,slice(6,None),False),geometry))
    print("# capacity W eps inner VF G P(nonempty) VF*E|S| VF*cap_lower H_lower dH_lower_one_direction")
    for w,i,inner in product(PILOT,range(2),range(2)):
        r=d["capacity"]
        sub=r[(r[:,0]==w)&(r[:,4]==i)&(r[:,5]==inner)]
        mean,err=calc(grouped(sub,slice(7,None),True),capacity)
        eps=(1/8,1/16)[i]
        mean[-1]*=eps**2; err[-1]*=eps**2
        emit(["capacity",w,eps,inner],(mean,err))
