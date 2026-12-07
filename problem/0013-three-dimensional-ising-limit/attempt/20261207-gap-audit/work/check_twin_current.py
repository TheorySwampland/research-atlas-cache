"""Report double-block thermodynamics and physical component events."""
from collections import defaultdict
import csv
from itertools import product
from pathlib import Path

import numpy as np


def summarize(chains):
    a = np.concatenate(chains)
    total = a.sum(axis=0)
    def estimates(r):
        g, one, two, fail, four, pairs, external, interior = r[1:] / r[0]
        ge = -np.log1p(-fail)
        return np.array([1-fail, g, one, two, fail, four, pairs, ge, ge+np.log1p(g), external, interior, interior-external, 1-fail-interior])
    def err(blocks):
        obs = np.array([estimates(total-b) for b in blocks])
        return np.std(obs,axis=0)*np.sqrt(len(blocks)-1)
    se = np.maximum(err(a), err([q.sum(axis=0) for q in chains]))
    return estimates(total), se, total


def calibration():
    # Independent 2x2x3 free-boundary spin trace. The two blocks are the end faces.
    states = np.array(list(product([-1,1], repeat=12)))
    energy = np.zeros(len(states))
    for z in range(3):
        for y in range(2):
            for x in range(2):
                i = x+2*y+4*z
                for j in ([i+1] if x==0 else [])+([i+2] if y==0 else [])+([i+4] if z<2 else []):
                    energy += states[:,i]*states[:,j]
    w = np.exp(.221654626*energy)
    w /= w.sum()
    a = np.all(states[:,:4]==states[:,0:1],axis=1)
    b = np.all(states[:,8:]==states[:,8:9],axis=1)
    both = a & b
    pi = w[a].sum()*w[b].sum()/w[both].sum()
    g = np.dot(w[both],states[both,0]*states[both,8])/w[both].sum()
    direct = np.log(w[both & (states[:,0]==1) & (states[:,8]==1)].sum() /
                    (w[a & (states[:,0]==1)].sum()*w[b & (states[:,8]==1)].sum()))
    assert abs(direct - np.log((1+g)/pi))<1e-13
    return pi,g,direct


if __name__ == '__main__':
    file = Path(__file__).resolve().parents[1]/'output'/'twin-current-batch.tsv'
    grouped = defaultdict(list)
    with file.open() as stream:
        for r in csv.DictReader(stream,delimiter='\t'):
            data = [np.fromstring(r[c],sep=',') for c in
                    ['fk','cross1','cross2','odd2','odd4','odd_pairs','exterior_ok','interior_ok']]
            data.insert(0,np.full_like(data[0],int(r['sweeps'])))
            grouped[int(r['W'])].append(np.column_stack(data))
    print('exact 2x2x3 pi, g, Gamma++',*calibration())
    print('W sweeps failures; pi, g, P(cross>=1), P(cross>=2), P(odd>=2), '
          'P(odd>=4), E[#unordered odd pairs], Gamma_even, Gamma++, exterior_pi, interior_pi, gains')
    for w,chains in sorted(grouped.items()):
        val,se,total = summarize(chains)
        print(w,int(total[0]),int(total[4]),
              ' '.join(f'{x:.6f}({y:.6f})' for x,y in zip(val,se)))

    path = file.with_name('twin-current-loop.tsv')
    if path.is_file():
        chains_by_width = defaultdict(list)
        with path.open() as stream:
            for r in csv.DictReader(stream,delimiter='\t'):
                cols = [np.fromstring(r[key],sep=',') for key in
                        ('interior_ok','odd_edge_ok','full_ok','direct')]
                chains_by_width[int(r['W'])].append(np.column_stack(
                    [np.full_like(cols[0],int(r['sweeps'])), *cols]))
        print('odd-edge stage: W pi_in, pi_loop, pi, loop_gain, even_gain, loop_share, P1, rigorous_lower')
        for w, group in sorted(chains_by_width.items()):
            a = np.concatenate(group)
            t = a.sum(axis=0)
            def values(b):
                lo, mid, hi, direct = b[1:]/b[0]
                rho = 1-1/np.cosh(.221654626)
                return np.array([lo,mid,hi,mid-lo,hi-mid,(mid-lo)/(hi-lo),direct,mid+rho*direct])
            def jerr(blocks):
                return np.std([values(t-b) for b in blocks],axis=0)*np.sqrt(len(blocks)-1)
            se = np.maximum(jerr(a), jerr([q.sum(axis=0) for q in group]))
            print(w,' '.join(f'{x:.6f}({e:.6f})' for x,e in zip(values(t),se)))
