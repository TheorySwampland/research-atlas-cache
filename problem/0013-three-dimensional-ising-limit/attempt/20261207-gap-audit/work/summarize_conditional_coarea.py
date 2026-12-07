"""Ratio of independent graph-pair chain means, with delete-one-chain jackknife."""
from pathlib import Path
from math import sqrt
from statistics import mean
import sys

REGIONS=('all internal','off magnetic support','central slab')
STATS=('E N','E N²','cell Cauchy','32-component union','union upper','union lower',
       'maximum in each cell','graph Cauchy','annealed Cauchy','N per hit (lower)',
       'size-biased N','untraced mass upper','max/union upper')

def quantities(rows,region):
    h=mean(r[6]/r[3] for r in rows)
    v=[mean(r[j]/r[3] for r in rows)/h for j in range(9+8*region,17+8*region)]
    m,m2,cell,traced,upper,lower,top,graph=v
    return v+[m*m/m2 if m2 else 0,m/upper if upper else 0,m2/m if m else 0,
              upper-lower,top/upper if upper else 0]

def summarize(rows,region):
    vals=quantities(rows,region);n=len(rows)
    js=[quantities(rows[:i]+rows[i+1:],region) for i in range(n)]
    return {k:(x,sqrt((n-1)/n*sum((t-mean(rep))**2 for t in rep)))
            for k,x,rep in zip(STATS,vals,zip(*js))}

def read(path):
    return [list(map(float,line.split())) for line in Path(path).read_text().splitlines()
            if line and not line.startswith('#')]

def distance(rows):
    n=len(rows)
    def values(rs):
        h=mean(r[6]/r[3] for r in rs)
        return [mean(r[j]/r[3] for r in rs)/h for j in range(33,41)]
    vals=values(rows);jk=[values(rows[:i]+rows[i+1:]) for i in range(n)]
    return [(v,sqrt((n-1)/n*sum((t-mean(rep))**2 for t in rep))) for v,rep in zip(vals,zip(*jk))]

if __name__=='__main__':
    rows=read(sys.argv[1])
    for width in sorted({r[0] for r in rows}):
        rs=[r for r in rows if r[0]==width]
        print('W %d, %d pairs, maximum candidates per cell %d'%(width,len(rs),max(r[8] for r in rs)))
        for j,region in enumerate(REGIONS):
            print(' ',region)
            for name,(x,se) in summarize(rs,j).items():
                print('    %-22s %.9f (%.9f)'%(name,x,se))
        if len(rs[0])==41:
            d=distance(rs)
            for i,divisor in enumerate((32,16,8,4)):
                print('  distance ceil(W/%d), lower %.9f (%.9f), omitted upper %.9f'%(divisor,*d[2*i],d[2*i+1][0]-d[2*i][0]))
