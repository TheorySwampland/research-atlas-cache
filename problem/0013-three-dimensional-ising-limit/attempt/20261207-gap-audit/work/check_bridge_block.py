"""Compare the paired return estimates and jackknife whole independent chains."""
from pathlib import Path
import sys
import numpy as np

def estimates(rows):
    sums = rows.sum(axis=0)
    base, traced, active, tested = sums[9:13]/sums[5]
    return np.array([base, traced, traced-base, active, tested])

def main(path):
    data = np.loadtxt(path, ndmin=2)
    for w in sorted(set(data[:,0].astype(int))):
        window = data[data[:,0]==w]
        chains = np.array([window[window[:,1]==c].sum(axis=0) for c in sorted(set(window[:,1]))])
        point = estimates(chains)
        jack = [estimates(np.delete(chains,i,axis=0)) for i in range(len(chains))]
        err = np.std(jack,axis=0)*np.sqrt(len(chains)-1)
        print(w,*(f'{v:.5f}({e:.5f})' for v,e in zip(point,err)))

if __name__=='__main__':
    default = Path(__file__).resolve().parents[1]/'output'/'bridge-block-batch.tsv'
    main(sys.argv[1] if len(sys.argv)>1 else default)
