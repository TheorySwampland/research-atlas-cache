# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Read the final spin and the physical magnetization on frozen positive-star paths."""

import json
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
model = runpy.run_path(str(HERE / "hub-path-return.py"))
path = model["PATH"]
hub = model["HUB"]
orbit_data = runpy.run_path(str(HERE / "hub-path-control.py"))
LABELS = ("secant_ratio", "response_bound", "pressure_bound", "field_in_native_sd")


def source(columns, which):
    if which == "box":
        return columns[..., 4]
    return columns[..., :4].mean(axis=-1)


def observables(moments, s):
    variance, prefix, partition, magnetic = moments
    strength_sq = s**2 * variance
    secant = (magnetic / partition) / (s * variance)
    response_bound = 6 * (1 / secant - 1) / strength_sq
    pressure_bound = 24 * (strength_sq / 2 - np.log(partition / prefix)) / strength_sq**2
    return np.array([secant, response_bound, pressure_bound, np.sqrt(strength_sq)])


def summarize(groups, s):
    """Each group contributes additive expectations from independently sampled chains."""
    means = [group.mean(axis=0) for group in groups]
    total = sum(means)
    point = observables(total, s)
    error_sq = np.zeros_like(point)
    for group, mean in zip(groups, means):
        leaves = [observables(total + (mean - row) / (len(group) - 1), s) for row in group]
        error_sq += (len(group) - 1) * np.var(leaves, axis=0)
    return {key: [float(value), float(se)] for key, value, se in
            zip(LABELS, point, np.sqrt(error_sq))}


def free_check(orbit, y, weights, s):
    reference = []
    for coefficients in orbit:
        partition = np.cosh(s * coefficients).prod(axis=1)
        mean_in_field = (coefficients * np.tanh(s * coefficients)).sum(axis=1)
        reference.append([(coefficients**2).sum(axis=1).mean(), 1.,
                          partition.mean(), (partition * mean_in_field).mean()])
    reference = np.asarray(reference)
    delta = weights - 1
    correction = np.stack([np.zeros(len(y)), delta.mean(axis=1),
                           (delta * np.cosh(s*y)).mean(axis=1),
                           (delta * y * np.sinh(s*y)).mean(axis=1)], axis=1)
    return {"independent_native_orbit_with_same_prefix_correction": summarize([reference, correction], s),
            "terminal_only_orbit": summarize([reference], s)}


def panel(case):
    side, bc = case["L"], case["boundary"]
    draws = [path["replica"](bc, side, i) for i in path["HOLDOUT"]]
    weights = np.exp(sum(path["action_layer"](draws, side, stage, 1.)[0]
                         for stage in case["frozen_prefix"]))
    train = [hub["raw_native"](bc, side, i)[0][:, 0, :] for i in path["TRAIN"]]
    samples = []
    for i, draw in zip(path["HOLDOUT"], draws):
        columns, filename = hub["raw_native"](bc, side, i)
        assert draw.source == str(filename.relative_to(HERE.parent / "output"))
        np.testing.assert_array_equal(draw.marks, columns[:, 0, :4])
        samples.append(columns[:, 0, :])
    if bc == "free":
        label = "long32" if side == 32 else "long"
        groups = [orbit_data["independent_orbit"](side, i, label)[0] for i in path["HOLDOUT"]]

    outputs = {}
    for which in ("box", "four_windows"):
        unit = np.sqrt(np.mean([np.mean(source(chain, which)**2) for chain in train]))
        y = np.stack([source(chain, which) / unit for chain in samples])
        out = {}
        if bc == "free":
            orbit = [source(group, which) / unit for group in groups]
        for s in (1., 2.):
            partition = weights * np.cosh(s*y)
            magnetic = weights * y * np.sinh(s*y)
            rows = np.stack([(y*y).mean(axis=1), weights.mean(axis=1),
                             partition.mean(axis=1), magnetic.mean(axis=1)], axis=1)
            out[str(s)] = summarize([rows], s)
            if bc == "free":
                out[str(s)].update(free_check(orbit, y, weights, s))
            if which == "box" and s == 1.:
                expected = case["terminal"][1]["summary"]["Z_1.0"]["value"]
                np.testing.assert_allclose(partition.mean(), expected, rtol=1e-12)
        outputs[which] = out
    return {"L": side, "boundary": bc, "results": outputs}


if __name__ == "__main__":
    old = json.loads((HERE.parent / "output" / "hub-path-return-result.json").read_text())
    result = {
        "beta": old["sampling_beta"],
        "prefix_budget": old["prefix_budget"],
        "method": "All frozen pre-root stages at full strength. Four held-out chains per geometry. "
                  "The field unit is fixed by separate training chains. Native variances are evaluated "
                  "out of sample. Free boxes also use separate long FK chains for the terminal-only "
                  "part and the held-out prefix correction. Errors are delete-one-chain standard "
                  "errors, added in quadrature for independent groups, conditional on training.",
        "panels": [panel(case) for case in old["size"]]
    }
    (HERE.parent / "output" / "terminal-response-result.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    for case in result["panels"]:
        box = case["results"]["box"]["2.0"]
        print(case["boundary"], case["L"], box.get("independent_native_orbit_with_same_prefix_correction",
                                                   box)["response_bound"])
