"""Magnetic-weight ratios and delete-one-group errors for exact all-center calculations."""
import sys
import numpy as np

names=['unique','width3','width4','solved','large100','large300','new','in_solved_block',
       'global_map_certified','sample_hit','integrated_hit','certified_integrated_hit','new_hit','large100_hit',
       'size_mass','work_mass','rank_mass']
def ratio(d):
    wt=d[:,6].sum()
    return d[:,8:25].sum(axis=0)/wt
if __name__=='__main__':
    full=np.loadtxt(sys.argv[1],ndmin=2)
    for w in sorted(set(full[:,0])):
        b=full[full[:,0]==w];out=ratio(b)
        jk=np.std([ratio(np.delete(b,i,axis=0)) for i in range(len(b))],axis=0)*np.sqrt(len(b)-1)
        print('W',int(w),'ESS',b[:,6].sum()**2/b[:,7].sum())
        for n,t,s in zip(names,out,jk): print(f'{n}\t{t:.7g}\t{s:.3g}')
        print('largest_size/rank/work, total cross-checks:',*(b[:,25:28].max(0).astype(int)),int(b[:,28].sum()))
