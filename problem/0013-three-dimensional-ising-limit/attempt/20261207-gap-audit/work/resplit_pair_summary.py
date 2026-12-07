"""Paired whole-chain deletion, using the same G,T,H2 as the previous five-box run."""
import argparse
import numpy as np

LABELS=('median joined direct inside xhit rank_bound cut_bound point_bound '
        'q direct_p inside_p rank_p cut_p point_p mean_rank cheap_credit cheap_q '
        'cheap_rank_credit cheap_rank_p wait2 wait4 wait8 wait16 wait32 wait_gt4 wait_ge32 '
        'mix2 mix4 mix8 mix16 mix32 mixN mix_ge32 mix2N_capped mix_gt_halfN').split()
HEADER='W chain warm samples nonzero sumG H H2 '+' '.join(LABELS)
RATIOS = ('joined','direct','inside','xhit','rank_bound','cut_bound','point_bound',
          'cheap_credit','cheap_rank_credit','wait2','wait4','wait8','wait16','wait32','mix2','mix4','mix8','mix16','mix32','mixN')


def estimate(d):
    per = d[:, 5:] / d[:, 3, None]
    z = per.mean(axis=0)
    v = per[:, 0]
    norm = (v.sum()**2 - v@v) / (len(v)*(len(v)-1))
    out = dict(zip(LABELS, z[3:]/z[1]))
    out['prefactor'] = z[1]/norm
    for k in ('median', *RATIOS):
        out['return_'+k] = out[k]*out['prefactor']
    out['gain_joined_median']=out['joined']/out['median']
    out['gain_mix32_joined']=out['mix32']/out['joined']
    out['gain_mix32_median']=out['mix32']/out['median']
    out['gain_mix32_wait32']=out['mix32']/out['wait32']
    out['gain_wait32_joined']=out['wait32']/out['joined']
    out['gain_wait32_median']=out['wait32']/out['median']
    out['joint_inside_fraction']=out['inside']/out['joined']
    out['rank_certified_fraction']=out['rank_bound']/out['joined']
    out['cheap_fraction']=out['cheap_credit']/out['joined']
    out['wait_ge32_fraction']=out['wait_ge32']/out['joined']
    return out


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('chain')
    ap.add_argument('previous')
    opt=ap.parse_args()
    data,old=np.loadtxt(opt.chain),np.loadtxt(opt.previous)
    for row in data:
        other=old[(old[:,0]==row[0])&(old[:,1]==row[1])]
        assert len(other)==1
        np.testing.assert_array_equal(row[:8],other[0,:8])
        # Original pair-median scorer is on column 11, F0 on column 8 here.
        np.testing.assert_allclose(row[8],other[0,11],rtol=2e-15,atol=0)
    print(f'# Matched original weight fields and earlier median in {len(data)} source chains.')
    print('# W label estimate chain_jackknife_se')
    for w in np.unique(data[:,0]):
        rows=data[data[:,0]==w]
        vals=estimate(rows)
        deletes=[estimate(np.delete(rows,i,axis=0)) for i in range(len(rows))]
        ess=(rows[:,6]/rows[:,3]).sum()**2/(rows[:,7]/rows[:,3]**2).sum()
        print(f'# W={int(w)} raw_ESS={ess:.4f}')
        for k,v in vals.items():
            se=np.std([a[k] for a in deletes])*np.sqrt(len(rows)-1)
            print(int(w),k,f'{v:.10g}',f'{se:.10g}')


if __name__=='__main__':
    main()
