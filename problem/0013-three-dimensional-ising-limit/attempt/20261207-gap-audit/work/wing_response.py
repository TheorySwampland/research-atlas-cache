"""Summarize native-root wing data, or reproduce the raw compressed batch table."""
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
import argparse
import gzip
import math
import random
import subprocess

import numpy as np


def jobs():
    for root, chain in product((0,5),range(4)):
        yield ("window",root,chain,512,48,512,[])
        for power in range(5):
            yield ("grid",root,chain,384,24,256,[str(2**(power/4))])
        for j in range(8):
            rng=random.Random(192311+5917*root+107*chain+941*j)
            s=math.exp2((j+rng.random())/8)
            yield ("shell",root,chain,384,16,256,[str(s),"both"])
            if root==5:
                yield ("pin",root,chain,384,16,256,[str(s),"left3"])


def simulate(exe, roots, output, workers):
    def run(task):
        mode,root,chain,warm,batches,steps,extra=task
        args=[str(exe.resolve()),str(roots),str(root),str(chain),str(warm),
              str(batches),str(steps),".221654626",*extra]
        lines=subprocess.run(args,check=True,text=True,capture_output=True).stdout.splitlines()
        return "".join(mode+"\t"+line+"\n" for line in lines)
    with gzip.open(output,"wt") as out, ThreadPoolExecutor(workers) as pool:
        for report in pool.map(run,jobs()):
            out.write(report)


def read(path):
    rows={"window":[],"grid":[],"shell":[],"pin":[]}
    with gzip.open(path,"rt") as stream:
        for line in stream:
            mode,*values=line.split()
            rows[mode].append(list(map(float,values)))
    return {mode:np.array(table) for mode,table in rows.items()}


def jackknife(values, statistic):
    n=len(values)
    mean=np.atleast_1d(statistic(values.mean(axis=0)))
    loo=np.array([np.atleast_1d(statistic(np.delete(values,i,axis=0).mean(axis=0))) for i in range(n)])
    se=np.sqrt((n-1)*np.mean((loo-loo.mean(axis=0))**2,axis=0))
    return mean,se


def wing(row):
    v,m,delta=np.moveaxis(row,-1,0)
    d=3-m/v**2
    share=delta/v
    return np.array([share,d,1.5*share**2/d,-np.log1p(-share)/np.e])


def emit(prefix,vals):
    print(*prefix,*(f"{v:.8g}" for v in vals),sep="\t")


def summarize(tables):
    for wid,root in ((6,0),(8,5)):
        window=tables["window"]
        window=window[window[:,0]==wid]
        sums=[]
        print("# window: W stage window share se d se fourth_work se variance_work se")
        for j,i in product(range(1,4),range(4)):
            subset=window[(window[:,6]==j)&(window[:,7]==i)]
            rows=np.array([subset[subset[:,3]==c][:,8:].mean(axis=0) for c in range(4)])
            mean,se=jackknife(rows,wing)
            emit(["window",wid,j,i],np.stack([mean,se],axis=1).ravel())
            if (j,i) in ((1,0),(2,1),(3,2)):
                sums.append(rows)
        selected=np.moveaxis(np.array(sums),1,0)
        mean,se=jackknife(selected,lambda row:wing(row)[2:].sum(axis=1))
        emit(["three_windows",wid],np.stack([mean,se],axis=1).ravel())

        shell=tables["shell"]
        shell=shell[shell[:,0]==wid]
        shell_chains=[]
        for chain in range(4):
            group=shell[shell[:,3]==chain]
            ss=sorted(set(group[:,6]))
            if len(ss)!=8:
                raise ValueError("Eight strata per chain required")
            av=np.array([group[group[:,6]==s][:,7:].mean(axis=0) for s in ss])
            # Skip single-graph exp(-b log 2) column, whose meaning depends on s.
            d,e,left,middle,core=np.mean(av[:,[0,1,3,4,5]],axis=0)*np.log(2)
            shell_chains.append([d,e,left,middle,core])
        def fractions(row):
            d,e,left,middle,core=row
            tot=d+e
            return np.r_[row,tot,e/tot,left/tot,middle/tot,core/tot]
        mean,se=jackknife(np.array(shell_chains),fractions)
        names=("direct","response","shell_1","shell_2","core","work","response_fraction",
               "shell_1_fraction","shell_2_fraction","core_fraction")
        for name,u,v in zip(names,mean,se): emit(["pressure",wid,name],[u,v])

        pin=tables["pin"]
        pin=pin[pin[:,0]==wid]
        if len(pin):
            chain_means=[]
            for chain in range(4):
                c=pin[pin[:,3]==chain]
                nodes=np.array([c[c[:,6]==s][:,10:13].mean(axis=0) for s in sorted(set(c[:,6]))])
                chain_means.append(nodes.mean(axis=0)*np.log(2))
            mean,se=jackknife(np.array(chain_means),lambda x:np.r_[x,x.sum()])
            for j,(u,v) in enumerate(zip(mean,se)):
                emit(["pin",wid,("shell_1","shell_2","rest","work")[j]],[u,v])

        grid=tables["grid"]
        grid=grid[grid[:,0]==wid]
        checks=[]
        for chain in range(4):
            c=grid[grid[:,3]==chain]
            nodes=np.array([c[c[:,6]==s][:,7:].mean(axis=0) for s in sorted(set(c[:,6]))])
            val=nodes[:,:2].sum(axis=1)
            checks.append([np.dot(val,[1,4,2,4,1])*np.log(2)/12,
                           np.dot(val,[1,0,4,0,1])*np.log(2)/6, nodes[0,2]])
        mean,se=jackknife(np.array(checks),lambda x:x)
        for name,u,v in zip(("five_log_nodes","three_log_nodes","wired_negative_moment"),mean,se):
            emit(["grid",wid,name],[u,v])


if __name__=="__main__":
    base=Path(__file__).resolve().parent
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data",type=Path,default=base/"../output/wing-response-batch.tsv.gz")
    ap.add_argument("--simulate",type=Path,help="compiled wing_probe binary")
    ap.add_argument("--roots",type=Path,default=base/"../output/native-root-example.tsv")
    ap.add_argument("--workers",type=int,default=4)
    args=ap.parse_args()
    if args.simulate: simulate(args.simulate,args.roots,args.data,args.workers)
    summarize(read(args.data))
