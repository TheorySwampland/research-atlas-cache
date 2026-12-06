# /// script
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Use the radial endpoint's pair distribution to read the original smooth-window contrast."""

import json
from pathlib import Path

import numpy as np

from block_reference import LOG_LEAF, _log_convolve, _tilt, exact_reference

HERE = Path(__file__).resolve().parent


def pair_by_level(stages):
    child = LOG_LEAF
    transitions = []
    for j, stage in enumerate(stages,1):
        p2 = _log_convolve(child,child)
        p4 = _log_convolve(p2,p2)
        p7 = _log_convolve(_log_convolve(p4,p2),child)
        p8 = _log_convolve(p4,p4)
        volume = 8**j
        z2 = ((2*np.arange(volume+1)-volume)/stage["d"])**2
        transitions.append((child,p7))
        child,_ = _tilt(p8,z2,stage["a"],stage["u"])
    probability=np.exp(child)
    moments=[]
    for marginal,other in reversed(transitions):
        volume=len(probability)-1
        moments.append(float(probability @ (2*np.arange(volume+1)-volume)**2))
        cv=len(marginal)-1
        new=np.zeros(cv+1)
        for pos in np.flatnonzero(probability):
            idx=np.arange(max(0,pos-7*cv),min(cv,pos)+1)
            lw=marginal[idx]+other[pos-idx]
            weights=np.exp(lw-lw.max())
            new[idx]+=probability[pos]*weights/weights.sum()
        assert abs(new.sum()-1)<1e-11
        probability=new
    moments=np.array([1.,*reversed(moments)])
    return (moments[1:]-8*moments[:-1])/(56*8.0**(2*np.arange(len(stages))))


def analyze(side, levels, native):
    pair=pair_by_level(levels)
    x=(np.arange(side)-side//4)%side
    d=np.minimum(x,side-x)
    f=np.zeros(side)
    take=6*d<side
    f[take]=np.exp(1-1/(1-(6*d[take]/side)**2))
    f/=f.sum()
    w=f[:,None,None]*f[None,:,None]*f[None,None,:]
    masses=[float((w*w).sum())]
    while w.shape[0]>1:
        s=w.shape[0]//2
        w=w.reshape(s,2,s,2,s,2).sum(axis=(1,3,5))
        masses.append(float((w*w).sum()))
    assert abs(masses[-1]-1)<1e-12
    v=masses[0]+np.diff(masses)@pair
    c=pair[-1]
    exact=exact_reference(side,levels)
    assert abs(c-exact["C"][0][1])<1e-10
    return {"L":side,"V_H":float(v),"C_H":float(c),"V_I":native["V"]["estimate"],
            "C_I":native["C"]["estimate"],"contrast_ratio":float((v-c)/(native["V"]["estimate"]-native["C"]["estimate"])),
            "H_pair_by_level":pair.tolist()}


if __name__=="__main__":
    records=json.loads((HERE.parent/"output"/"block-reference.json").read_text())["size"]
    out=[]
    for row in records:
        design=next(d for d in row["design"] if d["u"]==.15)
        out.append(analyze(row["L"],design["levels"],row["native_validation"]))
        print(row["L"],out[-1]["contrast_ratio"],flush=True)
    (HERE.parent/"output"/"window-contrast.json").write_text(json.dumps(out,indent=2)+"\n")
