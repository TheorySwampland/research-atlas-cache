# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Replace just one joining step on measured native free-box magnetization laws."""

from pathlib import Path
import json
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
split = runpy.run_path(str(HERE / "split-block-response.py"))
hierarchy = split["hierarchy"]
logsum = split["logsum"]


def load_counts(side):
    rows = []
    for i in (*split["native"]["TRAIN"], *split["native"]["HOLDOUT"]):
        replica = split["native"]["replica"]("free", side, i)
        totals = np.rint(np.sqrt(replica.parent_square[:, -1])).astype(int)
        counts = np.bincount((side**3 + totals)//2, minlength=side**3+1)
        rows.append(counts + counts[::-1])
    return np.asarray(rows)


def distribution(counts, side):
    support = np.flatnonzero(counts)
    indices = np.arange(support[0], support[-1]+1)
    p = counts[indices] / counts.sum()
    x = 2*indices/side**3 - 1
    v = np.sum(p*x*x)
    with np.errstate(divide="ignore"):
        return np.log(p), x / np.sqrt(v), v


def two_fields(log_law, x):
    f1 = logsum(log_law + x) - logsum(log_law)
    f2 = logsum(log_law + 2*x) - logsum(log_law)
    return 4*f1 - f2


def compare(child_counts, parent_counts, side, asymmetric):
    law, x, child_var = distribution(child_counts, side)
    parent, y, parent_var = distribution(parent_counts, 2*side)
    ratio = parent_var / child_var
    eps = min(asymmetric, max(0., .8*(1 - 1 / (8*ratio))))
    strong = split["fourfold"](law + eps/(1+eps)*x*x)
    weak = split["fourfold"](law) if eps else strong
    prior = split["convolve"](strong, weak)
    step = (x[1] - x[0]) / (8*np.sqrt(ratio))
    z = step*(np.arange(len(prior)) - (len(prior)-1)/2)
    a = hierarchy["_fit_quadratic"](prior, z*z, 0.)
    new, _ = hierarchy["_tilt"](prior, z*z, a, 0.)
    actual = two_fields(parent, y)
    reference = two_fields(new, z)
    return np.array([ratio, eps, actual, reference, reference-actual,
                     split["readout"](new, z)["r"], split["readout"](parent, y)["r"]])


def summarize(child, parent, side, asymmetry):
    counts, totals = child.sum(axis=0), parent.sum(axis=0)
    point = compare(counts, totals, side, asymmetry)
    omitted = [compare(counts-a, totals-b, side, asymmetry) for a, b in zip(child, parent)]
    errors = np.sqrt(len(omitted)-1)*np.std(omitted, axis=0)
    keys = ("variance_ratio", "asymmetry", "native_two_field_deficit", "reference_two_field_deficit",
            "one_step_cost", "reference_r", "native_r")
    return {key: [float(v), float(e)] for key, v, e in zip(keys, point, errors)}


if __name__ == "__main__":
    counts = {b: load_counts(b) for b in (8, 16, 32)}
    result = {"beta": .221654626, "boundary": "free", "method":
              "Empirical signed histograms by zero-field spin symmetry, eight native chains per side. "
              "Paired chain deletion across sizes, including calibration and replacement. "
              "Errors do not cover unsampled tails or the critical-temperature estimate.", "rows": []}
    for side in (8, 16):
        for e in (0., .4):
            row = summarize(counts[side], counts[2*side], side, e)
            print(side, e, row["one_step_cost"], flush=True)
            result["rows"].append({"child_side": side, "cap": e, **row})
    (HERE.parent / "output" / "split-block-seam-result.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
