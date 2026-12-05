# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Estimate the free disjoint-star response using conditional FK products."""

import argparse
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.stats import t


ANALYSIS = runpy.run_path(str(Path(__file__).with_name("four-window-analysis.py")))
MOMENTS = ("Vfk", "Cfk", "Wfk", "V0fk", "C01fk")
SCORES = ("Et1", "Et2", "Qt")
COLUMNS = (
    *MOMENTS,
    *(f"{score}fk" for score in SCORES),
    *(score + moment for score in SCORES for moment in MOMENTS),
    *SCORES,
)
MAIN_SCORE_COLUMNS = [ANALYSIS["COLUMNS"].index(name) for name in SCORES]


def discover(input_dir):
    cases = {}
    for path in sorted(input_dir.glob("*.csv")):
        match = ANALYSIS["CHAIN_NAME"].fullmatch(path.name)
        if match and match[1] == "f":
            _, length, window, chain_id = match.groups()
            chains = cases.setdefault((int(length), int(window)), {})
            chain_id = int(chain_id)
            if chain_id in chains:
                raise ValueError(f"duplicate chain id in {chains[chain_id]} and {path}")
            chains[chain_id] = path
    return cases


def read_auxiliary(path):
    with path.open(encoding="utf-8-sig") as file:
        header = tuple(field.strip() for field in file.readline().strip().split(","))
        if len(header) != len(COLUMNS) or set(header) != set(COLUMNS):
            raise ValueError(f"{path}: expected auxiliary columns {COLUMNS}")
        data = np.loadtxt(file, delimiter=",", ndmin=2)
    if not data.size or data.shape[1] != len(COLUMNS) or not np.isfinite(data).all():
        raise ValueError(f"{path}: expected a nonempty table of finite auxiliary values")
    return data[:, [header.index(name) for name in COLUMNS]]


def match_main(chains, main_paths, allow_prefix):
    matched = {}
    main_lengths = {}
    for chain_id, auxiliary in chains.items():
        if chain_id not in main_paths:
            raise ValueError(f"missing main chain {chain_id}")
        main = ANALYSIS["read_chain"](main_paths[chain_id])
        if main.shape[1] != len(ANALYSIS["COLUMNS"]):
            raise ValueError(f"main chain {chain_id} lacks the 16-column production schema")
        main_lengths[chain_id] = len(main)
        if len(main) != len(auxiliary) and not allow_prefix:
            raise ValueError(f"chain {chain_id} has {len(main)} main and {len(auxiliary)} auxiliary sweeps")
        count = min(len(auxiliary), len(main))
        disagree = np.any(auxiliary[:count, -3:] != main[:count, MAIN_SCORE_COLUMNS], axis=1)
        if disagree.any():
            first = int(np.argmax(disagree)) + 1
            raise ValueError(f"chain {chain_id} has different realized scores at retained sweep {first}")
        matched[chain_id] = np.column_stack((auxiliary[:count], main[:count]))
    return matched, main_lengths


def conditional_cross_covariance(auxiliary):
    joint_start = len(MOMENTS) + len(SCORES)
    mean_moment = auxiliary[:, :3].mean(axis=0)
    mean_score = auxiliary[:, len(MOMENTS):joint_start].mean(axis=0)
    joint = auxiliary[:, joint_start:-len(SCORES)].reshape(-1, len(SCORES), len(MOMENTS))
    joint_means = joint.mean(axis=0)
    return mean_moment, joint_means[:, :3] - np.outer(mean_score, mean_moment)


def estimate_slope(data, h, volume, fixed_tangent=None):
    auxiliary = data[:, :len(COLUMNS)]
    realized = auxiliary[:, -3:]
    centered = realized - realized.mean(axis=0)
    energies, field = centered[:, :2], centered[:, 2]
    scale = energies.std(axis=0)
    if np.any(scale == 0):
        raise ValueError("Both realized energies must vary across retained sweeps")
    energies = energies / scale
    tangent = -np.linalg.solve(energies.T @ energies, energies.T @ field) / scale
    moments, cross_covariance = conditional_cross_covariance(auxiliary)
    d0, gradient = ANALYSIS["deficit"](moments)
    deficit_covariance = cross_covariance @ gradient
    slope = deficit_covariance[2] + tangent @ deficit_covariance[:2]
    if fixed_tangent is None:
        fixed_tangent = tangent
    fixed_slope = deficit_covariance[2] + fixed_tangent @ deficit_covariance[:2]

    values = {
        "d0_fk": d0,
        "slope": slope,
        "linear_delta": h * slope,
        "k1_slope": tangent[0],
        "k2_slope": tangent[1],
        "cov_d_Et1": deficit_covariance[0],
        "cov_d_Et2": deficit_covariance[1],
        "cov_d_Qt": deficit_covariance[2],
        "slope_at_fixed_tangent": fixed_slope,
        "slope_from_tangent_refit": slope - fixed_slope,
    }
    diagnostics = {"weight_ess_fraction": 1.0}
    if data.shape[1] > len(COLUMNS):
        main = data[:, len(COLUMNS):]
        spin, diagnostics = ANALYSIS["estimate"](
            main, h, MAIN_SCORE_COLUMNS[:2], MAIN_SCORE_COLUMNS[2],
            ("V", "C", "W", "V0", "C01"), volume,
        )
        delta_rb = values["linear_delta"] + spin["nonlinearity"]
        values.update(
            delta_rb=delta_rb,
            d_modified_rb=d0 + delta_rb,
            delta_spin=spin["delta"],
            slope_spin=spin["slope"],
            slope_fk_minus_spin=slope - spin["slope"],
            nonlinearity_spin=spin["nonlinearity"],
        )
    return values, diagnostics


