# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Return a full ferromagnetic block path after removing its last common spin."""

from fractions import Fraction
import math
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
PATH = runpy.run_path(str(HERE / "star-current-run.py"))
HUB = runpy.run_path(str(HERE / "common-hub-run.py"))
T = (1/16, 1/4, 1.)
CASES = ((1/16, 1/4), (1/16, 1.), (1/4, 1.))


def statistics(positive, signed, marks, marked, unit):
    z = positive.mean(axis=1)
    left, right = PATH["LEFT"], PATH["RIGHT"]
    pair = (positive[:, :, None]*marks[:, :, left]*marks[:, :, right]).mean(axis=1)
    polarized = (positive[:, :, None]*marked).mean(axis=1)
    four = PATH["SCALE"]["four_from_partitions"](polarized) * unit**2
    single = (signed[:, :, None]*marks).mean(axis=1)
    return np.column_stack((z, pair, four, single))


def read(values, v0):
    z = values[:, 0]
    pairs = values[:, 1:7]/z[:, None]
    four = values[:, 7]/z
    means = values[:, 8:]/z[:, None]
    k = (sum(pairs[:, i]*pairs[:, j] for i, j in PATH["MATCHINGS"])-four)/v0**2
    residual = k-2*np.prod(means, axis=1)/v0**2
    b = z**4*residual
    output = {}
    for i, t in enumerate(T):
        output[f"Z_{t}"] = z[i]
        output[f"modified_K_{t}"] = k[i]
        output[f"residual_{t}"] = residual[i]
        output[f"B_{t}"] = b[i]
    for t1, t2 in CASES:
        ratio = t1/t2
        output[f"return_{t1}_{t2}"] = (b[T.index(t1)]-ratio*b[T.index(t2)])/(1-ratio)
    return output


def run(boundary, side):
    training = [PATH["replica"](boundary, side, i) for i in PATH["TRAIN"]]
    holdout = [PATH["replica"](boundary, side, i) for i in PATH["HOLDOUT"]]
    depth = side.bit_length()-1
    target = Fraction(1, 5)
    # Freeze already inherited directions, distributing the prefix budget over m-1 layers.
    stages = PATH["freeze"](training, side, target*depth/(depth-1), "equal")[:-1]
    marks = np.stack([x.marks for x in holdout])
    train_units = HUB["training"](side, boundary)
    unit = train_units["V0_training"]
    y = np.stack([HUB["raw_native"](boundary, side, i)[0][:, 0, 4]
                  for i in PATH["HOLDOUT"]]) / train_units["sd_original_total_mean_training"]
    marked = PATH["SCALE"]["physical_observations"](marks, unit)
    variances = np.mean(marks**2, axis=(1, 2))
    prefixes = []
    for t in T:
        action = sum(PATH["action_layer"](holdout, side, stage, t)[0] for stage in stages)
        prefixes.append(np.exp(action))
    strengths = []
    for root_strength in (.5, 1.):
        rows = []
        ess = []
        for t, pref in zip(T, prefixes):
            h = math.sqrt(t)*root_strength*y
            weight = pref*np.cosh(h)
            rows.append(statistics(weight, pref*np.sinh(h), marks, marked, unit))
            ess.append(float(weight.mean()**2/(weight**2).mean()))
        stack = np.stack(rows)
        point = read(stack.mean(axis=1), variances.mean())
        leaves = [read(np.delete(stack, i, axis=1).mean(axis=1), np.delete(variances, i).mean())
                  for i in range(len(variances))]
        summary = {k: {"value": float(v), "replica_se": float(math.sqrt(len(leaves)-1)*
                             np.std([row[k] for row in leaves]))} for k, v in point.items()}
        strengths.append({"root_s_at_t1": root_strength, "overlap_ESS_fraction": ess, "summary": summary})
    return {"boundary": boundary, "L": side, "frozen_prefix": stages, "terminal": strengths}


def main():
    data = {"prefix_budget": ".20 divided across all pre-root levels", "t": T, "comparison": CASES,
            "scope": "actual full multiscale path with common terminal; positive source factors give F, original F is not an input",
            "sampling_beta": .221654626, "error": "delete-one validation replica, holding training actions and units fixed",
            "size": [run(boundary, side) for boundary in ("periodic", "free") for side in (8, 16, 32)]}
    PATH["SCALE"]["write"](HERE.parent / "output" / "hub-path-return-result.json", data)
    for sample in data["size"]:
        print(sample["boundary"], sample["L"], [term["summary"]["return_0.0625_0.25"]
                                               for term in sample["terminal"]])


if __name__ == "__main__":
    main()
