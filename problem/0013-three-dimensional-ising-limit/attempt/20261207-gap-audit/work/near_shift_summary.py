"""Exact translation averages per sample, magnetic ratios with whole-chain jackknife."""
from collections import defaultdict
from math import sqrt
from pathlib import Path
import sys

def estimates(rows,offset):
    col=[sum(c) for c in zip(*rows)]
    mass=col[0]
    hit,near,credit,quarter,half,transport=col[1+6*offset:7+6*offset]
    assert abs(hit-transport)<1e-9*mass and near>hit
    return (hit/mass,near/mass,credit/(near-hit),quarter/(near-hit),half/(near-hit),credit/hit)

def main(path):
    groups=defaultdict(list)
    for line in Path(path).read_text().splitlines():
        if line.startswith('#'):continue
        w,chain,burn,draws,*row=map(float,line.split())
        assert len(row)==13
        groups[int(w)].append(row)
    names=('direct','near','neighbor_contact_given_miss','quarter_density_given_miss',
           'half_density_given_miss','contact_from_near_miss_share')
    print('side','radius',*(s+suffix for s in names for suffix in ('','_se')),sep='\t')
    for w,rows in sorted(groups.items()):
        for k,r in enumerate((1,w//8)):
            center=estimates(rows,k)
            jack=[estimates(rows[:i]+rows[i+1:],k) for i in range(len(rows))]
            output=[]
            for val,leave in zip(center,zip(*jack)):
                mean=sum(leave)/len(leave)
                err=sqrt((len(leave)-1)/len(leave)*sum((x-mean)**2 for x in leave))
                output.extend((val,err))
            print(w,r,*(f'{x:.10g}' for x in output),sep='\t')

if __name__=='__main__':
    main(sys.argv[1])
