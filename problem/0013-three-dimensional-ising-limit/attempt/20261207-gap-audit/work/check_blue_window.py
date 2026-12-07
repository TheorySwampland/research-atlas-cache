"""Independent-chain product for the two-crossing criterion and the padding control."""
import argparse
import csv
from pathlib import Path
import numpy as np

HEADER = ("width", "padding", "chain", "warm", "sweeps", "pilot", "sum_cross", "sum_distinct", "sum_full")
ROOT = Path(__file__).resolve().parents[1]

def extract(data, padding):
    chosen = data[data[:, 6] == 1.0]
    for width in np.unique(chosen[:,0]):
        same_width = chosen[chosen[:,0] == width]
        for chain in np.unique(same_width[:,1]):
            rows = same_width[same_width[:,1] == chain]
            cross = rows[rows[:,5] == 0][0]
            full = rows[rows[:,5] == 1][0]
            yield [int(width), padding, int(chain), int(cross[2]), int(cross[3]), cross[4],
                   cross[13], cross[19], full[13]]

def estimates(data):
    if len(set(data[:,4])) != 1: raise ValueError("same number of sweeps required per chain")
    g, b, v = (data[:,j]/data[:,4] for j in (6,7,8))
    n=len(g)
    g2=(g.sum()**2-np.dot(g,g))/(n*(n-1))
    return np.array([v.mean(),g.mean(),b.mean()/g2,12*g2-24*b.mean()])

def report(data):
    for width,padding in sorted({tuple(row[:2]) for row in data}):
        group=data[(data[:,0]==width)&(data[:,1]==padding)]
        result=estimates(group)
        deletions=np.array([estimates(np.delete(group,j,axis=0)) for j in range(len(group))])
        errors=np.sqrt(len(group)-1)*deletions.std(axis=0)
        print(int(width),int(padding),len(group),*(f"{x:.6f}({e:.6f})" for x,e in zip(result,errors)))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extract",nargs=2,metavar=("PADDING","PROBE_OUTPUT"))
    args=parser.parse_args()
    if args.extract:
        pad,file=args.extract
        for row in extract(np.loadtxt(file,ndmin=2),int(pad)):
            print(*row,sep="\t")
        return
    original=np.array(list(extract(np.loadtxt(ROOT/"output"/"blue-mass-chain.tsv",ndmin=2),1)))
    with (ROOT/"output"/"blue-window-chain.tsv").open() as f:
        extra=np.array([[float(row[key]) for key in HEADER] for row in csv.DictReader(f,delimiter="\t")])
    report(np.vstack([original,extra]))

if __name__=="__main__": main()
