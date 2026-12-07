"""Four independent chains per group; disjoint chain groups estimate the square magnetic variance."""
import sys
import numpy as np


def ratios(data):
    n=len(data)
    steps=data[:,3]
    var=data[:,5]/steps
    v2=(var.sum()**2-var@var)/(n*(n-1))
    t=(data[:,6]/steps).mean()
    scores=(data[:,8:]/steps[:,None]).mean(axis=0)
    return np.array([t/v2, *(scores[:4]/t), scores[4]/t,
                     2*scores[2]/(3*v2), 2*scores[3]/(3*v2)])


if __name__=="__main__":
    data=np.loadtxt(sys.argv[1], ndmin=2)
    print("W rawESS T/V2 blind geodesic feasible_geodesic uniform_feasible class_size bound_geodesic bound_uniform")
    for w in sorted(set(data[:,0])):
        d=data[data[:,0]==w]
        assert len(set(d[:,1]))==len(d)>=3
        v=ratios(d)
        err=np.std([ratios(np.delete(d,i,axis=0)) for i in range(len(d))],axis=0)*np.sqrt(len(d)-1)
        ess=d[:,6].sum()**2/d[:,7].sum()
        print(int(w),f"{ess:.1f}",*(f"{a:.6f}({b:.6f})" for a,b in zip(v,err)))
