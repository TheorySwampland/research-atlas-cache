# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3", "scipy>=1.13,<2"]
# ///
"""Compose empirical native transition laws of small face labels on a binary spatial tree."""

import json
from pathlib import Path

import numpy as np
from scipy.special import ndtri

HERE = Path(__file__).resolve().parent
RAW = HERE.parent/"output"/"raw"/"split-seam"
LEAVES = 512
FRONTIERS = (0, 1, 3, 6, 9)


def source(side, i):
    with np.load(RAW/f"tree-{side}-{i}.npz") as f:
        meta = json.loads(f["metadata"].item())
        assert (meta["side"], meta["replica"], meta["boundary"], meta["beta"]) == (side,i,"free",.221654626)
        data = np.pad(f["boundary"], ((0,0),(2,0)))
        leaf = f["leaves"]
    return data, leaf


def scale_report(data):
    x = data.astype(float)
    sibling = (x[:,2::2]+x[:,3::2]-x[:,1:LEAVES])/2
    recent = np.repeat(sibling,2,axis=1)
    variance = (x*x).mean(axis=0)
    scale = np.sqrt(variance)
    scale[:2] = 1.
    slope = np.zeros(2*LEAVES)
    slope[2:] = (recent*x[:,2:]).mean(axis=0) / variance[2:]
    residual = np.ones(2*LEAVES)
    residual[2:] = np.sqrt(np.mean((recent - slope[2:]*x[:,2:])**2,axis=0))
    residual[residual<1e-9] = 1.
    return scale, slope, residual


def encode(data, calibration, widths, equal_steps=False):
    scale, slope, residual = calibration
    labels = np.zeros(data.shape,dtype=np.uint8)
    def encode_symmetric(value, count, spread=False):
        if spread:
            positive = ((np.arange(count//2)+.5) * 8/(count-1))
        else:
            positive = ndtri(np.arange((count+1)//2, count) / count)
        bins = np.searchsorted(positive, np.abs(value), side="right")
        return ((count-1)//2 + np.sign(value)*bins).astype(np.uint8)
    for i in range(2, 2*LEAVES):
        x = data[:,i].astype(float)
        labels[:,i] = encode_symmetric(x/scale[i], widths[0], equal_steps and widths[0]>1)
        if len(widths)>1:
            y = .5*(x + data[:,i^1] - data[:,i//2]) - slope[i]*x
            labels[:,i] = widths[1]*labels[:,i] + encode_symmetric(y/residual[i],widths[1])
    return np.ascontiguousarray(labels.T)


def spin_sums(leaves):
    count = len(leaves)
    spins = np.zeros((2*LEAVES,count),dtype=np.int32)
    spins[LEAVES:] = leaves.T
    for i in range(LEAVES-1,0,-1):
        spins[i] = spins[2*i]+spins[2*i+1]
    return spins


def evaluate(labels, spins, bins, norm, frontier):
    # The empirical law and every triple have exact global spin-flip symmetry. The two
    # signs are averaged on accumulation, without duplicating all the stored observations.
    field = np.array([1.,2.]) / norm
    n = 2**frontier
    tables = np.zeros((2*n,bins,2))
    for i in range(2*n-1,0,-1):
        ids = labels[i] if i>1 else np.full(len(labels[i]),bins//2,dtype=np.uint8)
        opp = bins-1-ids
        count = np.bincount(ids,minlength=bins)
        total = count+count[::-1]
        if i>=n:
            value = np.exp(spins[i][:,None]*field)
            negative = 1/value
        else:
            a,b = labels[2*i],labels[2*i+1]
            value = tables[2*i,a] * tables[2*i+1,b]
            negative = tables[2*i,bins-1-a] * tables[2*i+1,bins-1-b]
        for j in range(2):
            z = np.bincount(ids,weights=value[:,j],minlength=bins)
            z += np.bincount(opp,weights=negative[:,j],minlength=bins)
            np.divide(z,total,out=tables[i,:,j],where=total>0)
    f1,f2 = np.log(tables[1,bins//2])
    return np.array([f1,f2,4*f1-f2])


def track(labels,spins,bins,norm):
    return np.asarray([evaluate(labels,spins,bins,norm,level) for level in FRONTIERS])


def panel(side):
    train = [source(side,i) for i in range(4)]
    norm = np.sqrt(np.mean([np.mean(leaf.sum(axis=1).astype(float)**2) for _,leaf in train]))
    calibration = scale_report(np.concatenate([raw for raw,_ in train]))
    del train
    validation = [source(side,i) for i in range(4,8)]
    raw = np.concatenate([x for x,_ in validation])
    spins = spin_sums(np.concatenate([leaf for _,leaf in validation]))
    per = len(validation[0][1])
    del validation
    panels=[]
    for widths in ((1,), (17,), (17,3)):
        labels = encode(raw,calibration,widths)
        bins = int(np.prod(widths))
        point = track(labels,spins,bins,norm)
        leaves=[]
        for i in range(4):
            keep = np.r_[0:per*i,per*(i+1):4*per]
            leaves.append(track(np.ascontiguousarray(labels[:,keep]),np.ascontiguousarray(spins[:,keep]),bins,norm))
        leaves = np.asarray(leaves)
        correct = 4*point - 3*leaves.mean(axis=0)
        se = np.sqrt(3)*np.std(leaves,axis=0)
        costs = leaves[:,:,2] - leaves[:,0:1,2]
        panels.append({"bins":widths, "corrected":correct.tolist(), "se":se.tolist(),
                       "cost_se":(np.sqrt(3)*costs.std(axis=0)).tolist(), "plugin":point.tolist()})
        print(side, widths, correct[:,2], flush=True)
    return {"L":side,"frozen_total_spin_sd":norm,"bare_variance_in_frozen_units":float(np.mean((spins[1]/norm)**2)),
            "partitions":panels}


def save(panels):
    result={"beta":.221654626,"frontier_depth":FRONTIERS,"columns":["F1","F2","D"],
            "method":"Full free cubes. Four chains set units and bins. Four independent chains estimate "
                     "native zero-field transition triples, and the law of each terminal spin sum given its label. "
                     "Each new conditional distribution is integrated into the next binary parent. "
                     "For depth 9 the magnetic data entering the recursion come only from 512 terminal blocks. "
                     "One-chain jackknife bias correction, statistically paired costs; no control of unsampled tails.",
            "sizes":[]}
    result["sizes"] = panels
    (HERE.parent/"output"/"seam-tree-result.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    save([panel(side) for side in (16,32,64)])
