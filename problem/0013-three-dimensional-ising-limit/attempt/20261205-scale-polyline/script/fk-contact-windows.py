# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Four disjoint physical bump windows on the nested contact graph."""
import argparse
from itertools import combinations_with_replacement
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "fk-contact-return"
PAIR = {entry: i for i,entry in enumerate(combinations_with_replacement(range(4), 2))}
MATCH = [((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))]
MODELS = ("base", "feedback", "all_lines", "native")


def estimate(data):
    native = data[:, 3, :]
    unit = np.mean(native[:, [PAIR[i,i] for i in range(4)]])
    centered = (data[:, :, :10]-data[:, :, :10].mean(axis=0))/unit
    out = {"average_single_window_variance": unit, "model": {}}
    for k,name in enumerate(MODELS):
        a, t = centered[:,k], centered[:,3]
        cost, mixed_cost = 0., 0.
        for left,right in MATCH:
            i,j = PAIR[left], PAIR[right]
            cost += np.mean(a[:,i]*a[:,j])
            mixed_cost += np.mean(a[:,i]*t[:,j]+t[:,i]*a[:,j])/2
        full, largest = np.mean(data[:, k, 10:12],axis=0)*2/unit**2
        out["model"][name] = {"w": full-cost, "single_cluster_lower": largest-cost,
                              "single_cluster_mixed_lower": largest-mixed_cost,
                              "local_fourth": full, "largest_fourth": largest,
                              "pair_covariance": cost, "mixed_pair_covariance": mixed_cost,
                              "probability_cluster_visits_all": np.mean(data[:,k,11]>0)}
    out["paired_difference"] = {key: out["model"]["feedback"]["w"]-out["model"][key]["w"]
                                for key in ("base","all_lines","native")}
    return out


def errors(v):
    if isinstance(v[0],dict):
        return {k: errors([d[k] for d in v]) for k in v[0]}
    return np.sqrt(len(v)-1)*np.std(v)


def panel(bc, side):
    samples, metadata = [], []
    for chain in range(4):
        with np.load(RAW/f"window-{bc}-{side}-{chain}.npz") as archive:
            samples.append(archive["sample"])
            metadata.append(json.loads(archive["metadata"].item()))
    central = estimate(np.concatenate(samples))
    se = errors([estimate(np.concatenate(samples[:i]+samples[i+1:])) for i in range(4)])
    return {"geometry": bc, "L": side, "chains":metadata, "central":central, "se":se}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--sides",nargs="+",type=int,default=[16,32,64,128])
    p.add_argument("--boundary",nargs="+",choices=["free","torus"],default=["free","torus"])
    p.add_argument("--output",type=Path,default=HERE.parent/"output"/"fk-contact-window-result.json")
    args=p.parse_args()
    panels=[panel(b,l) for b in args.boundary for l in args.sides]
    args.output.write_text(json.dumps({"beta":.221654626,
        "unit":"square of the original mean of the four individual variances; identical four physical windows in all models",
        "error":"delete-one-independent-chain jackknife with re-normalization",
        "records":panels},indent=2,allow_nan=False)+"\n")
