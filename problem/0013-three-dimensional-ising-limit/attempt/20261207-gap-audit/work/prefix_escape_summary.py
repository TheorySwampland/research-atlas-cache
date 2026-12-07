"""Joint diagnostics and whole-chain delete-one errors."""
import sys
import numpy as np

labels=('T/G2','single_escape','all3_aug_escape','pair_escape','first_D','first_full',
        'all_pair_hit','all_far1','all_far2','all_far4','E_joint_sites','joint_far1','joint_far2',
        'joint_far4','far2_no_joint','far4_no_joint','eligible_count','dist_min','dist_med','dist_max',
        'span','all_eligible','first_all_far1','first_all_far2','first_all_far4','first_med_far2',
        'first_med_far4','span_gt1','span_gt2','span_gt4','eligible_max','cubic/G2','square/G2','fullfirst/G2','sample_jensen_difference/G2')

def estimate(g):
    m=g[:,5:]/g[:,3,None]
    v=m[:,0];n=len(v)
    v2=(v.sum()**2-v@v)/(n*(n-1))
    t=m[:,1].mean()
    a=m[:,3:].mean(axis=0)/t
    return np.r_[t/v2,a,t/v2*a[1],t/v2*a[2]**2,t/v2*a[4],t/v2*(a[1]-a[0]**3)]

if __name__=='__main__':
    data=np.loadtxt(sys.argv[1])
    if len(sys.argv)>2:
        old=np.loadtxt(sys.argv[2])
        for row in data:
            ref=old[(old[:,0]==row[0])&(old[:,1]==row[1])]
            assert ref.shape[0]==1
            np.testing.assert_allclose(row[:8],ref[0,:8],rtol=1e-13,atol=1e-13)
            np.testing.assert_allclose(row[11],ref[0,10],rtol=1e-13,atol=1e-13)
    print('# W\tquantity\tvalue\twhole_chain_jackknife')
    for w in sorted(set(data[:,0])):
        group=data[data[:,0]==w]
        assert len(set(group[:,1]))==len(group)>=3
        score=estimate(group)
        err=np.std([estimate(np.delete(group,j,axis=0)) for j in range(len(group))],axis=0)*np.sqrt(len(group)-1)
        assert len(labels)==len(score)
        for name,s,e in zip(labels,score,err):print(int(w),name,f'{s:.8f}',f'{e:.8f}',sep='\t')
