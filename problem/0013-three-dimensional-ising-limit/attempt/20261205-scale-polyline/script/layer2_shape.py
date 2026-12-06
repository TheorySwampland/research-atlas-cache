# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Exact conditioned layer-2 dipole correction on a dyadic block of 64 spins."""

import argparse
import json
import math
from pathlib import Path
import subprocess

import numpy as np

from block_reference import _block_transition, _logsum, _tilt, _unmarked_powers, _window_moments, exact_reference


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output" / "raw" / "shape-reference"
SUMS = np.arange(-64, 65, 2)
DIPOLES = np.arange(1025) / 128
CONTRAST = 1 - 2 * ((np.arange(8)[:, None] >> np.array([2, 1, 0])) & 1)
PSEUDOCOUNT = 64


def _compile():
    source = HERE / "layer2-shape.cpp"
    binary = OUTPUT / "layer2-shape"
    OUTPUT.mkdir(parents=True, exist_ok=True)
    if not binary.exists() or binary.stat().st_mtime < source.stat().st_mtime:
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        str(source), "-o", str(pending)], check=True)
        pending.replace(binary)
    return binary


def _child_log_probability(stage):
    d, a, u = (float(stage[key]) for key in ("d", "a", "u"))
    if not all(map(math.isfinite, (d, a, u))) or d <= 0:
        raise ValueError("first-stage d must be positive and d, a, u must be finite")
    with np.errstate(over="raise", invalid="raise"):
        square = ((2 * np.arange(9) - 8) / d) ** 2
        potential = (a - u * square) * square
        potential -= potential.max()
        log_mass = np.log([math.comb(8, k) for k in range(9)]) + potential
    return log_mass - _logsum(log_mass)


