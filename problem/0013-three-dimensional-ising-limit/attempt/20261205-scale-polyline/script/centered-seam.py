# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Independent exact-reference seam perturbations with a fixed-sum variance check."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import math
from pathlib import Path
import struct
import subprocess

import numpy as np

from block_reference import LOG_LEAF, _log_convolve, _tilt, exact_reference


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "centered-seam"
FORMAT = "centered-seam/1"
REPLICAS = 8
ESS_FRACTION = 0.02
ESS_MINIMUM = 1000
MAXIMUM_WEIGHT = 0.01


def _cdf(log_weight):
    distribution = np.exp(log_weight - np.max(log_weight))
    cdf = np.cumsum(distribution)
    return cdf / cdf[-1]


def _powers(log_child):
    p2 = _log_convolve(log_child, log_child)
    p4 = _log_convolve(p2, p2)
    p8 = _log_convolve(p4, p4)
    return log_child, p2, p4, p8


def _child_second_moments(powers, prior_moments):
    child, p2, p4, p8 = powers
    p7 = _log_convolve(_log_convolve(p4, p2), child)
    child_volume = len(child) - 1
    volume = len(p8) - 1
    output = np.empty((len(p8), prior_moments.shape[1] + 1))
    for k in range(len(p8)):
        indices = np.arange(max(0, k - 7 * child_volume), min(k, child_volume) + 1)
        log_weight = child[indices] + p7[k - indices]
        weights = np.exp(log_weight - np.max(log_weight))
        output[k, :-1] = (weights @ prior_moments[indices]) / weights.sum()
        output[k, -1] = (2 * k - volume) ** 2
    return output


def _correlations(conditional_moments):
    # For a pair whose lowest common block is at level j, exchangeability
    # gives E[spin_x spin_y|S] = (E[S_j²|S]−8E[S_{j−1}²|S])/(56 n_{j−1}²).
    base = np.ones((len(conditional_moments), 1))
    pairs = (conditional_moments[:, 1:] - 8 * conditional_moments[:, :-1]) / (
        56 * 8. ** (2 * np.arange(conditional_moments.shape[1] - 1)))
    return np.concatenate((base, pairs), axis=1)


def make_table(path, side, beta, levels):
    log_child = LOG_LEAF
    fixed_moments = np.ones((2, 1))
    powers_by_level = []
    for j, stage in enumerate(levels, start=1):
        powers = _powers(log_child)
        powers_by_level.append(powers)
        volume = 8**j
        d, a, u = (stage[key] for key in ("d", "a", "u"))
        log_child, _ = _tilt(powers[-1], ((2 * np.arange(volume + 1) - volume) / d)**2, a, u)
        if j < len(levels):
            fixed_moments = _child_second_moments(powers, fixed_moments)
    pending = path.with_suffix(".pending")
    with pending.open("wb") as stream:
        stream.write(struct.pack("=Id", side, beta))
        _cdf(log_child).astype("=f8").tofile(stream)
        for powers in powers_by_level[1:]:
            for half in powers[:3]:
                half_volume = len(half) - 1
                for k in range(2 * half_volume + 1):
                    left = np.arange(max(0, k - half_volume), min(k, half_volume) + 1)
                    _cdf(half[left] + half[k - left]).astype("=f8").tofile(stream)
        _correlations(fixed_moments).astype("=f8").tofile(stream)
    pending.replace(path)


def compile_sampler():
    source = HERE / "centered-seam.cpp"
    binary = RAW / "centered-seam"
    if not binary.exists() or binary.stat().st_mtime < source.stat().st_mtime:
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        str(source), "-o", str(pending)], check=True)
        pending.replace(binary)
    return binary


