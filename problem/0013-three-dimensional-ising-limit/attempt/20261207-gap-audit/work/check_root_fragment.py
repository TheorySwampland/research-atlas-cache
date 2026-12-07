"""Recompute the rooted physical-FK lower bound and paired errors from batch sums."""
from pathlib import Path
import sys

import numpy as np


def statistics(chains):
    data=np.concatenate(chains)
    total=data.sum(0)
    def calc(r):
        sweeps=r[5]; g=r[7]/sweeps; varf=r[9]/sweeps
        lower=8*r[13]/sweeps/(varf*varf)
        return np.array([g, varf, g/varf, r[13]/r[7]/varf,
                         lower, (8*r[14]/sweeps)/(varf*varf),
                         (8*r[15]/sweeps)/(varf*varf),
                         r[15]/r[13],r[16]/r[15] if r[15] else 0,
                         r[17]/r[15] if r[15] else 0,r[19]/r[7],
                         (4*r[12]/sweeps)/(varf*varf),r[20]/r[7],r[21]/r[7],
                         (r[20]-r[21])/r[7]])
    def err(blocks):
        arr=np.array([calc(total-b) for b in blocks])
        return arr.std(axis=0)*np.sqrt(len(blocks)-1)
    return calc(total),np.maximum(err(data),err([a.sum(0) for a in chains])),total


if __name__=='__main__':
    p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'output'/'root-fragment-batch.tsv'
    data=np.loadtxt(p,skiprows=1)
    print('W sweeps accepted Kish-weight-count any-large-count; G V_H G/V_H '
          'E_root_delta/V_H lower direct split split_fraction large_fraction top2_fraction '
          'P_root_large true_rooted_U4 occupancy root_check difference')
    for w in sorted(set(data[:,0])):
        d=data[data[:,0]==w]; chains=[d[d[:,1]==c] for c in sorted(set(d[:,1]))]
        v,se,t=statistics(chains)
        print(int(w),int(t[5]),int(t[6]),round(t[7]**2/t[8],1),int(t[18]),
              ' '.join(f'{a:.7g}({b:.2g})' for a,b in zip(v,se)))

    threshold=p.with_name('root-fragment-threshold.tsv')
    if threshold.is_file() and len(threshold.read_text().splitlines())>1:
        data=np.loadtxt(threshold,skiprows=1)
        print('Absolute threshold: W epsilon P(two daughters) lower_from_indicator '
              'lower_from_single_largest_pair.')
        for w in sorted(set(data[:,0])):
            d=data[data[:,0]==w]
            group=[d[d[:,1]==c] for c in sorted(set(d[:,1]))]
            t=d.sum(0);ref=d[0,10]
            for j,epsilon in enumerate([1/16,1/8,1/4]):
                def calc(r):
                    v=r[9]/r[5];f=r[11+2*j]
                    return np.array([f/r[7],16*epsilon*epsilon*ref*f/r[5]/v**2,
                                     8*r[12+2*j]/r[5]/v**2])
                def js(blocks):
                    return np.std([calc(t-b) for b in blocks],axis=0)*np.sqrt(len(blocks)-1)
                err=np.maximum(js(d),js([a.sum(0) for a in group]))
                print(int(w),epsilon,' '.join(f'{x:.7g}({e:.2g})' for x,e in zip(calc(t),err)))