def tabulate_layer2_joint(first_stage):
    """Return log P(S, d2) for scalar first-level child law, axes S and d2/4."""
    log_child = _child_log_probability(first_stage)
    output = subprocess.run([str(_compile())], input=" ".join(map(str, log_child)) + "\n",
                            capture_output=True, text=True, check=True).stdout
    triples = np.loadtxt(output.splitlines())
    sums, d2 = triples[:, :2].astype(int).T
    if np.any((sums + 64) % 2) or np.any(d2 % 4) or np.any(np.abs(sums) > 64) or np.any(d2 > 4096):
        raise ArithmeticError("invalid sum or dipole from the joint tabulation")
    joint = np.full((len(SUMS), len(DIPOLES)), -np.inf)
    joint[(sums + 64) // 2, d2 // 4] = triples[:, 2]
    if not np.array_equal(np.isfinite(joint), np.isfinite(joint[::-1])):
        raise ArithmeticError("tabulated dipole support breaks spin-flip symmetry")
    # A stable average of equivalent rows removes summation-order asymmetry.
    joint = np.logaddexp(joint, joint[::-1]) - math.log(2)
    scalar = _unmarked_powers(log_child)[1]
    joint_sum = np.array([_logsum(row) for row in joint])
    np.testing.assert_allclose(joint_sum, scalar, rtol=0, atol=8e-12)
    np.testing.assert_allclose(joint[[0, -1], 0], 8 * log_child[[0, -1]], rtol=0, atol=1e-12)
    # Parseval equality at S=0 and D=8 has six configurations: ± each axis stripe.
    stripe = math.log(6) + 4 * (log_child[0] + log_child[-1])
    np.testing.assert_allclose(joint[32, -1], stripe, rtol=0, atol=1e-12)
    return joint


def _conditional_stats(log_conditional, dipoles, gamma):
    log_weight = log_conditional + gamma * dipoles
    peak = log_weight.max()
    scaled = np.exp(log_weight - peak)
    total = scaled.sum()
    return float(scaled @ dipoles / total), float(peak + math.log(total))


def _invert_mean(log_conditional, dipoles, target, baseline):
    if len(dipoles) == 1 or abs(target - baseline) <= 1e-14:
        return 0., 0.
    if not dipoles[0] < target < dipoles[-1]:
        raise ValueError("shrunk target must be inside the nonconstant conditional support")
    lower, upper = (-1., 0.) if target < baseline else (0., 1.)
    while _conditional_stats(log_conditional, dipoles, lower)[0] > target:
        lower *= 2
    while _conditional_stats(log_conditional, dipoles, upper)[0] < target:
        upper *= 2
    for _ in range(64):
        gamma = (lower + upper) / 2
        mean, normalizer = _conditional_stats(log_conditional, dipoles, gamma)
        if abs(mean - target) < 2e-13:
            return gamma, normalizer
        if mean < target:
            lower = gamma
        else:
            upper = gamma
    raise ArithmeticError("could not resolve the shape target mean")


def fit_layer2_shape(first_stage, mean_d, counts, *, pseudocount=PSEUDOCOUNT):
    """Fit to 65 signed-S rows at (S+64)//2; return signed-S shape and diagnostics.

    `lookup[str(S)]` is [gamma, log_normalizer], with energy increment
    gamma*D - log_normalizer(S). Dipole means are in D=d2/512 units.
    """
    mean_d = np.asarray(mean_d, dtype=float)
    counts = np.asarray(counts, dtype=float)
    if mean_d.shape != SUMS.shape or counts.shape != SUMS.shape:
        raise ValueError("expected 65 conditional means and counts for S=-64,-62,...,64")
    if np.any(~np.isfinite(counts)) or np.any(counts < 0) or np.any(counts != np.floor(counts)):
        raise ValueError("conditional counts must be finite nonnegative integers")
    if np.any(~np.isfinite(mean_d[counts > 0])):
        raise ValueError("observed conditional means must be finite")
    if not math.isfinite(pseudocount) or pseudocount <= 0:
        raise ValueError("pseudocount must be finite and positive")

    joint = tabulate_layer2_joint(first_stage)
    scalar = _unmarked_powers(_child_log_probability(first_stage))[1]
    lookup = {}
    rows = {}
    shaped_prior = np.empty(len(SUMS))
    max_log_normalization_error = 0.
    max_marginal_log_error = 0.
    max_target_error = 0.
    weighted_shift = 0.
    for s in range(0, 65, 2):
        index = (s + 64) // 2
        reflected = len(SUMS) - 1 - index
        sample = [index] if s == 0 else [reflected, index]
        count = int(counts[sample].sum())
        occupied = [i for i in sample if counts[i] > 0]
        support = np.isfinite(joint[index])
        dipoles = DIPOLES[support]
        log_joint = joint[index, support]
        log_marginal = _logsum(log_joint)
        log_conditional = log_joint - log_marginal
        baseline, _ = _conditional_stats(log_conditional, dipoles, 0.)
        empirical = float(counts[occupied] @ mean_d[occupied] / count) if count else None
        if empirical is None:
            target = baseline
        else:
            if not dipoles[0] - 2e-12 <= empirical <= dipoles[-1] + 2e-12:
                raise ValueError(f"empirical mean at |S|={s} falls outside the conditional dipole support")
            empirical = min(max(empirical, dipoles[0]), dipoles[-1])
            target = baseline + (empirical - baseline) * (count / (count + pseudocount))
        gamma, normalizer = _invert_mean(log_conditional, dipoles, target, baseline)
        fitted, _ = _conditional_stats(log_conditional, dipoles, gamma)
        shape = gamma * dipoles - normalizer
        normalization_error = abs(_logsum(log_conditional + shape))
        log_shaped_marginal = _logsum(log_joint + shape)
        shaped_prior[index] = shaped_prior[reflected] = log_shaped_marginal
        marginal_error = abs(log_shaped_marginal - scalar[index])
        max_log_normalization_error = max(max_log_normalization_error, normalization_error)
        max_marginal_log_error = max(max_marginal_log_error, marginal_error)
        max_target_error = max(max_target_error, abs(fitted - target))
        weighted_shift += count * (fitted - baseline)
        for signed in (-s, s):
            lookup[str(signed)] = [gamma, normalizer]
        rows[str(s)] = {"pooled_count": count, "support_size": len(dipoles),
                        "baseline_mean": baseline, "empirical_mean": empirical,
                        "target_mean": target, "fitted_mean": fitted}

    if max_log_normalization_error > 2e-11 or max_marginal_log_error > 2e-11 or max_target_error > 3e-13:
        raise ArithmeticError("conditional tilt failed normalization, marginal, or moment checks")
    return {
        "first_stage": {key: first_stage[key] for key in ("d", "a", "u")},
        "dipole": "sum of squared spatial-axis child contrasts of raw child sums, divided by 512",
        "pseudocount_per_abs_sum": pseudocount,
        "lookup": {str(s): lookup[str(s)] for s in SUMS},
        "by_abs_sum": rows,
        "log_parent_sum_prior_after_shape": shaped_prior.tolist(),
        "validation": {
            "joint_support_size": int(np.isfinite(joint).sum()),
            "max_abs_log_conditional_normalization_error": max_log_normalization_error,
            "max_abs_log_sum_marginal_error_vs_scalar": max_marginal_log_error,
            "max_abs_fitted_target_error": max_target_error,
            "observed_count": int(counts.sum()),
            "observed_weighted_mean_D_shift": weighted_shift / counts.sum() if counts.sum() else 0.,
        },
    }


def _propagate_shaped_endpoint(levels, shaped_prior):
    d, a, u = (levels[1][key] for key in ("d", "a", "u"))
    log_probability, _ = _tilt(np.asarray(shaped_prior), (SUMS / d)**2, a, u)
    for j, stage in enumerate(levels[2:], start=3):
        log_child = log_probability
        log_probability, log_factor, pair, _ = _block_transition(log_child, 2**j, j, stage, False)
    c, f, _ = _window_moments(log_child, pair, log_factor)
    return {"w2": c, "F": f, "K": 3*c**2 - f}


def _preliminary_native(side):
    counts = np.zeros(len(SUMS), dtype=np.int64)
    totals = np.zeros(len(SUMS))
    raw = HERE.parent / "output" / "raw" / "ensemble" / "native" / f"L{side}"
    for replica in range(4):
        with np.load(raw / f"replica-{replica:02d}.npz", allow_pickle=False) as archive:
            block = archive["block"]
        width = side // 4
        children = (block.reshape(len(block), width, 2, width, 2, width, 2)
                    .transpose(0, 1, 3, 5, 2, 4, 6).reshape(-1, 8).astype(np.int32))
        index = (children.sum(axis=1) + 64) // 2
        d2 = np.square(children @ CONTRAST).sum(axis=1)
        counts += np.bincount(index, minlength=len(SUMS))
        totals += np.bincount(index, weights=d2, minlength=len(SUMS)) / 512
    means = np.divide(totals, counts, out=np.zeros_like(totals), where=counts > 0)
    return means, counts


def _save(path, data):
    pending = path.with_suffix(".pending")
    pending.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")
    pending.replace(path)


def _save_summary(path, fit):
    report = json.loads(path.read_text()) if path.exists() else {"size": []}
    selected = {key: fit[key] for key in ("L", "training", "first_stage", "validation", "scalar_endpoint",
                                          "shaped_endpoint", "pseudocount_per_abs_sum")}
    selected["at_zero_sum"] = {**fit["by_abs_sum"]["0"], "gamma": fit["lookup"]["0"][0]}
    selected["gamma_range"] = [min(row[0] for row in fit["lookup"].values()),
                               max(row[0] for row in fit["lookup"].values())]
    report["size"] = sorted([row for row in report["size"] if row["L"] != fit["L"]] + [selected],
                            key=lambda row: row["L"])
    _save(path, report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, choices=(8, 16), required=True)
    parser.add_argument("--schedule", type=Path, help="fixed path schedule with levels j=1,..,log2 L")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--training", type=Path, help="signed sum means and counts from shaped stage-1 replicas")
    source.add_argument("--preliminary-native", action="store_true", help="use original native replicas 0–3")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--summary-output", type=Path, help="update a compact comparison and validation report")
    options = parser.parse_args()
    schedule_path = options.schedule or HERE.parent / "output" / "raw" / "path" / f"path-L{options.side}-schedule.json"
    schedule = json.loads(schedule_path.read_text())
    if schedule["L"] != options.side:
        raise ValueError("schedule lattice size differs from --side")
    if options.training:
        data = json.loads(options.training.read_text())
        if data.get("L", options.side) != options.side:
            raise ValueError("training lattice size differs from --side")
        mean, counts = data["mean_d"], data["counts"]
        provenance = str(options.training)
    else:
        mean, counts = _preliminary_native(options.side)
        provenance = "preliminary control: unshaped native replicas 00–03"
    result = fit_layer2_shape(schedule["levels"][0], mean, counts)
    result.update({"L": options.side, "training": provenance})
    endpoint = exact_reference(options.side, schedule["levels"])
    result["scalar_endpoint"] = {key: endpoint[key] for key in ("w2", "F", "K")}
    result["shaped_endpoint"] = _propagate_shaped_endpoint(schedule["levels"],
                                                           result["log_parent_sum_prior_after_shape"])
    errors = {key: abs(value - result["shaped_endpoint"][key]) for key, value in result["scalar_endpoint"].items()}
    result["validation"]["endpoint_abs_error_vs_scalar"] = errors
    if max(errors.values()) > 2e-11:
        raise ArithmeticError("non-root shape changed the propagated endpoint moments")
    if options.output:
        _save(options.output, result)
    else:
        print(json.dumps(result, indent=2, allow_nan=False))
    if options.summary_output:
        _save_summary(options.summary_output, result)


if __name__ == "__main__":
    main()
