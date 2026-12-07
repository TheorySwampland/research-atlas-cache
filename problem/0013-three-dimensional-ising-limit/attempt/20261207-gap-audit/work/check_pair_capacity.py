"""Finite-host magnetic-pair capacity and fourth-cumulant lower-bound estimators."""
from pathlib import Path
import numpy as np
import sys


def estimate(x):
    step, var, qx, *extra = x.sum(axis=0)[0]
    q = x.sum(axis=0)[:,3:]
    prob, count, energy, potentials, mixed = q.T
    used = prob>0
    if np.any((energy[used]<=0)|(mixed[used]<=0)):
        raise ValueError('pooled nonempty bin has zero denominator')
    capacity = (var/step)/qx * np.sum(count[used]**2/energy[used])
    weighted = 4*step/var**2 * np.sum(potentials[used]**2/mixed[used])
    return np.array([var/step,qx/step,prob.sum()/qx,count.sum()/qx,capacity,weighted,
                     count.sum()/step,energy.sum()/step,count.sum()**2/(step*energy.sum())])


def report(paths):
    data = np.concatenate([np.loadtxt(p,ndmin=2,comments='#') for p in paths])
    for w in sorted(set(data[:,0])):
        sample = data[data[:,0]==w]
        sample = sample[np.lexsort((sample[:,4],sample[:,2],sample[:,1]))].reshape(-1,4,sample.shape[1])
        if np.any(sample[:,:,4]!=np.arange(4)):raise ValueError('incomplete magnetic-pair batch')
        # One variance & endpoint mass per sweep appear unchanged in each count bin.
        ch = sample[:,0,1]
        x=sample[:,:,[3,5,6,7,8,9,10,11]]
        if np.any(x[:,:,:3]!=x[:,0:1,:3]):raise ValueError('inconsistent batch metadata')
        err=[]
        for group in (ch,np.arange(len(x))):
            ids=np.unique(group)
            drop=np.array([estimate(x[group!=i]) for i in ids])
            err.append(np.sqrt((len(ids)-1)/len(ids)*((drop-drop.mean(axis=0))**2).sum(axis=0)))
        counts=(x[:,:,-1]>0).sum(axis=0)
        print(int(w), int(x[:,0,0].sum()),estimate(x),np.maximum(*err),counts)


if __name__=='__main__':
    output=Path(__file__).resolve().parents[1]/'output'
    if len(sys.argv)>1:
        report(sys.argv[1:])
    else:
        from check_single_cut import report as activation_report
        def local_red(a):
            steps, unused, psi, bridge, site=a.sum(axis=0)
            return np.array([bridge,site,bridge-psi])/steps
        for name in ('pair-capacity-batch.tsv','pair-capacity-inner.tsv'):
            print(name,'V_H v_X nonempty mean_count capacity fourth M1 M2 M1²/M2')
            report([output/name])
        print('activation-inner.tsv','D_local M1 D_local-v_X')
        activation_report(output/'activation-inner.tsv',local_red)
