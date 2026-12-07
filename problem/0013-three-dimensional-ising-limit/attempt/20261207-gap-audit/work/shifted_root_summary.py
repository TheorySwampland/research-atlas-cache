"""Summarize independent chains, retaining covariance of the two template choices."""
from collections import defaultdict
from math import exp, sqrt
from pathlib import Path
import sys

def squared_mass(side, width):
    def bump(x):
        return exp(1-1/(1-x*x)) if abs(x)<1 else 0.
    a=[bump((2*i+1-side)/width) for i in range(side)]
    return (side*sum(x*x for x in a)/sum(a)**2)**3

def estimates(rows, side):
    column=[sum(col) for col in zip(*rows)]
    values=[]
    for i in range(2):
        weight,hit,inverse,energy,flat=column[5*i:5*i+5]
        loss=squared_mass(side,side//2)*squared_mass(side,side if i else side//2)
        values.extend([hit/weight,inverse/weight,weight/energy,2*hit/(loss*flat)])
    values.append(values[4]-values[0])
    return values

def capacity_estimates(rows, _side):
    mass, hit, uniform, fitted = [sum(col) for col in zip(*rows)]
    return [hit/mass, uniform/mass, fitted/mass, (fitted-uniform)/mass]

def summarize(path, capacity=False):
    groups=defaultdict(list)
    for line in path.read_text().splitlines():
        if line.startswith('#'): continue
        w,*fields=map(float,line.split())
        row = fields[4:] if capacity else fields[3:]
        assert len(row)==(4 if capacity else 10) and all(x>0 for x in row)
        groups[int(w)].append(row)
    names=('hit','mean_inverse_energy','inverse_mean_energy','uniform_field_d_bound')
    if capacity:
        labels=('hit','uniform_charge','fitted_charge','gain')
    else:
        labels=tuple(f'{name}_{scale}' for scale in ('equal','mixed') for name in names)+('hit_difference',)
    print('side',*(name+suffix for name in labels for suffix in ('','_se')),sep='\t')
    estimate = capacity_estimates if capacity else estimates
    for w,rows in sorted(groups.items()):
        center=estimate(rows,w)
        leave=[estimate(rows[:j]+rows[j+1:],w) for j in range(len(rows))]
        result=[]
        for value,rep in zip(center,zip(*leave)):
            average=sum(rep)/len(rep)
            se=sqrt((len(rep)-1)/len(rep)*sum((x-average)**2 for x in rep))
            result.extend((value,se))
        print(w,*(f'{x:.9g}' for x in result),sep='\t')

if __name__=='__main__':
    summarize(Path(sys.argv[1]), '--capacity' in sys.argv[2:])
