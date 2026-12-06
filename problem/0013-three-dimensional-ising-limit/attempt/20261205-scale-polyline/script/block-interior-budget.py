# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Compute the input variances for the conditional interior return bound."""

import json
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
RAW = HERE.parent/"output"/"raw"/"split-seam"
BETA = .221654626


def finite_box(side):
    bits = side*side
    codes = np.arange(2**bits,dtype=np.uint32)
    spin = (2*((codes[:,None]>>np.arange(bits)) & 1)-1).astype(np.int64)
    plane = spin.reshape(-1, side, side)
    energy = (plane[:,1:]*plane[:,:-1]).sum(axis=(1,2))+(plane[:,:,1:]*plane[:,:,:-1]).sum(axis=(1,2))
    prior = np.exp(BETA*energy)
    mag = spin.sum(axis=1)
    vector = np.array([prior, prior*mag, prior*mag**2])
    aligned, opposed = np.exp(BETA),np.exp(-BETA)
    for _ in range(side-1):
        for index in range(bits):
            t = vector.reshape(3,-1,2,2**index)
            l,r = t[:,:,0].copy(),t[:,:,1].copy()
            t[:,:,0], t[:,:,1] = aligned*l+opposed*r, opposed*l+aligned*r
        a,b,c = vector
        vector = prior * np.array([a,b+a*mag,c+2*b*mag+a*mag**2])
    assert abs(vector[1].sum()/vector[0].sum()) < 1e-9
    return float(vector[2].sum()/vector[0].sum()/side**6)


def variance(side):
    if side<=4:
        return finite_box(side), 0.
    if side==8:
        hub = runpy.run_path(str(HERE/"hub-path-control.py"))
        chains = [hub["independent_orbit"](side,i,"long")[0][:,:,4] for i in range(4,8)]
    else:
        chains = [np.load(RAW/f"total-{side}-{i}.npz")["mass"]/side**3 for i in range(4)]
    vals=np.array([(c*c).sum(axis=1).mean() for c in chains])
    return vals.mean(),vals.std(ddof=1)/np.sqrt(len(vals))


def small_cell_check(side, cell_variance):
    recorded, units = [], []
    for i in range(4):
        with np.load(RAW/f"mean-{side}-{i}.npz") as f:
            meta = json.loads(f["metadata"].item())
            assert meta["format"]=="split-seam-small-cell/1" and meta["beta"]==BETA
            recorded.append(f["mean"] / side**3)
        with np.load(RAW/f"total-{side}-{i}.npz") as f:
            a = f["mass"] / side**3
            units.append((a*a).sum(axis=1).mean())
    def read(samples, v):
        w = np.concatenate(samples) / np.sqrt(np.mean(v))
        deficit = 4*np.log(np.cosh(w).mean())-np.log(np.cosh(2*w).mean())
        charge = 2*cell_variance / ((side//2)**3*np.mean(v))
        lower = deficit-charge
        return np.array([deficit, charge, lower, 1-4*lower/9])
    center = read(recorded,units)
    a = [read(recorded[:i]+recorded[i+1:],units) for i in range(4)]
    b = [read(recorded,units[:i]+units[i+1:]) for i in range(4)]
    error = np.sqrt(3*(np.var(a,axis=0)+np.var(b,axis=0)))
    return {"L": side, "cell_side":2, **{key:[val,se] for key,val,se in
            zip(("boundary_mean_D","bound_on_D_error","native_D_lower","native_r_upper"),center,error)}}


if __name__=="__main__":
    var={b:variance(b) for b in (2,4,8,16,32,64,128)}
    rows=[]
    for side in (16,32,64,128):
        vp,sp=var[side]
        vc,sc=var[side//8]
        bound=2*vc/(512*vp)
        err=bound*np.hypot(sc/vc,sp/vp)
        rows.append({"L":side,"leaf":side//8,"bound_on_D_error":[bound,err]})
    result={"beta":BETA,"variance_of_box_mean":var,"interior_budget":rows,
            "exact_small_cell_checks":[small_cell_check(s,var[2][0]) for s in (16,32)],
            "method":"Exact finite sums in floating point at sizes 2 and 4; independent free-box FK "
                     "conditional-sign second moments at larger sizes. The inequality is exact at each beta. "
                     "Displayed budgets for the simulated beta have sampling standard errors."}
    (HERE.parent/"output"/"block-interior-budget-result.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(rows)