def summarize(case, paths, main_paths, h, allow_prefix):
    length, window = case
    chains = {index: read_auxiliary(path) for index, path in sorted(paths.items())}
    auxiliary_lengths = [len(chain) for chain in chains.values()]
    matching = {"status": "not_requested"}
    if main_paths is not None:
        try:
            chains, main_lengths = match_main(chains, main_paths, allow_prefix)
        except (ValueError, OSError) as error:
            matching = {"status": "omitted", "reason": str(error)}
        else:
            main_lengths = list(main_lengths.values())
            status = "exact" if main_lengths == auxiliary_lengths else "matched_prefix"
            matching = {
                "status": status,
                "main_sweeps_per_chain": main_lengths,
                "auxiliary_sweeps_per_chain": auxiliary_lengths,
            }
    rows = [len(chain) for chain in chains.values()]
    data = np.concatenate(list(chains.values()))
    point, diagnostics = estimate_slope(data, h, length**3)
    fixed_tangent = np.array([point["k1_slope"], point["k2_slope"]])

    def refit(sample):
        return estimate_slope(sample, h, length**3, fixed_tangent)

    errors, min_ess = ANALYSIS["delete_group"](data, rows, refit, point)
    critical = t.ppf(.975, len(rows) - 1) if errors is not None else None
    estimates = {}
    for name, value in point.items():
        se = errors[name] if errors is not None else None
        ci = [value - critical * se, value + critical * se] if se is not None else None
        estimates[name] = {"estimate": value, "se": se, "ci95": ci}
    if "delta_rb" in point:
        matching["weight_ess_fraction"] = diagnostics["weight_ess_fraction"]
        matching["min_delete_chain_weight_ess_fraction"] = min_ess
        matching["window_class_symmetry"] = window % 4 == 0
    return {
        "bc": "f",
        "L": length,
        "R": window,
        "chain_ids": list(chains),
        "sweeps_per_chain": rows,
        "main_matching": matching,
        "estimates": estimates,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("aux_dir", type=Path, help="directory of auxiliary f-L*-R*-c*.csv files")
    parser.add_argument("--main-dir", type=Path, help="directory of corresponding production CSVs")
    parser.add_argument("--matched-prefix", action="store_true",
                        help="allow unequal lengths when every realized score in the shared prefix agrees")
    parser.add_argument("--h", type=float, default=ANALYSIS["DEFAULT_H"])
    args = parser.parse_args()
    if not np.isfinite(args.h):
        parser.error("h must be finite")
    if not args.aux_dir.is_dir() or (args.main_dir is not None and not args.main_dir.is_dir()):
        parser.error("each supplied input directory must exist")
    if args.matched_prefix and args.main_dir is None:
        parser.error("--matched-prefix requires --main-dir")
    try:
        cases = discover(args.aux_dir)
        main_cases = discover(args.main_dir) if args.main_dir is not None else None
    except ValueError as error:
        parser.error(str(error))
    if not cases:
        parser.error("no matching free-boundary auxiliary chains found")

    results = []
    for case, paths in sorted(cases.items()):
        main_paths = None if main_cases is None else main_cases.get(case, {})
        try:
            results.append(summarize(case, paths, main_paths, args.h, args.matched_prefix))
        except (ValueError, OSError, np.linalg.LinAlgError) as error:
            parser.error(f"f-L{case[0]}-R{case[1]}: {error}")
    print(json.dumps({
        "h": args.h,
        "uncertainty": "weighted delete-one-chain jackknife with pointwise Student-t intervals",
        "cases": results,
    }, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
