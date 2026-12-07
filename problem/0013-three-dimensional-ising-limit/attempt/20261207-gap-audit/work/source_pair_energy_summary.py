"""Original magnetic weighting, independent-chain G² and paired whole-chain errors."""
import argparse
import numpy as np

BASE=('connected old_credit direct in_D direct_credit root_credit root_hit n_direct n_median '
      'n_same_median n_far n_far_same N one_source neither_source n_global direct_one '
      'direct_eight old_median energy_direct size_r size_b').split()
LABELS=BASE+['pairs_'+str(s) for s in (0,1,2,4,8,16,32,64,128)]+(
    'energy inverse_energy peak_energy diag_energy threshold16 threshold64 threshold256').split()
LABELS+=('major_n major_hit major_reported major_rooted volume_1 volume_2 volume_4 '
         'near_I_1 near_I_2 near_I_4 volume_return_1 volume_return_2 volume_return_4 '
         'near_return_1 near_return_2 near_return_4 X_near_1 X_near_2 shell_mass '
         'shell_count shell_0 shell_le1 shell_le2 shell_far shell_n shell_n4 shell_n8 shell_two').split()
HEADER='W chain warm samples nonzero sumG H H2 '+' '.join(LABELS)


def estimate(d):
    p=d[:,5:]/d[:,3,None]
    h=p[:,1].mean()
    g=p[:,0];g2=(g.sum()**2-g@g)/(len(g)*(len(g)-1))
    v=dict(zip(LABELS,p.mean(axis=0)[3:]/h))
    direct=v['direct'];ed=v['energy_direct']
    out={'T_over_G2':h/g2,'P_connected':v['connected'],'P_direct':direct,
         'direct_in_connected':direct/v['connected'],'in_D_given_direct':v['in_D']/direct,
         'X_hit_given_direct':v['root_hit']/direct,'root_overlap_size':v['n_direct']/direct,
         'augmented_size':v['N']/direct,'bare_share':v['n_direct']/v['N'],
         'one_true_share':v['one_source']/v['N'],'zero_true_share':v['neither_source']/v['N'],
         'in_median_fraction':v['n_median']/v['n_direct'],'in_same_median_fraction':v['n_same_median']/v['n_direct'],
         'far_fraction':v['n_far']/v['n_direct'],'far_same_median_fraction':v['n_far_same']/v['n_direct'] if v['n_direct'] else 0,
         'far_same_given_far':v['n_far_same']/v['n_far'] if v['n_far'] else 0,
         'return_direct':v['direct_credit']*h/g2,'return_rooted':v['root_credit']*h/g2,
         'rooted_minus_direct':(v['root_credit']-v['direct_credit'])*h/g2,
         'return_all_once':v['old_credit']*h/g2,'energy_given_direct':v['energy']/ed,
         'inverse_energy_given_direct':v['inverse_energy']/ed,
         'energy_index':2*v['inverse_energy']*h/g2,
         'diagonal_share_mass':v['pairs_0']/v['energy'],'diagonal_share_event':v['diag_energy']/ed,
         'energy_cdf16':v['threshold16']/ed,'energy_cdf64':v['threshold64']/ed,
         'energy_cdf256':v['threshold256']/ed,'mean_bare_source_size':(v['size_r']+v['size_b'])/(2*ed)}
    for s in (0,1,2,4,8,16,32,64,128):
        out[f'M{s}_given_direct']=v['pairs_'+str(s)]/ed
    out.update(major_return=v['major_reported']*h/g2,
               major_rooted_return=v['major_rooted']*h/g2,
               major_exact_root_given_direct=v['shell_mass']/direct,
               major_count_given_direct=v['major_n']/direct,
               major_direct_share=v['major_n']/v['n_direct'],
               major_return_share=v['major_reported']/v['direct_credit'])
    for radius in (1,2,4):
        for field in ('volume','near_I'):
            key=field+'_'+str(radius);out[key+'_given_direct']=v[key]/ed
        for field in ('volume_return','near_return'):
            key=field+'_'+str(radius);out[key]=v[key]*h/g2
    for key in ('shell_count','shell_0','shell_le1','shell_le2','shell_far',
                'shell_n','shell_n4','shell_n8','shell_two'):
        out[key+'_given_major_root']=v[key]/v['shell_mass']
    return out


def main():
    args=argparse.ArgumentParser()
    args.add_argument('data');args.add_argument('previous')
    a=args.parse_args();data=np.loadtxt(a.data);previous=np.loadtxt(a.previous)
    for row in data:
        old=previous[(previous[:,0]==row[0])&(previous[:,1]==row[1])]
        assert len(old)==1
        np.testing.assert_array_equal(row[:8],old[0,:8])
        np.testing.assert_allclose(row[[8,9,10,11,12]],[old[0,16],old[0,9],old[0,17],old[0,18],old[0,11]],rtol=2e-14)
    print('# Original H fields identical; raw events and inverse-N credits reproduced within roundoff.')
    print('# W observable estimate delete_one_chain_se')
    for w in np.unique(data[:,0]):
        d=data[data[:,0]==w];v=estimate(d)
        js=[estimate(np.delete(d,i,axis=0)) for i in range(len(d))]
        ess=(d[:,6]/d[:,3]).sum()**2/(d[:,7]/d[:,3]**2).sum()
        print(f'# W={int(w)} raw_ESS={ess:.5f}')
        for k,value in v.items():
            se=np.std([x[k] for x in js])*np.sqrt(len(d)-1)
            print(int(w),k,f'{value:.10g}',f'{se:.10g}')


if __name__=='__main__':
    main()
