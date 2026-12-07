"""Run from the attempt directory; prints bracket values and deletion jackknife errors."""
import sys
from pathlib import Path
import numpy as np


def pair(a):
    steps, var, magnetic, b2, whole, single = a.sum(axis=0)
    scale = 8 * steps / var**2
    return np.array([var/steps, magnetic/steps, scale*whole, scale*single,
                     scale*(whole-single),single/whole, magnetic**2/b2])


def activation(a):
    steps, var, psi, bridge, site = a.sum(axis=0)
    return np.array([var/steps, psi/steps, bridge/steps, site/steps,
                     bridge/psi, site/psi])


def error(rows, estimate, groups):
    labels = np.unique(groups)
    values = np.stack([estimate(rows[groups!=label]) for label in labels])
    return np.sqrt((len(labels)-1)/len(labels) * ((values-values.mean(axis=0))**2).sum(axis=0))


def report(path, fn):
    data = np.loadtxt(path,skiprows=1)
    for width in np.unique(data[:,0]):
        subset = data[data[:,0]==width]
        a = subset[:,3:]
        e = np.maximum(error(a,fn,subset[:,1]), error(a,fn,np.arange(len(a))))
        print(int(width),int(a[:,0].sum()),fn(a),e)


if __name__=='__main__':
    output = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'output'
    report(output/'single-cut-batch.tsv',pair)
    report(output/'activation-batch.tsv',activation)
