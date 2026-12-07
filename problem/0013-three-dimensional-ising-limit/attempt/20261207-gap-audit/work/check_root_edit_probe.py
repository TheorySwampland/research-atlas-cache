"""Scale-path lower estimates, preserving the correlation between all stages."""
from pathlib import Path
import sys
import numpy as np

def estimates(rows):
    size=rows[:,4]
    averages=np.array([rows[:,i]/size for i in [7,8,9,10,11]])
    # Separate stationary independent chains for the square of the mean.
    q,q2,all4,adaptive,static=averages.mean(axis=1)
    means=averages[0];n=len(means)
    cross=(means.sum()**2-means@means)/(n*(n-1))
    cost=3*(q2-cross)
    return np.array([(2*all4-cost)/q**2,(2*adaptive-cost)/q**2,(2*static-cost)/q**2,
                     2*(adaptive-static)/q**2,adaptive/all4,cost/q**2])

def main(path):
    records=np.loadtxt(path,ndmin=2)
    for w in sorted(set(records[:,0])):
        for budget in sorted(set(records[:,5])):
            raw=records[(records[:,0]==w)&(records[:,5]==budget)]
            group=[]
            for chain in sorted(set(raw[:,1])):
                a=raw[raw[:,1]==chain];row=a.sum(axis=0);group.append(row)
            a=np.array(group);val=estimates(a)
            rep=np.array([estimates(np.delete(a,i,axis=0)) for i in range(len(a))])
            err=np.sqrt(len(a)-1)*rep.std(axis=0)
            print(int(w),int(raw[0,6]),*(f'{x:.5f}({y:.5f})' for x,y in zip(val,err)))
if __name__=='__main__':
    default=Path(__file__).resolve().parents[1]/'output'/'root-edit-batch.tsv'
    main(sys.argv[1] if len(sys.argv)>1 else default)
