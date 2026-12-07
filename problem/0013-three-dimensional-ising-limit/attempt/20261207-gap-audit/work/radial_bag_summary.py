"""Summarize paired radial-decomposition counts and whole-chain jackknife errors."""
import sys
import numpy as np

def ratios(rows):
    a=rows[:,8:].sum(axis=0)/rows[:,6].sum()
    giant=a[1]
    return np.r_[a,[a[2+j]/giant for j in (10,11,12)],
                 [a[15+j]/giant for j in (10,11,12)],a[31:34]/giant]

names=['old_diam','giant']
single=['bag','gate','number','small4','small8','small12','K4','K8','anchor_dist',
        'anchor2','giant_small8','giant_scaled','giant_shrank']
for prefix in ('physical','graph'):
    names.extend(prefix+'_'+name for name in single)
names+=['any4','any8','any12','giant_any8','giant_any_scaled','giant_any_shrank','anyK4','anyK8','center_dist','best_bag']
for prefix in ('physical','graph','any'):
    names.extend(prefix+'_given_giant_'+name for name in ('small8','scaled','shrank'))

if __name__=='__main__':
    d=np.loadtxt(sys.argv[1],ndmin=2)
    for w in sorted(set(d[:,0])):
        rows=d[d[:,0]==w]
        assert len(rows)>=2;v=ratios(rows)
        e=np.std([ratios(np.delete(rows,i,axis=0)) for i in range(len(rows))],axis=0)*np.sqrt(len(rows)-1)
        assert len(v)==len(names)
        print('W',int(w),'ESS',round(rows[:,6].sum()**2/rows[:,7].sum(),1))
        for name,a,b in zip(names,v,e):print(f'{name}\t{a:.6g}\t{b:.3g}')
