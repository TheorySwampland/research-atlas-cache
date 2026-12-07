"""Whole-chain ratio estimates for the native single-root witness bounds."""
import sys
import numpy as np

def estimate(d):
    v=(d[:,4:]/d[:,3,None]).mean(axis=0)
    h=v[0];g=v[4]
    out={'direct':v[2]/h,'same_2cube':v[3]/h,'source_sites':v[5]/g,
         'source_edges':v[6]/g,'thermal_log_derivative':v[7]/g,
         'derivative_per_source_edge':v[7]/v[6]}
    for kind,off in [('point',8),('cell',14),('grid',20)]:
        for i,nm in enumerate(('plain','quarter','half')):
            out[kind+'_'+nm]=v[off+i]**2/(h*v[off+3+i]) if v[off+3+i] else 0.
        out[kind+'_gain']=out[kind+'_quarter']-out[kind+'_plain']
    out['point_first']=v[8]/h;out['point_second']=v[11]/h
    out['grid_first']=v[20]/h;out['grid_second']=v[23]/h
    out['stratum_bound']=sum(x*x/(h*y) for x,y in zip(v[26:32],v[32:38]) if y>0)
    out['stratum_gain']=out['stratum_bound']-out['point_plain']
    for i,m in enumerate((1,2,4,8)):
        out[f'grid_actual_ge{m}']=v[44+i]/h
    return out


def main():
    d=np.loadtxt(sys.argv[1]);old=np.loadtxt(sys.argv[2])
    for row in d:
        prev=old[(old[:,0]==row[0])&(old[:,1]==row[1])]
        assert len(prev)==1
        np.testing.assert_array_equal(row[:4],prev[0,:4])
        np.testing.assert_array_equal(row[[4,5,6,8]],prev[0,[6,7,12,4]])
    print('# W observable estimate delete_one_chain_se')
    for w in np.unique(d[:,0]):
        rows=d[d[:,0]==w];n=len(rows);v=estimate(rows)
        jk=[estimate(np.delete(rows,j,axis=0)) for j in range(n)]
        raw=rows[:,4]/rows[:,3];sq=rows[:,5]/rows[:,3]**2
        print(f'# W={int(w)} raw_ESS={sum(raw)**2/sum(sq):.3f}, native weights, G and direct-hit totals exactly reproduced')
        for name,x in v.items():
            error=np.std([j[name] for j in jk])*np.sqrt(n-1)
            print(int(w),name,f'{x:.10g}',f'{error:.10g}')


if __name__=='__main__':
    main()
