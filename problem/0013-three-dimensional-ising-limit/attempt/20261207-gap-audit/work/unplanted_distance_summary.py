"""Ratio estimators with complete independently seeded chains deleted for the errors."""
import sys
import numpy as np

RADII = (0, 1, 2, 4, 8)
GROUPS = ('all', 'separated_eighth', 'separated_quarter')
BASE = ['weight','weight2','connected','repeated','distance','miss_distance']
FIELDS = BASE + [f'near_{r}' for r in RADII] + [f'far_connected_{r}' for r in RADII]
PACK = [f'{field}_r{r}_m{m}' for field in ('greedy','greedy_miss','greedy_disjoint') for r in (2,4) for m in (2,4)]
HEADER = 'W chain warm sweeps G fourth ' + ' '.join(f'{g}_{k}' for g in GROUPS for k in FIELDS)+' '+' '.join(f'{g}_{k}' for g in GROUPS for k in PACK)


def estimates(d):
    p = (d[:, 4:]/d[:, 3, None]).mean(axis=0)
    g = d[:, 4]/d[:, 3]
    g2 = (g.sum()**2 - g@g)/(len(g)*(len(g)-1))
    out = {}
    for i, group in enumerate(GROUPS):
        v = dict(zip(FIELDS,p[2+16*i:2+16*(i+1)]))
        h = v['weight'];conn = v['connected']
        put = lambda key, val: out.update({(group,key):val})
        put('sector_probability',h/p[2]);put('connected',conn/h);put('repeated',v['repeated']/h)
        put('mean_distance',v['distance']/h);put('miss_mean_distance',v['miss_distance']/(h-conn))
        if i==0:
            spin = (3-p[1]/g2)/2
            put('connected_from_spin',spin);put('spin_minus_current',spin-conn/h)
            put('replica_weight_over_crosschain_G2',h/g2)
        for r in RADII:
            near=v[f'near_{r}'];farconn=v[f'far_connected_{r}']
            put(f'near_{r}',near/h);put(f'far_connected_{r}',farconn/h)
            put(f'miss_cdf_{r}',0. if r==0 else (near-conn+farconn)/(h-conn))
            put(f'connected_share_far_{r}',farconn/conn)
        if len(p)>50:
            packed=dict(zip(PACK,p[50+12*i:62+12*i]))
            for key,value in packed.items():
                put(key,value/h)
            for r in (2,4):
                for m in (2,4):
                    k=f'r{r}_m{m}';count=packed['greedy_'+k]
                    missed = packed['greedy_miss_'+k]
                    returned = count - missed
                    put('miss_given_greedy_'+k, missed/count if count else np.nan)
                    put('full_deficit_from_greedy_'+k, 2*returned/p[2])
                    put('sector_connected_share_from_greedy_'+k, returned/conn if conn else np.nan)
    return out


def main():
    rows = np.loadtxt(sys.argv[1],ndmin=2)
    print('# W group observable estimate delete_one_chain_se')
    for w in np.unique(rows[:,0]):
        d=rows[rows[:,0]==w]
        assert len(set(d[:,1]))==len(d) and len(d)>2
        v=estimates(d);n=len(d)
        jack=[estimates(np.delete(d,i,axis=0)) for i in range(n)]
        for i,group in enumerate(GROUPS):
            raw=d[:,6+16*i]/d[:,3];square=d[:,7+16*i]/d[:,3]**2
            print(f'# W={int(w)} {group} raw_weight_ESS={raw.sum()**2/square.sum():.5f} chains={n}')
        for (group,k),val in v.items():
            se=np.std([x[group,k] for x in jack])*np.sqrt(n-1)
            print(int(w),group,k,f'{val:.10g}',f'{se:.10g}')


if __name__=='__main__':
    main()
