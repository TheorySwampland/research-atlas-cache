# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Read the native separated four-window deficit from six ordinary field susceptibilities."""

from itertools import product
import math
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
HELPER = runpy.run_path(str(HERE / "wick-path-run.py"))
FIELDS = (0.0125, 0.025, 0.05)
SIGNS = (-1, 1)
WEIGHTS = np.array([64., -20., 1.]) / 45


def ordinary_pair(group, strength, sign):
    """Native FK orbit averaged in the indicated fixed external field."""
    a, b = group[:, :, 0], group[:, :, 3]
    v = strength * (group[:, :, 1] + sign * group[:, :, 2])
    tanh = np.tanh(v)
    weight = np.prod(np.cosh(v), axis=1)
    a_mean = (a*tanh).sum(axis=1)
    b_mean = (b*tanh).sum(axis=1)
    pair = (a*b*(1-tanh**2)).sum(axis=1) + a_mean*b_mean
    return np.array([weight.mean(), (weight*a_mean).mean(), (weight*b_mean).mean(),
                     (weight*pair).mean()])


def one_replica(group, unit):
    group = group / math.sqrt(unit)
    mark_variance = (group**2).sum(axis=1).mean(axis=0)
    baseline = (group[:, :, 0]*group[:, :, 3]).sum(axis=1).mean()
    fixed_fields = np.array([[ordinary_pair(group, s, sign) for sign in SIGNS] for s in FIELDS])
    return np.r_[mark_variance, baseline, fixed_fields.ravel()]


def extrapolate(stats):
    variances = stats[:4]
    variance = variances.mean()
    baseline = stats[4]
    fields = stats[5:].reshape((len(FIELDS), 2, 4))
    z, first, last, pair = fields.transpose(2, 0, 1)
    c = pair/z - first*last/z**2
    # Swap x and y followed by a spin flip fixes the antisymmetric field and
    # changes the signs of both marked observables, so their true means vanish.
    c[:, 0] = pair[:, 0]/z[:, 0]
    gap = (c[:, 0]-c[:, 1]) / (2*np.square(FIELDS)*variance**2)
    suppression = (baseline-c)/variance
    result = {"reconstructed_K": float(WEIGHTS @ gap),
              "base_pair_over_V": baseline/variance,
              "heldout_V_in_training_units": variance}
    for i, s in enumerate(FIELDS):
        result[f"K_estimator_at_{s}"] = gap[i]
        for j, sign in enumerate(("opposite", "same")):
            result[f"{sign}_{s}_pair_over_V"] = c[i, j]/variance
            result[f"{sign}_{s}_suppression_over_V"] = suppression[i, j]
            result[f"{sign}_{s}_Z_ratio"] = z[i, j]

    # Cauchy bound with radius 1/(sd_2+sd_3), in the physical training units.
    radius = 1/(np.sqrt(variances[1]) + np.sqrt(variances[2]))
    e = math.exp(.5)
    d = 2-e
    cap = math.sqrt(variances[0]*variances[3])*(2*e/d + e**2/d**2)
    ratio = FIELDS[-1]/radius
    result["analytic_error_plug_in_native_2pt"] = cap*ratio**6/(45*radius**2*(1-ratio**2)*variance**2)
    return result


def summarize(replicas):
    full = extrapolate(np.mean(replicas, axis=0))
    removed = [extrapolate(np.delete(replicas, k, axis=0).mean(axis=0)) for k in range(len(replicas))]
    return {key: {"value": float(value), "replica_se": float(math.sqrt(len(replicas)-1)
                * np.std([row[key] for row in removed]))} for key, value in full.items()}


def evaluate(side, long_confirmation):
    train = [HELPER["load_replica"]("free", side, i)[0] for i in HELPER["TRAIN"]]
    unit = np.mean([np.mean(rep[:, :4]**2) for rep in train])
    replica = []
    for i in HELPER["HOLDOUT"]:
        grouped = HELPER["load_orbit"](side, i, train[0].shape[1], long_confirmation)
        replica.append(one_replica(grouped[:, :, :4], unit))
    return {"L": side, "long_confirmation": long_confirmation, "training_window_variance": float(unit),
            "holdout_replicas": list(HELPER["HOLDOUT"]), "result": summarize(np.stack(replica))}


def self_test():
    rng = np.random.default_rng(78125)
    groups = rng.normal(size=(1, 5, 4))
    spins = np.array(list(product((-1, 1), repeat=5))) @ groups[0]
    for sign in SIGNS:
        s = .65
        weight = np.exp(s*(spins[:, 1]+sign*spins[:, 2]))
        expected = np.mean(np.column_stack((weight, weight*spins[:, 0], weight*spins[:, 3],
                                            weight*spins[:, 0]*spins[:, 3])), axis=0)
        np.testing.assert_allclose(ordinary_pair(groups, s, sign), expected, atol=1e-13, rtol=1e-13)


def main():
    self_test()
    instances = [evaluate(L, confirm) for L, confirm in ((8, False), (8, True), (16, False), (32, False))]
    record = {"scope": "free original Ising, true interior four-window geometry; last-scale source pair",
              "beta_for_sampling": 0.221654626, "frozen_source_strengths": FIELDS,
              "response": "opposite-polarity connected C14 minus same-polarity connected C14",
              "inputs": "native FK orbit averaged ordinary connected two-point in six deterministic external fields",
              "uncertainty": "delete-one-independent-chain standard errors, fixed training normalization",
              "direct_native_four_point_input": False, "size": instances}
    HELPER["write"](HERE.parent / "output" / "paired-field-result.json", record)
    for item in instances:
        print(item["L"], item["long_confirmation"], item["result"]["reconstructed_K"], flush=True)


if __name__ == "__main__":
    main()
