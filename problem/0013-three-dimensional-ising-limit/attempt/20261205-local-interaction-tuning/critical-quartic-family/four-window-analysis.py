# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Calibrate the finite-volume star tilt and estimate its four-window response.

Run with `uv run four-window-analysis.py INPUT_DIR`. Each input CSV contains
one independent chain. Rows are successive retained sweeps.
"""

import argparse
import json
import re
from pathlib import Path

import numpy as np
from scipy.stats import t


BASE_COLUMNS = ("E1", "E2", "Q", "V", "C", "W", "Vfk", "Cfk", "Wfk")
ENERGY_COLUMNS = (*BASE_COLUMNS, "Et1", "Et2", "Qt", "Eax", "Q20")
COLUMNS = (*ENERGY_COLUMNS, "V0", "C01")
SCHEMA = {len(names): names for names in (BASE_COLUMNS, ENERGY_COLUMNS, COLUMNS)}
PATHS = {
    "disjoint": (("Et1", "Et2"), "Qt"),
    "trihedral": (("E1", "E2"), "Q"),
    "all20": (("E1", "E2", "Eax"), "Q20"),
}
CHAIN_NAME = re.compile(r"([pf])-L([1-9]\d*)-R([1-9]\d*)-c(\d+)\.csv")
DEFAULT_H = 0.00055725393
MATCH_TOLERANCE = 1e-10


def read_chain(path):
    column_order = None
    with path.open(encoding="utf-8-sig") as file:
        for line in file:
            if line.strip() and not line.lstrip().startswith("#"):
                fields = tuple(field.strip() for field in line.strip().split(","))
                expected = SCHEMA.get(len(fields))
                if expected is not None and set(fields) == set(expected):
                    column_order = [fields.index(name) for name in expected]
                else:
                    file.seek(0)
                break
        try:
            data = np.loadtxt(file, delimiter=",", ndmin=2)
        except ValueError as error:
            raise ValueError(f"{path}: expected numeric sweeps with columns {COLUMNS}") from error
    width = data.shape[1]
    if width not in SCHEMA or not data.size or not np.isfinite(data).all():
        raise ValueError(f"{path}: expected a nonempty table of finite values")
    if column_order is not None:
        if width != len(column_order):
            raise ValueError(f"{path}: header and data have different column counts")
        data = data[:, column_order]
    return data


def calibrate(energy, field, initial):
    """Minimize log mean exp(field + energy @ coefficient).

    The columns of energy have baseline mean zero and variance one.
    """

    def evaluate(coefficient):
        log_weight = field + np.einsum("ni,i->n", energy, coefficient)
        shift = log_weight.max()
        weight = np.exp(log_weight - shift)
        total = weight.sum()
        weight /= total
        gradient = np.einsum("n,ni->i", weight, energy)
        objective = shift + np.log(total / len(weight))
        return objective, gradient, weight

    coefficient = initial
    objective, gradient, weight = evaluate(coefficient)
    for _ in range(100):
        error = np.max(np.abs(gradient))
        if error <= MATCH_TOLERANCE:
            return coefficient, weight, gradient
        centered_energy = energy - gradient
        hessian = np.einsum("n,ni,nj->ij", weight, centered_energy, centered_energy)
        step = -np.linalg.solve(hessian, gradient)
        directional_derivative = gradient @ step
        damping = 1.0
        for _ in range(40):
            trial = coefficient + damping * step
            trial_objective, trial_gradient, trial_weight = evaluate(trial)
            sufficient_decrease = objective + 1e-4 * damping * directional_derivative
            roundoff = 8 * np.spacing(max(1.0, abs(objective)))
            near_equal = (
                trial_objective <= objective + roundoff
                and np.max(np.abs(trial_gradient)) < error
            )
            if (trial_objective < objective and trial_objective <= sufficient_decrease) or near_equal:
                coefficient = trial
                objective, gradient, weight = trial_objective, trial_gradient, trial_weight
                break
            damping *= 0.5
        else:
            raise ValueError(f"Newton line search stalled at standardized residual {error:.3g}")
    raise ValueError("Newton calibration did not converge")


def deficit(moments):
    """Evaluate the four-window deficit and its gradient in the moment means."""
    v, c, w = moments[:3]
    if len(moments) == 3:
        if v <= 0:
            raise ValueError("The mean window variance must be positive")
        value = (3 * c**2 - w) / v**2
        return value, np.array([-2 * value / v, 6 * c / v**2, -1 / v**2])

    v0, c01 = moments[3:]
    v1 = (4 * v - v0) / 3
    c11 = 2 * c - c01
    if min(v0, v1) <= 0:
        raise ValueError("The mean variance of each window class must be positive")
    normalization = np.sqrt(v0 * v1**3)
    value = (3 * c01 * c11 - w) / normalization
    gradient = np.array([
        -2 * value / v1,
        6 * c01 / normalization,
        -1 / normalization,
        -0.5 * value * (1 / v0 - 1 / v1),
        3 * (c11 - c01) / normalization,
    ])
    return value, gradient


def estimate(data, h, energy_columns, field_column, moment_names, volume):
    energy = data[:, energy_columns]
    energy_means = energy.mean(axis=0)
    energy -= energy_means
    scale = np.sqrt(np.einsum("ni,ni->i", energy, energy) / len(data))
    if np.any(scale == 0):
        raise ValueError("All matched energies must vary across the retained sweeps")
    energy /= scale
    q = data[:, field_column] - data[:, field_column].mean()
    energy_covariance = np.einsum("ni,nj->ij", energy, energy) / len(data)
    energy_q_covariance = np.einsum("ni,n->i", energy, q) / len(data)
    tangent = -np.linalg.solve(energy_covariance, energy_q_covariance)
    coefficient, weight, residual = calibrate(energy, h * q, h * tangent)

    spin = data[:, [COLUMNS.index(name) for name in moment_names]]
    spin0 = spin.mean(axis=0)
    fk0 = data[:, 6:9].mean(axis=0)
    spin_h = np.einsum("n,ni->i", weight, spin)
    d0_spin, deficit_gradient = deficit(spin0)
    d0_fk, _ = deficit(fk0)
    dh_spin, _ = deficit(spin_h)
    delta = dh_spin - d0_spin if h != 0 else 0.0

    calibrated_score = q + np.einsum("ni,i->n", energy, tangent)
    covariance = np.einsum("n,ni->i", calibrated_score, spin - spin0) / len(data)
    slope = deficit_gradient @ covariance
    star_gain = np.einsum("n,n->", weight, q) - q.mean() if h != 0 else 0.0
    values = {
        "d0_fk": d0_fk,
        "d0_spin": d0_spin,
        "d0_spin_minus_fk": d0_spin - d0_fk,
        "delta": delta,
        "d_modified": d0_fk + delta,
        "slope": slope,
        "linear_delta": h * slope,
        "nonlinearity": delta - h * slope,
        "fisher_per_site": np.var(calibrated_score) / volume,
        "star_gain_per_site": star_gain / volume,
    }
    if len(moment_names) == 5:
        d0_pooled, _ = deficit(spin0[:3])
        dh_pooled, _ = deficit(spin_h[:3])
        pooled_delta = dh_pooled - d0_pooled if h != 0 else 0.0
        values["delta_pooled_minus_physical"] = pooled_delta - delta
    for i, (coupling, derivative) in enumerate(zip(coefficient / scale, tangent / scale), 1):
        values[f"k{i}"] = coupling
        values[f"k{i}_slope"] = derivative
    diagnostics = {
        "weight_ess_fraction": 1 / (len(weight) * np.einsum("n,n->", weight, weight)),
        "max_normalized_weight": weight.max(),
        "match_residual": (residual * scale).tolist(),
        "match_residual_in_baseline_sd": residual.tolist(),
        "baseline_energy_mean": energy_means.tolist(),
        "baseline_energy_sd": scale.tolist(),
        "energy_covariance_condition": np.linalg.cond(energy_covariance),
        "moments_0_spin": dict(zip(moment_names, spin0)),
        "moments_0_fk": dict(zip(COLUMNS[3:6], fk0)),
        "moments_h_spin": dict(zip(moment_names, spin_h)),
    }
    return values, diagnostics


def delete_group(data, sizes, estimate_path, point):
    """Return weighted delete-group jackknife errors, refitting each omission.

    The pseudovalue weights reduce to the usual delete-one jackknife when
    the omitted groups all contain the same number of sweeps.
    """
    if len(sizes) < 2:
        return None, None
    pseudo_values = []
    ess_fractions = []
    fractions = np.asarray(sizes) / len(data)
    edges = np.r_[0, np.cumsum(sizes)]
    full = np.array(list(point.values()))
    for index, (lo, hi) in enumerate(zip(edges, edges[1:])):
        kept = np.concatenate((data[:lo], data[hi:]))
        try:
            result, diagnostics = estimate_path(kept)
        except (ValueError, np.linalg.LinAlgError) as error:
            raise ValueError(f"omitting group {index + 1}: {error}") from error
        fraction = fractions[index]
        deleted = np.array(list(result.values()))
        pseudo_values.append(full + (1 - fraction) / fraction * (full - deleted))
        ess_fractions.append(diagnostics["weight_ess_fraction"])
    pseudo_values = np.asarray(pseudo_values)
    centered = pseudo_values - fractions @ pseudo_values
    variance = np.einsum("n,ni,ni->i", fractions, centered, centered) / (len(sizes) - 1)
    return dict(zip(point, np.sqrt(variance))), min(ess_fractions)


def summarize_path(data, rows, h, blocks, path, volume):
    energy_names, field_name = PATHS[path]
    energy_columns = [COLUMNS.index(name) for name in energy_names]
    field_column = COLUMNS.index(field_name)
    moment_names = ("V", "C", "W")
    if path == "disjoint" and data.shape[1] == len(COLUMNS):
        moment_names = (*moment_names, "V0", "C01")

    def estimate_path(sample):
        return estimate(sample, h, energy_columns, field_column, moment_names, volume)

    point, diagnostics = estimate_path(data)
    try:
        chain_error, min_ess = delete_group(data, rows, estimate_path, point)
    except ValueError as error:
        raise ValueError(f"chain jackknife: {error}") from error
    diagnostics["min_delete_chain_weight_ess_fraction"] = min_ess
    full_fraction = diagnostics["weight_ess_fraction"]
    supported = full_fraction >= 0.05 and len(data) * full_fraction >= 50
    if min_ess is not None:
        supported &= min_ess >= 0.05 and (len(data) - max(rows)) * min_ess >= 50
    diagnostics["finite_h_overlap_ok"] = bool(supported)

    critical = t.ppf(0.975, len(rows) - 1) if chain_error is not None else None
    estimates = {}
    for name, value in point.items():
        se = chain_error[name] if chain_error is not None else None
        finite_h = name in ("delta", "d_modified", "nonlinearity", "star_gain_per_site",
                            "delta_pooled_minus_physical") or (name.startswith("k") and name[-1:].isdigit())
        report_interval = se is not None and (supported or not finite_h)
        interval = [value - critical * se, value + critical * se] if report_interval else None
        estimates[name] = {"estimate": value, "se": se, "ci95": interval}

    if blocks > 1 and min(rows) >= blocks:
        sizes = []
        for count in rows:
            quotient, remainder = divmod(count, blocks)
            sizes.extend([quotient + 1] * remainder + [quotient] * (blocks - remainder))
        try:
            block_error, min_block_ess = delete_group(data, sizes, estimate_path, point)
        except ValueError as error:
            raise ValueError(f"block jackknife: {error}") from error
        diagnostics["block_jackknife"] = {
            "blocks_per_chain": blocks,
            "sweeps_per_block_range": [min(sizes), max(sizes)],
            "se": block_error,
            "min_delete_block_weight_ess_fraction": min_block_ess,
        }

    return {
        "energy_columns": energy_names,
        "field_column": field_name,
        "spin_moment_columns": moment_names,
        "estimates": estimates,
        "diagnostics": diagnostics,
    }


def magnetic_diagnostics(chains):
    """Zero-field diagnostics use a common geometry and the hard reference ensemble."""
    runs = list(chains.values())
    total = sum(len(run) for run in runs)
    sums = [run[:, 6:9].sum(axis=0) for run in runs]
    overall = np.sum(sums, axis=0)

    def properties(moments):
        v, c, w = moments
        return np.array([v, c / v, (3*c*c - w) / (2*c*c)])

    output = {}
    if overall[0] > 0 and overall[1] > 0:
        point = properties(overall / total)
        se = [None]*3
        if len(runs) > 1:
            fractions = np.asarray([len(run)/total for run in runs])
            omissions = [properties((overall - part) / (total - len(run)))
                         for part, run in zip(sums, runs)]
            pseudo = point + (1/fractions[:, None] - 1)*(point - np.asarray(omissions))
            se = np.sqrt(fractions @ (pseudo - fractions @ pseudo)**2 / (len(runs)-1))
        for name, value, error in zip(("variance_fk", "pair_over_variance", "current_meeting"), point, se):
            output[name] = {"estimate": value, "se": error}

    half = min(map(len, runs)) // 2
    if half > 1:
        pieces = [part for run in runs for part in (run[:half], run[-half:])]
        for name, col in (("energy_split_rhat", 0), ("variance_split_rhat", 6)):
            within = np.mean([part[:, col].var(ddof=1) for part in pieces])
            means = [part[:, col].mean() for part in pieces]
            if within > 0:
                output[name] = np.sqrt((half-1)/half + np.var(means, ddof=1)/within)

    data = np.concatenate(runs)
    energy = data[:, 0] - data[:, 0].mean()
    moments = data[:, 3:6]
    center, _ = deficit(moments.mean(axis=0))
    shifts = []
    for sign in (-1, 1):
        weights = np.exp(sign * 5e-9 * energy)
        shifted, _ = deficit(np.average(moments, axis=0, weights=weights))
        shifts.append(shifted - center)
    output["beta_plus_minus_5e-9_max_abs_shift"] = max(map(abs, shifts))
    return output


def summarize(case, chains, h, blocks, requested_paths):
    bc, lattice_size, window_size = case
    chain_ids = sorted(chains)
    rows = [len(chains[index]) for index in chain_ids]
    widths = {chain.shape[1] for chain in chains.values()}
    if len(widths) != 1:
        raise ValueError("all chains in a case must supply the same set of columns")
    columns = SCHEMA[widths.pop()]
    available = [path for path, (_, field) in PATHS.items() if field in columns]
    paths = requested_paths or available
    data = np.concatenate([chains[index] for index in chain_ids])
    results = {}
    for path in paths:
        if path not in available:
            raise ValueError(f"missing columns for the {path} path")
        try:
            results[path] = summarize_path(data, rows, h, blocks, path, lattice_size**3)
        except (ValueError, np.linalg.LinAlgError) as error:
            raise ValueError(f"{path} path: {error}") from error
        if path == "disjoint":
            results[path]["diagnostics"]["window_class_symmetry"] = window_size % 4 == 0
    return {
        "bc": bc,
        "L": lattice_size,
        "R": window_size,
        "chain_ids": chain_ids,
        "sweeps_per_chain": rows,
        "magnetic": magnetic_diagnostics(chains),
        "paths": results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_dir", type=Path, help="directory of {p,f}-L*-R*-c*.csv files")
    parser.add_argument("--h", type=float, default=DEFAULT_H, help="star coefficient")
    parser.add_argument("--blocks", type=int, default=4,
                        help="contiguous blocks per chain for a secondary error estimate (0 disables)")
    parser.add_argument("--path", action="append", choices=PATHS,
                        help="analyze only the selected path, can be repeated (default: all available)")
    args = parser.parse_args()
    if not args.input_dir.is_dir():
        parser.error(f"not a directory: {args.input_dir}")
    if not np.isfinite(args.h) or args.blocks < 0 or args.blocks == 1:
        parser.error("h must be finite and blocks must be zero or at least two")

    paths_by_case = {}
    for path in sorted(args.input_dir.glob("*.csv")):
        match = CHAIN_NAME.fullmatch(path.name)
        if match:
            bc, size, window, chain = match.groups()
            case = (bc, int(size), int(window))
            paths = paths_by_case.setdefault(case, {})
            chain = int(chain)
            if chain in paths:
                parser.error(f"duplicate chain id for {paths[chain]} and {path}")
            paths[chain] = path
    if not paths_by_case:
        parser.error("no matching chain files found")

    results = []
    for case, paths in sorted(paths_by_case.items()):
        try:
            chains = {index: read_chain(path) for index, path in paths.items()}
            results.append(summarize(case, chains, args.h, args.blocks, args.path))
        except (ValueError, OSError, np.linalg.LinAlgError) as error:
            bc, lattice_size, window_size = case
            parser.error(f"{bc}-L{lattice_size}-R{window_size}: {error}")
    output = {
        "h": args.h,
        "uncertainty": "weighted delete-one-chain jackknife with pointwise Student-t intervals",
        "block_diagnostic": "contiguous delete-block jackknife, treating the blocks as independent",
        "weight_ess": "Kish effective sample size before accounting for time autocorrelation",
        "cases": results,
    }
    print(json.dumps(output, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
