"""Delete-one-chain jackknife; G² uses products of different chain means."""
from pathlib import Path
import sys
import numpy as np

def ratios(rows):
    s=rows[:,4]/rows[:,3]
    denominator=(s.sum()**2-s@s)/(len(s)*(len(s)-1))
    sums=(rows[:,5:]/rows[:,3,None]).mean(axis=0)/denominator
    if len(sums)==8:
        r,p0,b,*gain=sums
        return np.array([p0,2*r-b,*gain,2*r-b-gain[1]])
    r,p0,b,c1,check,c2,c4,c8,mixed,first,last,empty,integral,exact_pure,unsigned=sums
    cap=2*r-b
    return np.array([p0,cap,cap-c1,cap-c2,cap-c4,cap-c8,mixed,c1,c2,c4,c8,
                     cap-mixed,empty,integral,2*r-exact_pure-integral])
def estimates(rows):
    assert len(set(rows[:,1]))==len(rows)>=3
    jack=np.array([ratios(np.delete(rows,i,axis=0)) for i in range(len(rows))])
    return ratios(rows),np.sqrt(len(rows)-1)*jack.std(axis=0)
if __name__=="__main__":
    for name in sys.argv[1:]:
        data=np.loadtxt(name,ndmin=2)
        print(Path(name).name)
        if data.shape[1]==13:
            print("W direct pure degree_0 degree_1 degree_2 degree_3 full cap_degree_1")
        else:
            print("W direct pure cap_1 cap_2 cap_4 cap_8 mixed c1 c2 c4 c8 cap_full degree_0 integrated_c1 integrated_cap")
        for w in sorted(set(data[:,0])):
            v,e=estimates(data[data[:,0]==w])
            print(int(w), *(f"{x:.4f}({s:.4f})" for x,s in zip(v,e)))
