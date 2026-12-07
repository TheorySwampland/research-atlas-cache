"""Summarize the native H weights with paired leave-one-whole-chain-out errors."""
import argparse
import numpy as np

FIXED=('core_x gate_distance gate_gt1 gate_far bound core_bound all_C joined_credit '
       'C counted_N geom_bound geom_off core_C fresh_p fresh_mu Np fresh_core '
       'fresh_old fresh_x fresh_near fresh_far replica_overlap').split()
SCALE=('1_32','1_16','1_8','1_4','1_2','1')
TAIL=('cert_inv complement_inv outside_bound gate_distance_C gate_gt1_C gate_far_C').split()
MED=('root_med med_gate_dist med_gate_gt1 star_bound both_bound med_bound star_x med_C '
     'fresh_median deep_med fresh_any_median fresh_nonempty_no_med').split()
FIELDS=FIXED+[f'{name}_{s}' for name in ('lap_Np','lap_mu','lap_core') for s in SCALE]+TAIL+MED
HEADER='W chain warm samples nonzero sumG H H2 '+' '.join(FIELDS)


def evaluate(d):
    per=d[:,5:]/d[:,3,None]
    h=per[:,1].mean();g=per[:,0]
    g2=(g.sum()**2-g@g)/(len(g)*(len(g)-1))
    v=dict(zip(FIELDS,per.mean(axis=0)[3:]/h))
    c=v['C']
    out={'T_over_G2':h/g2,'C':c,'all_C':v['all_C'],'root_core':v['core_x'],
         'root_gate_dist':v['gate_distance'],'root_gate_gt1':v['gate_gt1'],
         'root_gate_far':v['gate_far'],'visible_bound':v['bound'],'visible_core_bound':v['core_bound'],
         'previous_joined_return':v['joined_credit']*h/g2,'geom_return':2*v['cert_inv']*h/g2}
    for key in ('counted_N','fresh_p','fresh_mu','Np','fresh_core','fresh_old','fresh_x',
                'fresh_near','fresh_far','replica_overlap','geom_bound','geom_off',
                'core_C','gate_distance_C','gate_gt1_C','gate_far_C'):
        out[key+'_given_C']=v[key]/c
    out['root_median']=v['root_med'];out['med_gate_dist']=v['med_gate_dist'];out['med_gate_gt1']=v['med_gate_gt1']
    for key in MED[3:]:out[key+'_given_C']=v[key]/c
    out['fresh_median_share']=v['fresh_median']/v['fresh_mu']
    out['fresh_deep_med_share']=v['deep_med']/v['fresh_mu']
    out['count_dispersion_given_C']=(v['Np']-v['fresh_mu'])/c
    out['count_by_intensity']=v['fresh_mu']/v['Np']
    out['star_bound_ratio']=v['both_bound']/v['fresh_mu']
    out['median_bound_ratio']=v['med_bound']/v['fresh_median']
    out['fresh_far_share']=v['fresh_far']/v['fresh_mu']
    out['fresh_core_share']=v['fresh_core']/v['fresh_mu']
    out['fresh_old_share']=v['fresh_old']/v['fresh_mu']
    for name in ('lap_Np','lap_mu','lap_core'):
        for s,k in zip(SCALE,2.**np.arange(-5,1)):
            z=v[name+'_'+s]
            out[name+'_'+s]=z/c
            out['return_'+name+'_'+s]=2*np.e*k*z*h/g2
    for name in ('lap_Np','lap_mu'):
        for a,lo,hi in ((4,'1_2','1_8'),(8,'1_4','1_16'),(16,'1_8','1_32')):
            l=v[name+'_'+lo]/c
            out[f'cdf_{name}_{a}_lower']=max(0,(l-np.exp(-2))/(1-np.exp(-2)))
            stronger={4:'1',8:'1_2',16:'1_4'}[a]
            out[f'cdf_{name}_{a}_lower4']=max(0,(v[name+'_'+stronger]/c-np.exp(-4))/(1-np.exp(-4)))
            out[f'cdf_{name}_{a}_upper']=min(1,np.exp(.5)*v[name+'_'+hi]/c)
    return out


def main():
    p=argparse.ArgumentParser()
    p.add_argument('chain');p.add_argument('previous')
    args=p.parse_args()
    data,old=np.loadtxt(args.chain),np.loadtxt(args.previous)
    for row in data:
        other=old[(old[:,0]==row[0])&(old[:,1]==row[1])]
        assert len(other)==1
        np.testing.assert_array_equal(row[:8],other[0,:8])
        np.testing.assert_allclose(row[14:16],[other[0,16],other[0,9]],rtol=1e-14,atol=0)
    print('# Exact original H fields; full outer connection and credit rechecked within rounding.')
    print('# W observable value delete_chain_se')
    for w in np.unique(data[:,0]):
        d=data[data[:,0]==w];v=evaluate(d)
        js=[evaluate(np.delete(d,k,axis=0)) for k in range(len(d))]
        ess=(d[:,6]/d[:,3]).sum()**2/(d[:,7]/d[:,3]**2).sum()
        print(f'# W={int(w)} raw_ESS={ess:.5f}')
        for key,x in v.items():
            se=np.std([a[key] for a in js])*np.sqrt(len(d)-1)
            print(int(w),key,f'{x:.10g}',f'{se:.10g}')


if __name__=='__main__':
    main()