def run_replica(binary, table, prefix, replica, draws):
    label = f"{FORMAT}:{prefix}:{replica}"
    seed = int.from_bytes(sha256(label.encode()).digest()[:8], "big")
    path = RAW / f"{prefix}-{replica:02d}.bin"
    if not path.exists():
        pending = path.with_suffix(".pending")
        subprocess.run([str(binary), str(table), str(seed), str(draws), str(pending)], check=True)
        pending.replace(path)
    values = np.fromfile(path, dtype="=f8")
    if len(values) != 8 * draws or not np.isfinite(values).all():
        raise ValueError(f"invalid sample rows in {path}")
    return values.reshape(draws, 8)


def _jackknife(rows, estimator):
    values = np.asarray(estimator(rows))
    deleted = np.stack([estimator(np.delete(rows, i, axis=0)) for i in range(len(rows))])
    se = np.sqrt((len(rows) - 1) * np.mean((deleted - deleted.mean(axis=0))**2, axis=0))
    return values, se


def _as_estimates(keys, values, errors):
    return {key: {"value": float(value), "replica_se": float(se)} for key, value, se in zip(keys, values, errors)}


def _baseline(rows):
    c, f, centered, ordinary, odd_variance, ordinary_conditional, _, root_square = rows.reshape(-1, 8).T
    mean_c, mean_f = c.mean(), f.mean()
    zero_c, zero_f = c - mean_c, f - mean_f
    ordinary_centered = ordinary - ordinary.mean()
    c1, f1 = np.mean(zero_c * ordinary_centered), np.mean(zero_f * ordinary_centered)
    c2 = np.mean(zero_c * ordinary_centered**2)
    f2 = np.mean(zero_f * ordinary_centered**2)
    cr1, fr1 = np.mean(zero_c * centered), np.mean(zero_f * centered)
    cr2, fr2 = np.mean(zero_c * odd_variance), np.mean(zero_f * odd_variance)
    cc1, fc1 = np.mean(zero_c * ordinary_conditional), np.mean(zero_f * ordinary_conditional)
    return [mean_c, mean_f, 3 * mean_c**2 - mean_f, root_square.mean(),
            centered.mean(), np.var(centered), odd_variance.mean(), np.var(ordinary), ordinary.mean(),
            cr1, fr1, 6 * mean_c * cr1 - fr1, cr2, fr2, 6 * mean_c * cr2 - fr2,
            c1, f1, 6 * mean_c * c1 - f1, cc1, fc1, 6 * mean_c * cc1 - fc1,
            c2, f2, 6 * c1**2 + 6 * mean_c * c2 - f2]


def _weighted_endpoint(rows, column, t):
    c, f = rows[:, :, :2].reshape(-1, 2).T
    unweighted_c, unweighted_f = c.mean(), f.mean()
    unweighted_k = 3 * unweighted_c**2 - unweighted_f
    logw = t * rows[:, :, column]
    w = np.exp(logw - logw.max()).ravel()
    w /= w.sum()
    weighted_c, weighted_f = np.dot(w, c), np.dot(w, f)
    weighted_k = 3 * weighted_c**2 - weighted_f
    return np.array([weighted_c, weighted_f, weighted_k, weighted_k - unweighted_k])


def _importance(rows, column, t, unit):
    logw = t * rows[:, :, column]
    weights = np.exp(logw - logw.max())
    weights /= weights.sum()
    ess = 1 / np.square(weights).sum()
    largest_weight = weights.max()
    replica_ess = weights.sum(axis=1)**2 / np.square(weights).sum(axis=1)
    replica_weight = weights.sum(axis=1).max()
    passed = ess >= max(ESS_MINIMUM, ESS_FRACTION * weights.size) and largest_weight <= MAXIMUM_WEIGHT
    result = {"t": t, "ess": float(ess), "ess_fraction": float(ess / weights.size),
              "largest_weight_fraction": float(largest_weight), "smallest_replica_ess": float(replica_ess.min()),
              "largest_replica_weight_fraction": float(replica_weight), "overlap_pass": bool(passed)}
    if passed:
        values, errors = _jackknife(rows, lambda reps: _weighted_endpoint(reps, column, t))
        values[-1] /= unit
        errors[-1] /= unit
        result["estimate"] = _as_estimates(("C", "F", "K", "paired_change_K_over_native_V_squared"), values, errors)
    return result


