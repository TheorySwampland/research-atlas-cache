# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Scale-by-scale path to a fixed native-variance-matched hierarchical endpoint."""

import argparse
import importlib.util
import json
from math import fsum, hypot, sqrt
from pathlib import Path
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from block_reference import exact_reference


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output" / "raw" / "anchored"
REPORT = HERE.parent / "output" / "anchored-result.json"
QUARTIC = 0.15


def read(path):
    return json.loads(path.read_text())


def load_sampler():
    spec = importlib.util.spec_from_file_location("anchored_sampler", HERE / "path-run.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    module.FORMAT = "magnetic-variance-anchored-path/1"
    module.OUTPUT = OUTPUT
    module.BINARY = OUTPUT / "path-sampler"
    if not module.BINARY.exists() or module.BINARY.stat().st_mtime < (HERE / "path-sampler.cpp").stat().st_mtime:
        module.compile_sampler()
    return module


def frozen_levels(side):
    pilot = read(HERE.parent / "output" / "block-reference.json")
    size = next(row for row in pilot["size"] if row["L"] == side)
    design = next(row for row in size["design"] if row["u"] == QUARTIC)
    return [{key: level[key] for key in ("j", "d", "a", "u")} for level in design["levels"]]


def split_panels(panels):
    return [(a, b) for lo, hi in panels for a, b in ((lo, (lo + hi) / 2), ((lo + hi) / 2, hi))]


def variance_plan(sampler, executor, side, stage, levels):
    cache = sampler.destination(side, f"plan-{stage}")
    if cache.exists():
        saved = read(cache)
        if saved["levels"] != levels[:stage] or saved["format"] != sampler.FORMAT:
            raise ValueError(f"frozen endpoint changed for {cache}")
        return saved

    draws = sampler.Draws(4, 384, 768)
    t = (0., .25, .5, .75, 1.)
    variance = []
    d2 = levels[stage - 1]["d"] ** 2
    for i, value in enumerate(t):
        mean, se, _ = sampler.training_trial(executor, side, stage, value, levels[:stage],
                                             f"plan-{stage}-{i}", draws)
        variance.append({"t": value, "relative_second_moment": mean / d2, "se": se / d2})
    values = [row["relative_second_moment"] for row in variance]
    curvature = [abs(values[i] - 2 * values[i + 1] + values[i + 2]) for i in (0, 2)]
    left = curvature[0] >= curvature[1]
    coarse = [(0., .5), (.5, 1.)]
    adapted = [(0., .25), (.25, .5), (.5, 1.)] if left else [(0., .5), (.5, .75), (.75, 1.)]
    plan = {"format": sampler.FORMAT, "levels": levels[:stage], "draws": vars(draws),
            "scaled_training_variance": variance, "half_curvature": curvature,
            "panels": {"coarse": coarse, "adapted": adapted, "doubled": split_panels(adapted)}}
    sampler.write_json(cache, plan)
    print(f"L{side} j{stage} froze {'left' if left else 'right'} half subdivision, "
          f"scaled variance curvature {curvature}", flush=True)
    return plan


def nodes(panel):
    lo, hi = panel
    return tuple(lo + (hi - lo) * k / 4 for k in (1, 2, 3))


def _basis_integral(x):
    return np.array([x**3 / 6 - x**2 / 4, x - x**3 / 3, x**3 / 6 + x**2 / 4])


def quadrature_weights(panels, derivatives, grid):
    """Local quadratics use internal abscissae x=-1,0,1 on the panel x∈[-2,2]."""
    signed = np.zeros(len(grid))
    positive = np.zeros(len(grid))
    for panel in panels:
        indices = np.array([grid.index(t) for t in nodes(panel)])
        left, middle, right = derivatives[indices]
        polynomial = [middle, (right - left) / 2, (right + left) / 2 - middle]
        scale = (panel[1] - panel[0]) / 4
        signed[indices] += scale * (_basis_integral(2) - _basis_integral(-2))
        roots = np.polynomial.polynomial.polyroots(polynomial)
        divisions = [-2, *sorted(float(x.real) for x in roots if abs(x.imag) < 1e-10 and abs(x.real) < 2), 2]
        for start, end in zip(divisions, divisions[1:]):
            if np.polynomial.polynomial.polyval((start + end) / 2, polynomial) > 0:
                positive[indices] += scale * (_basis_integral(end) - _basis_integral(start))
    return {"signed": signed, "positive_variation": positive,
            "positive_stage_net": signed if signed @ derivatives > 0 else np.zeros_like(signed)}


def summarize_grid(sampler, plan, observations):
    grid = sorted(observations)
    derivative = np.array([observations[t]["value"]["derivative"] for t in grid])
    error = np.array([observations[t]["se"]["derivative"] for t in grid])
    weights = {name: quadrature_weights(panels, derivative, grid) for name, panels in plan["panels"].items()}
    estimates = {name: {kind: sampler.linear_integral(derivative, error, coeff)
                        for kind, coeff in metrics.items()} for name, metrics in weights.items()}
    comparisons = {}
    for earlier, later in (("coarse", "adapted"), ("adapted", "doubled")):
        comparisons[f"{later}_minus_{earlier}"] = {
            kind: sampler.linear_integral(derivative, error, weights[later][kind] - weights[earlier][kind])
            for kind in weights[later]
        }
    compact = []
    for t in grid:
        record = observations[t]
        mix = record["aligned_minus_random"]["derivative"]
        compact.append({"t": t, "K_prime": record["value"]["derivative"],
                        "replica_se": record["se"]["derivative"],
                        "aligned_minus_random": mix["value"], "aligned_minus_random_se": mix["se"]})
    return estimates, comparisons, compact


def inherited_comparison(side, unit):
    source = HERE.parent / "output" / "raw" / "path" / f"path-L{side}-result.json"
    if not source.exists():
        return None
    result = read(source)
    if "budget" not in result:
        return None
    stages = []
    for row in result["transfer"]:
        signed = row["ti_simpson_refined"]
        variation = row["ti_positive_variation"]
        stages.append({"j": row["j"], "signed": signed["value"] / unit,
                       "positive_stage_net": max(0., signed["value"]) / unit,
                       "positive_variation": variation["value"] / unit,
                       "signed_replica_se": signed["se"] / unit,
                       "positive_variation_replica_se": variation["se"] / unit,
                       "nodes": len(row["ti_grid"])})
    exact = result["endpoint_exact_comparison"]["K"]["exact"] / unit
    totals = {kind: fsum(stage[kind] for stage in stages)
              for kind in ("signed", "positive_stage_net", "positive_variation")}
    return {"exact_endpoint_K": exact, "stage": stages, "cost": totals,
            "endpoint_minus_cost": {kind: exact - value for kind, value in totals.items()}}


def run_side(sampler, executor, side):
    levels = frozen_levels(side)
    exact = exact_reference(side, levels)
    depth = len(levels)
    tier = 0 if side <= 8 else (1 if side <= 16 else 2)
    holdout_draws = (sampler.Draws(8, 1024, 4096), sampler.Draws(8, 1024, 3072),
                     sampler.Draws(6, 640, 1280))[tier]
    ti_draws = (sampler.Draws(6, 768, 2304), sampler.Draws(6, 768, 1664),
                sampler.Draws(4, 512, 1024))[tier]
    native = sampler.record_sample(executor, side, 1, 0., levels, "holdout-0", holdout_draws, 1)
    v0 = native["value"]["V"]
    v0_se = native["se"]["V"]
    unit = v0**2

    def native_units(value, replicas):
        normalized = value / unit
        denominator_se = 2 * abs(normalized) * v0_se / v0
        return {"value": normalized, "replica_se_with_fixed_V0": replicas / unit,
                "V0_replica_se_contribution": denominator_se,
                "combined_replica_se": hypot(replicas / unit, denominator_se)}

    endpoint = sampler.record_sample(executor, side, depth, 1., levels, f"holdout-{depth}", holdout_draws, 1)
    audit_endpoints = {
        name: {"exact": exact[key], "measured": endpoint["value"][name], "se": endpoint["se"][name]}
        for name, key in (("C", "w2"), ("F", "F"), ("K", "K"))
    }
    raw_native = np.array(read(sampler.destination(side, "holdout-0"))["bins"])
    native_est, native_se = sampler.jackknife(raw_native, lambda m: (3*m[depth]**2 - m[depth+1])/m[depth+2]**2)
    result = {"L": side, "beta": sampler.BETA, "shift": -side // 4, "levels": levels,
              "holdout_draws": vars(holdout_draws), "derivative_draws": vars(ti_draws),
              "V0": {"value": v0, "replica_se": v0_se},
              "exact_endpoint_K_over_V0_squared": native_units(exact["K"], 0.),
              "endpoint_simulation_audit": audit_endpoints,
              "direct_native_audit_K_over_V0_squared": {"value": float(native_est), "replica_se": float(native_se)},
              "stage": [], "status": "partial"}

    checkpoint = sampler.destination(side, "stage-report")
    if checkpoint.exists():
        previous = read(checkpoint)
        for field in ("levels", "holdout_draws", "derivative_draws", "V0"):
            if previous[field] != result[field]:
                raise ValueError(f"cached stage report differs in {field} at L{side}")
        result["stage"] = previous["stage"]
    completed = {row["j"] for row in result["stage"]}
    for stage in range(1, depth + 1):
        if stage in completed:
            continue
        plan = variance_plan(sampler, executor, side, stage, levels)
        grid = sorted({t for panels in plan["panels"].values() for panel in panels for t in nodes(panel)})
        observations = {
            t: sampler.record_sample(executor, side, stage, t, levels, f"ti-{stage}-{round(64*t):02d}", ti_draws, 2)
            for t in grid
        }
        estimates, differences, compact_grid = summarize_grid(sampler, plan, observations)
        normalized = {name: {kind: native_units(row["value"], row["se"]) for kind, row in estimates[name].items()}
                      for name in estimates}
        normalized_diffs = {name: {kind: native_units(row["value"], row["se"]) for kind, row in values.items()}
                            for name, values in differences.items()}
        result["stage"].append({"j": stage, "edges_removed": (6 if stage == depth else 3) * (side**3 >> stage),
                                "scaled_training_variance": plan["scaled_training_variance"],
                                "half_curvature": plan["half_curvature"], "panels": plan["panels"],
                                "derivative_grid": compact_grid, "cost_over_V0_squared": normalized,
                                "resolution_difference_over_V0_squared": normalized_diffs})
        result["stage"].sort(key=lambda row: row["j"])
        sampler.write_json(checkpoint, result)
        print(f"L{side} j{stage} doubled normalized transfer "
              f"{ {kind: row['value'] for kind, row in normalized['doubled'].items()} }", flush=True)

    result["status"] = "complete"
    result["budget"] = {}
    for resolution in ("coarse", "adapted", "doubled"):
        costs = [stage["cost_over_V0_squared"][resolution] for stage in result["stage"]]
        result["budget"][resolution] = {}
        for kind in costs[0]:
            value = fsum(row[kind]["value"] for row in costs) * unit
            se = sqrt(fsum(row[kind]["replica_se_with_fixed_V0"]**2 for row in costs)) * unit
            result["budget"][resolution][kind] = {
                "cost": native_units(value, se), "endpoint_minus_cost": native_units(exact["K"] - value, se),
            }
    result["budget_resolution_difference"] = {}
    for comparison in ("adapted_minus_coarse", "doubled_minus_adapted"):
        shifts = [stage["resolution_difference_over_V0_squared"][comparison] for stage in result["stage"]]
        result["budget_resolution_difference"][comparison] = {
            kind: native_units(fsum(row[kind]["value"] for row in shifts) * unit,
                               sqrt(fsum(row[kind]["replica_se_with_fixed_V0"]**2 for row in shifts)) * unit)
            for kind in shifts[0]
        }
    result["inherited_path_comparison_over_same_V0_squared"] = inherited_comparison(side, unit)
    for row in result["stage"]:
        grid = row.pop("derivative_grid")
        row["heldout_derivative_nodes"] = len(grid)
        row["min_heldout_K_prime"] = min(grid, key=lambda node: node["K_prime"])
        row["max_heldout_K_prime"] = max(grid, key=lambda node: node["K_prime"])
    return result


def verify_quadrature():
    panels = [(0., .25), (.25, .5), (.5, 1.)]
    grid = sorted(t for panel in panels for t in nodes(panel))
    linear = np.array(grid) - .3
    weights = quadrature_weights(panels, linear, grid)
    np.testing.assert_allclose([weights["signed"] @ linear, weights["positive_variation"] @ linear],
                               [.2, .7**2 / 2], atol=2e-16)
    curved = (np.array(grid) - .3) * (np.array(grid) - .6)
    weights = quadrature_weights(panels, curved, grid)
    primitive = lambda t: t**3/3 - .45*t*t + .18*t
    np.testing.assert_allclose([weights["signed"] @ curved, weights["positive_variation"] @ curved],
                               [primitive(1), primitive(.3) + primitive(1) - primitive(.6)], atol=2e-16)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, nargs="+", choices=(8, 16, 32), default=(8, 16))
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    options = parser.parse_args()
    verify_quadrature()
    sampler = load_sampler()
    report = read(REPORT) if REPORT.exists() else {
        "format": sampler.FORMAT,
        "endpoint": "u=0.15 fixed by block-reference.json; d and a calibrated from native training block second moments only",
        "knot_adaptation": "split the half with larger absolute second difference of inherited scaled parent second moments",
        "quadrature": "strictly interior open quadratic panels; test two equal panels, the adapted three, and all six halved panels",
        "loss": {"signed": "sum of stage integrals of K prime",
                 "positive_stage_net": "sum over stages of max(0, signed stage integral)",
                 "positive_variation": "sum of stage integrals of max(0, K prime)"},
        "errors": "independent replica jackknife at each node, propagated with quadratic weights and local fixed-sign gradients; paired differences share nodes; resolution shifts are diagnostics",
        "size": [],
    }
    with ThreadPoolExecutor(max_workers=options.workers) as executor:
        for side in sorted(set(options.side)):
            result = run_side(sampler, executor, side)
            report["size"] = sorted([row for row in report["size"] if row["L"] != side] + [result],
                                    key=lambda row: row["L"])
            sampler.write_json(REPORT, report)


if __name__ == "__main__":
    main()
