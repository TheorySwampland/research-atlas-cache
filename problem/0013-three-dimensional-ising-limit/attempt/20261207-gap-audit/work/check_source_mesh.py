"""Same-host, same-chain magnetic margins for the endpoint and cluster truncations."""
import argparse
from pathlib import Path
import numpy as np

MESH = ('top4','top16','top64','top256','relative16','relative8','relative4',
        'diam64','diam32','diam16','mesh64','mesh32','mesh16','top64mesh32')
CUTS = ('one','w64','w32','w16')
FOUR = ['sampled_b','sampled_r']+[f'{field}_{cut}' for cut in CUTS for field in ('within','all4','blue4')]
RANK = ('SS','SQ','interference','P0','diagonal','tail1','tail2','tail4','tail8','tail16')
COLUMNS = ['W','chain','burn','sweeps','draws','S','B2','b',*MESH,*FOUR,*RANK]


def assemble(directory):
    output = []
    for file in sorted((directory/'raw').glob('*.txt')):
        m = np.loadtxt(file)
        f = np.loadtxt(directory/'four'/file.name)
        r = np.loadtxt(directory/'rank'/file.name)
        if not (np.allclose(m[:7], r[:7],rtol=1e-13,atol=1e-13)
                and np.array_equal(f[:4],m[:4])
                and np.allclose(f[5:8],m[4:7],rtol=1e-13,atol=1e-13)
                and np.isclose(m[7],m[6],rtol=1e-12,atol=1e-12)):
            raise ValueError(f'Mismatched native sample {file.name}')
        output.append([*m[:4],f[4],*m[4:7],*m[8:],*f[8:],*r[7:]])
    return np.array(output)


def estimate(rows):
    n=len(rows)
    col={label:rows[:,i] for i,label in enumerate(COLUMNS)}
    g=col['S']/col['sweeps']
    square=(g.sum()**2-g@g)/(n*(n-1))
    def mean(label): return (col[label]/col['sweeps']).mean()/square
    const=1-2*mean('B2')
    out={k:const+mean(k) for k in ('b',*MESH)}
    out['top64_and_diam16_lower']=const+mean('top64')+mean('diam16')-mean('b')
    out['sampled_b_margin']=const+mean('sampled_b')
    out['sampled_r_minus_exact']=mean('sampled_r')-mean('B2')
    for cut in CUTS:
        out['within_'+cut]=out['b']+mean('within_'+cut)-mean('sampled_b')
        out['all4_'+cut]=out['b']+mean('all4_'+cut)-mean('sampled_b')
        out['top2_all4_'+cut]=out['all4_'+cut]-2*mean('tail2')
        out['removed_r_'+cut]=mean('sampled_r')-mean('blue4_'+cut)
    for l in (1,2,4,8,16):
        out[f'centered_top{l}']=out['b']-2*mean(f'tail{l}')
        out[f'rank{l}_guarantee']=out['b']-mean('SS')/(2*l)
    out['two_var_S']=2*(mean('SS')-1)
    out['cov_SQ']=mean('SQ')-1
    out['interference']=mean('interference')
    out['two_diagonal']=2*mean('diagonal')
    identity=out['two_diagonal']-out['two_var_S']+out['cov_SQ']-out['interference']
    if not np.isclose(out['b'],identity,atol=1e-11): raise ValueError('Exact balance failed')
    return out


def summary(rows):
    estimates=estimate(rows);n=len(rows)
    if n<3 or len(np.unique(rows[:,1]))!=n: raise ValueError('Invalid chain IDs')
    deletes=[estimate(np.delete(rows,i,axis=0)) for i in range(n)]
    return {k:(v,np.sqrt(n-1)*np.std([d[k] for d in deletes])) for k,v in estimates.items()}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path',type=Path)
    parser.add_argument('--assemble',type=Path,help='Directory containing raw, four, rank probe outputs')
    args=parser.parse_args()
    if args.assemble:
        data=assemble(args.assemble)
        np.savetxt(args.path,data,fmt='%.16g',header=' '.join(COLUMNS))
    else: data=np.loadtxt(args.path,ndmin=2)
    if data.shape[1]!=len(COLUMNS):raise ValueError('Unexpected column count')
    for w in np.unique(data[:,0]):
        print('W',int(w))
        for key,(val,se) in summary(data[data[:,0]==w]).items():print(f'  {key:26} {val:.5f} ({se:.5f})')


if __name__=='__main__': main()
