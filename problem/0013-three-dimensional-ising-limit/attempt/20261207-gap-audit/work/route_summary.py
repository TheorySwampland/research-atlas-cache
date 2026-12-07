from math import sqrt
from statistics import mean
from pathlib import Path
import sys

labels=('complete','ordinary_internal','ordinary_clear','single_internal','all_internal',
        'single_clear','all_clear','long_single_internal','long_all_internal',
        'long_single_clear','long_all_clear')
def values(rows):
    ratio=lambda i: sum(r[i] for r in rows)/sum(r[4] for r in rows)
    v=[ratio(i) for i in range(5,16)]
    return dict(zip(labels,v))|{'gain_internal':v[4]-v[1], 'gain_clear':v[6]-v[2],
        'long_gain_clear':v[10]-v[2], 'long_gain_internal':v[8]-v[1]}
def report(path):
    rows=[list(map(float,s.split())) for s in Path(path).read_text().splitlines() if s.strip() and not s.startswith('#')]
    for w in sorted({r[0] for r in rows}):
        group=[r for r in rows if r[0]==w];n=len(group)
        assert len({r[1] for r in group})==n and len({r[3] for r in group})==1
        full=values(group);leave=[values(group[:i]+group[i+1:]) for i in range(n)]
        print(int(w))
        for k in full:
            a=[d[k] for d in leave];err=sqrt((n-1)/n*sum((x-mean(a))**2 for x in a))
            print(f'{k:22} {full[k]:.6f} {err:.6f}')
if __name__=='__main__': report(sys.argv[1])
