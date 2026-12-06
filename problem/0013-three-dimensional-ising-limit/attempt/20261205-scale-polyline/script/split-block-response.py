# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Compare two variance-matched, recursively summed eight-child Ising models."""

import json
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
hierarchy = runpy.run_path(str(HERE / "block_reference.py"))
native = runpy.run_path(str(HERE / "star-current-run.py"))
logsum = hierarchy["_logsum"]
convolve = hierarchy["_log_convolve"]


def fourfold(log_weights):
    pair = convolve(log_weights, log_weights)
    return convolve(pair, pair)


def stable_dot(log_weights, values):
    return float(np.sum(np.exp(log_weights - logsum(log_weights)) * values))


def readout(log_law, x):
    positive_field = log_law + 2 * x
    return {"r": stable_dot(positive_field, x) / 2,
            "pressure": logsum(positive_field) - logsum(log_law),
            "fourth_deficit": 3 - stable_dot(log_law, x**4)}


def path(variances, asymmetry, grid=None):
    law = np.full(2, -np.log(2.))
    x = np.array([-1., 1.])
    panels = []
    for level, (child_v, parent_v) in enumerate(zip(variances, variances[1:]), start=1):
        ratio = parent_v / child_v
        # The prospective Gaussian variance before the parent tilt cannot exceed the target.
        excess = min(asymmetry, max(0., (1 - 1 / (8 * ratio)) * .8))
        strong = fourfold(law + (excess / (1 + excess)) * x**2)
        weak = strong if excess == 0 else fourfold(law)
        prior = convolve(strong, weak)
        # All sums have equally spaced support symmetric about zero.
        step = (x[1] - x[0]) / (8 * np.sqrt(ratio))
        x = step * (np.arange(len(prior)) - (len(prior) - 1) / 2)
        if grid is not None:
            spacing, cutoff = grid
            if step < spacing * .999:
                points = int(np.floor(min(x[-1], cutoff) / spacing))
                mesh = spacing * np.arange(-points, points + 1)
                prior = np.interp(mesh, x, prior)
                x = mesh
            else:
                keep = np.abs(x) <= cutoff
                prior, x = prior[keep], x[keep]
        coefficient = hierarchy["_fit_quadratic"](prior, x**2, 0.)
        assert coefficient >= -1e-10
        law, _ = hierarchy["_tilt"](prior, x**2, coefficient, 0.)
        assert abs(stable_dot(law, x**2) - 1) < 1e-11
        panels.append({"side": 2**level, "variance": parent_v, "parent_quadratic": coefficient,
                       "asymmetry": excess,
                       "linear_fourth_gain": 8 * ratio**2 * (1 + 6*excess**2 + excess**4),
                       **readout(law, x)})
    return panels


def physical(side, boundary):
    mean_square = []
    response = []
    for i in (*native["TRAIN"], *native["HOLDOUT"]):
        replica = native["replica"](boundary, side, i)
        if i in native["TRAIN"]:
            # The sums of squares are over every child, before adding any interactions.
            mean_square.append([squares.mean() / ((side//b)**3 * b**6)
                                for b, squares in zip((2**j for j in range(1, side.bit_length())),
                                                      replica.parent_square.T)])
        else:
            response.append(np.sqrt(replica.parent_square[:, -1]) / side**3)
    variances = [1., *np.mean(mean_square, axis=0).tolist()]
    strength = 2 / np.sqrt(variances[-1])
    def thermal(m):
        return float(np.mean(m * np.sinh(strength*m)) / np.mean(np.cosh(strength*m))
                     / (2 * np.sqrt(variances[-1])))
    means = np.stack(response)
    unmodified = thermal(means)
    leave = [thermal(np.delete(means, i, axis=0)) for i in range(len(means))]
    return variances, {"native_r_in_frozen_units": unmodified,
                       "delete_chain_se": float(np.sqrt(len(means)-1)*np.std(leave)),
                       "native_variance_ratio_to_frozen": float(np.mean(means**2)/variances[-1])}


if __name__ == "__main__":
    rows = []
    levels = 5
    for power in (0., .25):
        v = [2**(-1.5*j)*(1+j)**power for j in range(levels+1)]
        rows.append({"case": f"marginal_w_power_{power}", "variance": v})
    for boundary in ("free", "periodic"):
        v, check = physical(32, boundary)
        rows.append({"case": f"{boundary}_32_training", "variance": v, **check})
    for row in rows:
        row["path"] = {str(e): path(row["variance"], e) for e in (0., .4)}
        print(row["case"], [[round(stage["r"], 5) for stage in stages]
                            for stages in row["path"].values()], flush=True)
    continuation = []
    # The cutoff and mesh are varied independently. These large-depth results are numerical.
    v = [2**(-1.5*j) for j in range(25)]
    for spacing, cutoff in ((.05, 14.), (.025, 14.), (.025, 20.)):
        for asymmetry in (0., .4):
            levels = path(v, asymmetry, (spacing, cutoff))
            continuation.append({"spacing": spacing, "cutoff": cutoff, "asymmetry": asymmetry,
                                 "levels": levels})
            print("continuation", spacing, cutoff, asymmetry, levels[-1]["r"], flush=True)
    record = {"finite_sum": rows, "interpolated": continuation}
    (HERE.parent / "output" / "split-block-response-result.json").write_text(json.dumps(record, indent=2, allow_nan=False) + "\n")
