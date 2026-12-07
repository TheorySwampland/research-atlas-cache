"""Chain-deletion ratio estimates for odd and integer current statistics."""
from pathlib import Path
from math import sqrt
import sys

names=['H','H2','physical','odd_union','all_one','across','within_physical','within_odd','paired_difference']
groups=['all','separated']
def load(path):
    return [list(map(float,line.split())) for line in path.read_text().splitlines() if line.strip() and not line.startswith('#')]
def stats(rows,start):
    v=[sum(r[i] for r in rows) for i in range(start,start+9)]
    H,H2,P,E,T,X,F,S,D=v
    return [P/H,E/H,T/H,X/H,F/H,S/H,(T+1.5*X)/H,D/H,(E/P if P else 0),((S/F) if F else 0)]
if __name__=='__main__':
    dst=Path(sys.argv[1])
    if len(sys.argv)>2:
        raw=Path(sys.argv[2])
        header='# W id warm sweeps '+' '.join(g+'_'+k for g in groups for k in names)
        (dst/'odd-pair-chain.tsv').write_text(header+'\n'+''.join((raw/f'{w}-{i}').read_text() for w in (16,24,32,48) for i in range(8)))
    rows=load(dst/'odd-pair-chain.tsv')
    measures=names[2:8]+['parity_estimator','paired_difference','odd_fraction','within_odd_fraction']
    out=['# W group measure estimate chain_delete_one_se']
    for w in (16,24,32,48):
        rr=[r for r in rows if r[0]==w];assert [r[1] for r in rr]==list(range(8))
        for g in range(2):
            col=4+9*g
            point=stats(rr,col)
            leave=[stats(rr[:i]+rr[i+1:],col) for i in range(8)]
            for k,name in enumerate(measures):
                values=[v[k] for v in leave];m=sum(values)/8
                se=sqrt(7/8*sum((v-m)**2 for v in values))
                out.append(f'{w} {groups[g]} {name} {point[k]:.10f} {se:.10f}')
    (dst/'odd-pair-summary.tsv').write_text('\n'.join(out)+'\n')
