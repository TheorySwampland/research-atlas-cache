# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3", "scipy>=1.13,<2"]
# ///
"""Estimate the cost of compressing one real central face of a free Ising cube."""

from itertools import product
import json
from pathlib import Path

import numpy as np
from scipy.special import ndtri

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "split-seam"
AXES = np.array(list(product(range(4), repeat=2)))
CENTER = (AXES > 0).all(axis=1) & (AXES < 3).all(axis=1)


def source(side, i):
    with np.load(RAW/f"face-{side}-{i}.npz") as data:
        meta = json.loads(data["metadata"].item())
        assert (meta["side"], meta["replica"], meta["beta"], meta["boundary"]) == (side, i, .221654626, "free")
        a = data["face"].reshape(-1,18)
    halves = a[:, :2] / side**3
    patch = a[:, 2:]
    surface = patch.sum(axis=1) / side**2
    deviation = (4*patch[:, CENTER].sum(axis=1) - patch.sum(axis=1)) / side**2
    return np.column_stack((halves, surface, deviation))


def cutpoints(n):
    # Symmetric fixed bins in units of the surface standard deviation.
    return ndtri(np.arange(1, n)/n)


def bins(x, widths):
    key = np.zeros(len(x), dtype=np.int64)
    for col, n in enumerate(widths):
        key = key*n + np.searchsorted(cutpoints(n), x[:, col], side="right")
    return key


def grouped(raw, scale, widths):
    x = raw[:, :2] / scale[0]
    plane = raw[:, 2:] / scale[1:]
    # Include exact spin reversal and exchange of the two reflected halves.
    pos = bins(plane, widths)
    neg = bins(-plane, widths)
    size = int(np.prod(widths))
    def reduce(key, value):
        return np.bincount(key, weights=value, minlength=size)
    weight = reduce(pos,np.ones(len(pos)))+reduce(neg,np.ones(len(pos)))
    moment = []
    total = x.sum(axis=1)
    for h in (1.,2.):
        plus = np.exp(h*x).mean(axis=1)
        minus = np.exp(-h*x).mean(axis=1)
        marked = reduce(pos,plus) + reduce(neg,minus)
        moment.append((marked / (2*len(x)), np.cosh(h*total).mean()))
    return weight / (2*len(x)), moment


def summarize(rows):
    p = np.mean([row[0] for row in rows], axis=0)
    occupied = p>0
    results = {}
    full_log, coarse_log = [], []
    for i,h in enumerate((1,2)):
        marked = np.mean([row[1][i][0] for row in rows], axis=0)
        native = np.mean([row[1][i][1] for row in rows])
        projected = np.sum(marked[occupied]**2 / p[occupied])
        log_loss = np.log(native / projected)
        full_log.append(np.log(native))
        coarse_log.append(np.log(projected))
        results[f"log_loss_{h}"] = log_loss
    results["native_D"] = 4*full_log[0]-full_log[1]
    results["coarse_D"] = 4*coarse_log[0]-coarse_log[1]
    results["cost"] = results["log_loss_2"] - 4*results["log_loss_1"]
    results["certified_expression"] = results["coarse_D"] - results["log_loss_2"]
    return results


def sample_scale(chains):
    # This calibration is held fixed when reporting a partition and its field doses.
    total2 = [(c[:, :2].sum(axis=1)**2).mean() for c in chains]
    surface2 = [(c[:, 2:]**2).mean(axis=0) for c in chains]
    return np.sqrt(np.r_[np.mean(total2),np.mean(surface2,axis=0)])


def study(side):
    chains = [source(side,i) for i in range(8)]
    scale = sample_scale(chains[:4])
    panels = []
    for widths in ((1,), (17,), (17,5), (33,7)):
        rows = [grouped(c,scale,widths) for c in chains[4:]]
        point = summarize(rows)
        omitted = [summarize(rows[:i]+rows[i+1:]) for i in range(len(rows))]
        # Jackknife removes the leading upward bias of the plug-in squared conditional means.
        corrected = {k: len(rows)*v - (len(rows)-1)*np.mean([s[k] for s in omitted])
                     for k,v in point.items()}
        se = {k: np.sqrt(len(rows)-1)*np.std([s[k] for s in omitted]) for k in point}
        panels.append({"bins": widths, "estimate": corrected, "raw_plugin": point, "chain_se": se})
    checks = []
    for c in chains[4:]:
        u, v = c[:,0]/scale[0], c[:,1]/scale[0]
        same, opposite = np.exp(2*(u+v)), np.exp(-2*(u+v))
        response = (u+v)*(same-opposite)
        checks.append([np.mean((u+v)**2), np.mean(response), np.mean(same+opposite)])
    ave = np.mean(checks,axis=0)
    return {"L":side, "frozen_magnetic_sd":scale[0], "validation_variance":ave[0],
            "validation_r_at_training_dose":ave[1]/(2*ave[0]*ave[2]), "partitions":panels}


if __name__ == "__main__":
    result = {"beta": .221654626, "boundary":"free", "method":"A single mirror cut per observation. "
              "Three orientations per box, spin reversal and half exchange averaged. Four chains freeze "
              "the source and binning units; four different chains estimate the conditional half moments. "
              "Delete-one-chain bias correction and SE conditional on training, with ordinary finite-size "
              "and unsampled-tail limitations.", "sizes":[study(b) for b in (16,32,64)]}
    (HERE.parent/"output"/"face-report-result.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    for row in result["sizes"]:
        for p in row["partitions"]:
            print(row["L"], p["bins"], *(round(p["estimate"][k],5) for k in
                  ("log_loss_1","log_loss_2","coarse_D","native_D","certified_expression")), flush=True)
