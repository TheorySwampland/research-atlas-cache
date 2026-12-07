"""Recompute probabilities, same-realization losses and blocking errors."""
from pathlib import Path
import sys
import numpy as np


def summarize(chains):
    a=np.concatenate(chains)
    t=a.sum(0)
    def observation(v):
        n=v[5]
        return np.array([v[10],v[7],v[20],v[8]-v[18],v[12],v[13],v[15],
                         v[15]-v[13],v[19],v[7]+v[15],v[10]-v[7]-v[24],
                         v[11]-v[24],v[10]-v[7]-v[11],v[16],v[21]])/n
    def error(blocks):
        return np.std([observation(t-row) for row in blocks],axis=0)*np.sqrt(len(blocks)-1)
    return observation(t),np.maximum(error(a),error([q.sum(0) for q in chains])),t


if __name__=='__main__':
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'output'/'residual-batch.tsv'
    d=np.loadtxt(path,skiprows=1)
    print('W sweeps; pi, loop, direct-present, <=2-present, direct-weight, '
          '<=2-weight, terminal-weight, later-gain, later-on-no-2, total-lower, '
          'coupled loss, two-mark loss, excluded four-plus success, >=2 cut rounds, '
          'positive route with no <=2.')
    for w in sorted(set(d[:,0])):
        z=d[d[:,0]==w]
        groups=[z[z[:,1]==c] for c in sorted(set(z[:,1]))]
        est,err,t=summarize(groups)
        print(int(w),int(t[5]),' '.join(f'{p:.7f}({e:.7f})' for p,e in zip(est,err)))
