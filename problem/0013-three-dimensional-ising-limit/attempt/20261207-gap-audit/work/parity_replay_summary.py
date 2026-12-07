"""Eight independent original-source chains per width, ratio-of-sums estimates."""
from math import cosh, log, sqrt
from pathlib import Path
import sys

names = ['connected','direct','near2','odd_connected','half_new','half_new_twice',
         'expanded_direct','expanded_union','paid_direct','paid_union','cheap_direct','cheap_union']
for k in (1,2,4):
    names += [f'{key}_k{k}' for key in ('density','lists_intersect','miss_shared','miss_near2','miss_shared_count')]
names += ['real_shared_count','real_near2_count']
prefix = ['W','chain','warm','sweeps','H','H2','G']
rho = 1 - 1/cosh(.221654626)
b = 2*rho-rho*rho
a0 = 1-(1-rho/2)**2
theta = log(b)/log(a0)

def load(path):
    return [list(map(float,v.split())) for v in path.read_text().splitlines() if v.strip() and not v.startswith('#')]

def stat(rows):
    ht = sum(r[4] for r in rows)
    value = [sum(r[7+i] for r in rows)/ht for i in range(len(names))]
    p0,m,r = value[3:6]
    value.append(p0 + (m**(2-theta)/r**(1-theta) if r>0 else 0))
    value.append(r/m if m>0 else 0)
    return value

if __name__ == '__main__':
    dst=Path(sys.argv[1])
    if len(sys.argv)>2:
        rowfiles=Path(sys.argv[2])
        lines=[(rowfiles/f'{w}-{k}').read_text().strip() for w in (16,24,32,48) for k in range(8)]
        (dst/'parity-replay-chain.tsv').write_text('# '+' '.join(prefix+names)+'\n'+'\n'.join(lines)+'\n')
    rows=load(dst/'parity-replay-chain.tsv')
    outputs=['# W field estimate chain_delete_one_se']
    for w in (16,24,32,48):
        rr=[r for r in rows if r[0]==w]
        assert len(rr)==8 and {int(r[1]) for r in rr}==set(range(8))
        v=stat(rr)
        leave=[stat(rr[:i]+rr[i+1:]) for i in range(8)]
        for i,key in enumerate(names+['entropy_bound','twice_over_once']):
            vals=[x[i] for x in leave];avg=sum(vals)/8
            se=sqrt(7/8*sum((y-avg)**2 for y in vals))
            outputs.append(f'{w} {key} {v[i]:.10f} {se:.10f}')
    (dst/'parity-replay-summary.tsv').write_text('\n'.join(outputs)+'\n')
