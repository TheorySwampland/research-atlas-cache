# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""A convex Gaussian test using exact sign averages of ranked FK masses."""
import argparse
import json
from pathlib import Path
import numpy as np

OUTPUT=Path(__file__).resolve().parent.parent/"output"
RANKS=(1,4,8,16,32,64,128,256)
WIDTH=6.
SMOOTH=.35
ODDS=np.arange(1.,40.,2.)
FREQUENCIES=np.pi*ODDS/WIDTH
COEFF=4*WIDTH/(np.pi**2*ODDS**2)*np.exp(-.5*(SMOOTH*FREQUENCIES)**2)
# For odd n>=41 each exponential is bounded by the first omitted one.
TAIL=4*WIDTH/np.pi**2*np.exp(-.5*(41*np.pi*SMOOTH/WIDTH)**2)/40


def chain(side,i,unit,source):
    file=OUTPUT/"raw"/"fk-contact-return"/f"{source}-{side}-{i}.npz"
    with np.load(file) as archive:
        pairs,offsets=archive["pairs"],archive["offsets"]
    mass=pairs[:,0]>>7
    count=pairs[:,1]
    second=np.mean(np.add.reduceat((mass.astype(float)/unit)**2*count,offsets[:-1]))
    lookup=np.cos(np.arange(int(mass.max())+1)[:,None]*FREQUENCIES/unit)
    phis=np.zeros((len(RANKS),len(ODDS)))
    for start,end in zip(offsets,offsets[1:]):
        sizes=mass[start:end][::-1]
        multiplicity=count[start:end][::-1]
        stop=min(len(sizes),RANKS[-1])
        rank_mass=np.repeat(sizes[:stop],np.minimum(multiplicity[:stop],RANKS[-1]))[:RANKS[-1]]
        cumul=np.cumprod(lookup[rank_mass],axis=0)
        phis+=cumul[np.minimum(RANKS,len(cumul))-1]
    value=WIDTH/2-phis@COEFF/len(offsets[:-1])-TAIL
    return np.r_[second,value]


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--sides",type=int,nargs="+",default=[16,32,64,128])
    p.add_argument("--output",type=Path,default=OUTPUT/"cluster-absolute.json")
    args=p.parse_args()
    units={r["L"]:np.sqrt(r["native"]["variance_total_spins"]) for r in json.loads((OUTPUT/"seam-tree-confirm-result.json").read_text())["records"]}
    results=[]
    def estimate(x):
        v=x[:,0].mean()
        return (x[:,1:].mean(axis=0)-np.sqrt(2/np.pi*(SMOOTH**2+v)))/np.sqrt(v)
    for side in args.sides:
        for source in ("free","hierarchy-free"):
            x=np.array([chain(side,i,units[side],source) for i in range(4)])
            central=estimate(x)
            se=np.sqrt(3)*np.std([estimate(np.delete(x,i,axis=0)) for i in range(4)],axis=0)
            results.append(dict(L=side,source=source,variance=x[:,0].mean(),gap=central.tolist(),se=se.tolist()))
            print(side,source,np.round(central,4),np.round(se,4),flush=True)
    args.output.write_text(json.dumps(dict(smoothing=SMOOTH,width=WIDTH,cosines=len(ODDS),fourier_tail=TAIL,
            ranks=RANKS,panels=results),indent=2)+"\n")


if __name__=="__main__":
    main()
