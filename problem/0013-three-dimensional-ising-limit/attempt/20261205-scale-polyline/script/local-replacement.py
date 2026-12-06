# /// script
# dependencies = ["numpy"]
# ///
"""Exact first-cell weights and their error for all allowed exterior fields."""

from itertools import combinations, product
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
BETA = 0.221654626
COORD = np.array(list(product(range(2), repeat=3)))
SIGMA = np.array(list(product((-1., 1.), repeat=8)))
EDGES = [(x,y) for x,y in combinations(range(8),2) if (x^y).bit_count()==1]
ENERGY = sum(SIGMA[:,x]*SIGMA[:,y] for x,y in EDGES)
MODES = (1-2*COORD).T / np.sqrt(8.)
MODE_SUM = np.sum((SIGMA @ MODES.T)**2,axis=1)
TOTAL = SIGMA.sum(axis=1)


def logsum(x):
    return np.logaddexp.reduce(x,axis=-1)


def fit_mean(stat, target):
    if np.ptp(stat)<1e-12:
        return 0.
    def expected(k):
        logw=k*stat
        return np.exp(logw-logsum(logw)) @ stat
    low,high=-1.,1.
    while expected(low)>target:
        low*=2
    while expected(high)<target:
        high*=2
    for _ in range(60):
        mid=(low+high)/2
        if expected(mid)<target:
            low=mid
        else:
            high=mid
    return (low+high)/2


def build():
    profiles=[]
    for s in range(-8,9,2):
        keep=TOTAL==s
        logw=BETA*ENERGY[keep]
        stat=MODE_SUM[keep]
        logz=logsum(logw)
        target=np.exp(logw-logz) @ stat
        gamma=fit_mean(stat,target)
        profiles.append(dict(s=s,v_radial=float(logz-np.log(keep.sum())),
                             v_shape=float(logz-logsum(gamma*stat)),gamma=float(gamma),
                             dipole_second_moment=float(target)))
    return profiles


def errors(fields, profiles):
    outer=fields @ SIGMA.T
    result=np.empty((len(fields),len(profiles),2))
    for i,row in enumerate(profiles):
        keep=TOTAL==row["s"]
        inner=outer[:,keep]
        truth=logsum(inner+BETA*ENERGY[keep])
        result[:,i,0]=truth-row["v_radial"]-logsum(inner)
        result[:,i,1]=truth-row["v_shape"]-logsum(inner+row["gamma"]*MODE_SUM[keep])
    return result


def main():
    profiles=build()
    all_fields=BETA*np.array(list(product((-3.,-1.,1.,3.),repeat=8)))
    worst=np.zeros(2)
    worst_oscillation=np.zeros(2)
    for start in range(0,len(all_fields),1024):
        err=errors(all_fields[start:start+1024], profiles)
        worst=np.maximum(worst,np.max(np.abs(err),axis=(0,1)))
        worst_oscillation=np.maximum(worst_oscillation,np.max(np.ptp(err,axis=1),axis=0))
    low=[]
    shape=1-2*COORD
    for b in (.2,.1,.05,.025):
        fields=(b*shape@np.array([1.,.5,-.25]))[None,:]
        residual=np.abs(errors(fields,profiles)[0]).max(axis=0)
        low.append({"b":b,"max_radial":float(residual[0]),"max_shape":float(residual[1])})
    assert len(EDGES)==12 and np.max(np.abs(errors(np.ones((1,8))*.37,profiles)))<1e-12
    for row in profiles:
        keep=TOTAL==row["s"]
        prob=np.exp(row["v_shape"]+row["gamma"]*MODE_SUM[keep]-logsum(BETA*ENERGY[keep]))
        assert abs(prob.sum()-1)<1e-12
        assert abs(prob @ MODE_SUM[keep]-row["dipole_second_moment"])<1e-12
    report={"beta":BETA,"radial":profiles,
            "worst_absolute_log_error":worst.tolist(),
            "worst_oscillation_over_s_at_fixed_boundary":worst_oscillation.tolist(),
            "smooth_dipole_fields":low}
    (HERE.parent/"output"/"local-replacement.json").write_text(json.dumps(report,indent=2)+"\n")
    print("Largest abs log-weight errors",worst,"largest shape-dependent oscillations",worst_oscillation)
    print(low)


if __name__=="__main__":
    main()