def verify_l4(beta):
    n, side = 8, 4
    sites = np.indices((side,) * 3).reshape(3, -1).T
    corner = (sites // 2) @ np.array([4, 2, 1])
    odd_corners = (1, 2, 4, 7)
    even_corners = (0, 3, 5, 6)
    lookup = {tuple(x): i for i, x in enumerate(sites)}
    fixed_odd_counts = (1, 3, 4, 6)
    fixed_even_patterns = (7, 85, 234, 253)
    sigma = np.zeros(len(sites))
    mean = np.zeros(8)
    for o, pattern in zip(even_corners, fixed_even_patterns):
        sigma[corner == o] = 2 * ((pattern >> np.arange(n)) & 1) - 1
        mean[o] = sigma[corner == o].mean()
    for o, count in zip(odd_corners, fixed_odd_counts):
        mean[o] = (2 * count - n) / n
    field = np.zeros(len(sites))
    count_edges = 0
    for original, x in enumerate(sites):
        for axis in range(3):
            y = x.copy()
            y[axis] = (y[axis] + 1) % side
            neighbor = lookup[tuple(y)]
            if corner[original] == corner[neighbor]:
                continue
            even, odd = (neighbor, original) if corner[original] in odd_corners else (original, neighbor)
            field[odd] += beta * (sigma[even] - mean[corner[even]])
            count_edges += 1
    assert count_edges == 6 * side**2
    exact_mean, exact_var, formula_var = 0., 0., 0.
    log2 = np.array([-math.log(2), -math.log(2)])
    correlations = _correlations(_child_second_moments(_powers(log2), np.ones((2, 1))))
    for o, count in zip(odd_corners, fixed_odd_counts):
        states = np.array([mask for mask in range(256) if mask.bit_count() == count])
        signs = 2 * ((states[:, None] >> np.arange(n)) & 1) - 1
        h = field[corner == o]
        score = (signs - mean[o]) @ h
        exact_mean += score.mean()
        exact_var += score.var()
        square = h @ h
        formula_var += square * (1 - mean[o]**2) + (h.sum()**2 - square) * (correlations[count, 1] - mean[o]**2)
    np.testing.assert_allclose([exact_mean, exact_var - formula_var], [0, 0], rtol=0, atol=2e-14)
    return {"seam_edges": count_edges, "odd_child_positive_counts": fixed_odd_counts,
            "centered_conditional_mean": exact_mean, "enumerated_conditional_variance": exact_var,
            "covariance_formula_variance": formula_var, "absolute_variance_error": abs(exact_var - formula_var)}


def diagnose(binary, workers, side, settings, draws):
    beta = settings["beta"]
    levels = next(design["levels"] for design in settings["design"] if design["u"] == .15)
    native_variance = settings["native_validation"]["V"]
    unit = native_variance["estimate"]**2
    frozen = {"L": side, "beta": beta, "levels": levels, "draws_per_replica": draws}
    key = sha256(json.dumps(frozen, sort_keys=True).encode() + (HERE / "centered-seam.cpp").read_bytes()).hexdigest()[:12]
    prefix = f"L{side}-{key}"
    table = RAW / f"{prefix}.table"
    if not table.exists():
        make_table(table, side, beta, levels)
    (RAW / f"{prefix}-inputs.json").write_text(json.dumps(frozen, indent=2) + "\n")
    rows = np.stack(list(workers.map(lambda rep: run_replica(binary, table, prefix, rep, draws), range(REPLICAS))))
    actual = exact_reference(side, levels)
    exact = {"C": actual["w2"], "F": actual["F"], "K": actual["K"],
             "root_mean_square": actual["levels"][-1]["second_moment_scaled"] * (levels[-1]["d"] / side**3)**2}
    labels = ("C", "F", "K", "root_mean_square", "centered_score_mean", "centered_score_variance_direct",
              "centered_score_variance_conditional", "ordinary_score_variance", "ordinary_score_mean",
              "centered_C_prime_direct", "centered_F_prime_direct", "centered_K_prime_direct",
              "centered_C_second_conditional", "centered_F_second_conditional", "centered_K_second_conditional",
              "ordinary_C_prime_direct", "ordinary_F_prime_direct", "ordinary_K_prime_direct",
              "ordinary_C_prime_conditional", "ordinary_F_prime_conditional", "ordinary_K_prime_conditional",
              "ordinary_C_second_direct", "ordinary_F_second_direct", "ordinary_K_second_direct")
    baseline_values, baseline_errors = _jackknife(rows, _baseline)
    baseline = _as_estimates(labels, baseline_values, baseline_errors)
    for key, value in exact.items():
        if abs(value - baseline[key]["value"]) > 6 * baseline[key]["replica_se"]:
            raise ArithmeticError(f"L={side} independent ancestral sample disagrees with exact {key}")
    native_units = {key: {field: value / unit for field, value in baseline[key].items()}
                    for key in labels if "_K_prime_" in key or "_K_second_" in key}
    return {**frozen, "raw_prefix": prefix, "replicas": REPLICAS, "native_V": native_variance,
            "seam_edges": 6 * side**2, "exact_H": exact, "exact_H_K_over_native_V_squared": exact["K"] / unit,
            "exact_centered_first_derivative": {"C": 0., "F": 0., "K": 0.},
            "baseline": baseline, "K_derivatives_in_fixed_native_units": native_units,
            "importance": {train: [_importance(rows, column, t, unit) for t in (.25, .5, 1.)]
                           for train, column in (("centered_residual", 2), ("ordinary_seam_bonds", 3))}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, nargs="+", choices=(8, 16), default=(8, 16))
    parser.add_argument("--draws", type=int, default=8192, help="independent draws per replica")
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    parser.add_argument("--output", type=Path, default=HERE.parent / "output" / "centered-seam-result.json")
    options = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    binary = compile_sampler()
    pilot = json.loads((HERE.parent / "output" / "block-reference.json").read_text())
    sizes = {row["L"]: row for row in pilot["size"]}
    report = {
        "format": FORMAT,
        "sampling": "independent exact ancestral draws, using binary conditional sums of eight child blocks and uniform masks at fixed leaf-block count",
        "normalization": "native held-out window V is treated as a fixed physical unit; errors come from independent reference replicas",
        "centered_score": "beta times the sum over all original cross-octant edges of (spin_even−mean_even)(spin_odd−mean_odd)",
        "ordinary_score": "beta times the original top seam spin products, including both parallel periodic faces; lower-level hierarchical potentials are kept",
        "decomposition": "the ordinary score additionally contains beta times the seam sum of mean_even*spin_odd + mean_odd*spin_even − mean_even*mean_odd",
        "quadratic_response": "at t=0 the exact centered slope vanishes; C and F centered second derivatives use covariance with the exact conditional variance of the odd spins weighted by the even seam field",
        "importance_gate": {"ess_minimum": ESS_MINIMUM, "ess_fraction_minimum": ESS_FRACTION,
                            "maximum_largest_weight_fraction": MAXIMUM_WEIGHT},
        "exact_L4_check": verify_l4(sizes[8]["beta"]), "size": [],
    }
    with ThreadPoolExecutor(max_workers=options.workers) as workers:
        for side in sorted(set(options.side)):
            result = diagnose(binary, workers, side, sizes[side], options.draws)
            report["size"].append(result)
            pending = options.output.with_suffix(".pending")
            pending.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
            pending.replace(options.output)
            print(f"L{side}: independent seam diagnostic complete, {REPLICAS * options.draws} draws", flush=True)


if __name__ == "__main__":
    main()
