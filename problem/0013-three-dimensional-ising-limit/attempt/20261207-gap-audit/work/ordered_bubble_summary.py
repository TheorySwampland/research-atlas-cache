"""Whole-chain delete-one uncertainty for magnetic ratios at the original temperature."""
from pathlib import Path
import sys
import numpy as np

def estimate(group):
    z = group[:,5:] / group[:,3,None]
    g = z[:,0]
    g2 = (g.sum()**2-g@g)/(len(g)*(len(g)-1))
    t = z[:,1].mean()
    transfer, cut, cut_all, bare, mag, first = z[:,3:9].mean(axis=0)/t
    summary = [t/g2, transfer, cut, bare, cut/bare, mag, first, t/g2*first,
                     t/g2*transfer**2/(transfer+4*mag), cut_all]
    if z.shape[1]>9:
        joint = z[:,9].mean()/t
        old_den, new_den = transfer+4*mag, transfer+2*joint
        summary.extend([joint, old_den, new_den, t/g2*transfer**2/new_den,
                        old_den/new_den])
    return np.array(summary)

names = ['T/G2','s','depleted','bare','depleted/bare','magnetic_budget','first','first/G2',
         'moment/G2','depleted_before_taboo','joint_cost','split_den','joint_den',
         'joint/G2','joint/split_certificate']
for name in sys.argv[1:]:
    data = np.atleast_2d(np.loadtxt(Path(name)))
    for w in sorted(set(data[:,0])):
        group = data[data[:,0] == w]
        assert len(set(group[:,1])) == len(group) >= 3
        val = estimate(group)
        jk = [estimate(np.delete(group,i,axis=0)) for i in range(len(group))]
        err = np.std(jk,axis=0)*np.sqrt(len(group)-1)
        print(int(w),*(f'{k}={x:.6f}({y:.6f})' for k,x,y in zip(names,val,err)))
