# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from hashlib import sha256
import json
from math import sqrt
from pathlib import Path
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output" / "raw" / "path"
BINARY = OUTPUT / "path-sampler"
BETA = 0.221654626
FORMAT = "magnetic-dyadic-path/1"
U = 0.10


@dataclass(frozen=True)
class Draws:
    replicas: int
    burn: int
    kept: int
    bins: int = 8


def scale(side):
    if side <= 8:
        return Draws(6, 1024, 4096), Draws(10, 2048, 8192), Draws(8, 1536, 4096)
    return Draws(4, 768, 2048), Draws(8, 1536, 4096), Draws(6, 768, 2048)


def destination(side, name):
    return OUTPUT / f"path-L{side}-{name}.json"


def write_json(path, data):
    pending = path.with_suffix(".pending")
    pending.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")
    pending.replace(path)


def compile_sampler():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    subprocess.run(["c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
                    str(HERE / "path-sampler.cpp"), "-o", str(BINARY)], check=True)


def run_replica(side, stage, t, levels, label, draws, mode, replica, beta=BETA):
    seed = int.from_bytes(sha256(f"{FORMAT}:{side}:{label}:{replica}".encode()).digest()[:8], "big")
    header = (side, beta, stage, t, seed, draws.burn, draws.kept // draws.bins,
              draws.bins, replica % 2, mode)
    spec = [" ".join(map(str, header))]
    for record in levels:
        spec.append(" ".join(str(record[key]) for key in ("d", "a", "u")))
    output = subprocess.run([str(BINARY)], input="\n".join(spec) + "\n",
                            capture_output=True, text=True, check=True).stdout
    values = np.array([[float(item) for item in line.split()] for line in output.splitlines()])
    if values.shape != (draws.bins, side.bit_length() - 1 + 6) or not np.isfinite(values).all():
        raise RuntimeError("invalid sampler output")
    return values


def sample(workers, side, stage, t, levels, label, draws, mode):
    if len(levels) != stage or draws.kept % draws.bins:
        raise ValueError("incomplete action or sample configuration")
    jobs = [workers.submit(run_replica, side, stage, t, levels, label, draws, mode, i)
            for i in range(draws.replicas)]
    return np.stack([job.result() for job in jobs])


def mean_error(data):
    return float(np.mean(data)), float(np.std(data, ddof=1) / sqrt(len(data)))


def training_trial(workers, side, stage, t, levels, label, draws):
    draws_array = sample(workers, side, stage, t, levels, label, draws, mode=0)
    bins = draws_array[:, :, stage - 1]
    center, se = mean_error(np.mean(bins, axis=1))
    return center, se, bins.tolist()


def fit_stage(workers, side, stage, levels, draws):
    placeholder = {"d": 1, "a": 0, "u": U}
    target, target_se, target_bins = training_trial(
        workers, side, stage, 0, levels + [placeholder], f"train-{stage}-before", draws)
    d = sqrt(target)
    history = []

    def evaluate(a):
        record = {"d": d, "a": a, "u": U}
        label = f"train-{stage}-trial-{len(history)}"
        center, se, bins = training_trial(workers, side, stage, 1, levels + [record], label, draws)
        trial = {"a": a, "variance": center, "se": se, "label": label, "bins": bins}
        history.append(trial)
        print(f"L{side} j{stage} a={a:.6f} variance={center:.5g} ± {se:.2g}, target={target:.5g}",
              flush=True)
        return trial

    if stage == side.bit_length() - 1 and side >= 8:
        from block_reference import calibrate_root_variance

        a = calibrate_root_variance(side, levels, d, U)
        check = evaluate(a)
        return {"j": stage, "d": d, "a": a, "u": U, "target_variance": target,
                "target_se": target_se, "fit": "exact scalar root variance",
                "achieved_training_variance": check["variance"],
                "achieved_training_se": check["se"], "train_target_bins": target_bins,
                "train_trials": history}

    a = 0.75
    trials = 0
    while trials < 15:
        candidate = evaluate(a)
        trials += 1
        distance = candidate["variance"] - target
        tolerance = max(0.004 * target, candidate["se"])
        if abs(distance) <= tolerance:
            break
        below = [row for row in history if row["variance"] < target]
        above = [row for row in history if row["variance"] > target]
        if below and above:
            lo = max(below, key=lambda row: row["a"])
            hi = min(above, key=lambda row: row["a"])
            if hi["a"] <= lo["a"]:
                break
            fraction = (target - lo["variance"]) / (hi["variance"] - lo["variance"])
            fraction = min(0.90, max(0.10, fraction))
            a = lo["a"] + fraction * (hi["a"] - lo["a"])
        else:
            a += 0.75 if distance < 0 else -0.75
    best = min(history, key=lambda row: abs(row["variance"] - target))
    if abs(best["variance"] - target) > max(0.012 * target, 2 * best["se"]):
        raise RuntimeError(f"L{side} j{stage} variance fit did not converge")
    return {"j": stage, "d": d, "a": best["a"], "u": U, "target_variance": target,
            "fit": "independent parent variance draws",
            "target_se": target_se, "achieved_training_variance": best["variance"],
            "achieved_training_se": best["se"], "train_target_bins": target_bins,
            "train_trials": history}


def train(workers, side):
    depth = side.bit_length() - 1
    draws, _, _ = scale(side)
    output = destination(side, "schedule")
    checkpoint = destination(side, "training")
    if output.exists():
        schedule = json.loads(output.read_text())
        return schedule
    if checkpoint.exists():
        schedule = json.loads(checkpoint.read_text())
    else:
        schedule = {"format": FORMAT, "L": side, "beta": BETA, "shift": -side // 4,
                    "training_draws": vars(draws), "levels": []}
    levels = schedule["levels"]
    if schedule["training_draws"] != vars(draws) or schedule["format"] != FORMAT:
        raise ValueError("training settings changed")
    for stage in range(len(levels) + 1, depth + 1):
        levels.append(fit_stage(workers, side, stage, levels, draws))
        write_json(checkpoint, schedule)
    write_json(output, schedule)
    return schedule


def observables(moments, depth):
    c, f, v, o, co, fo = moments[depth:]
    dc, df = co - c * o, fo - f * o
    return np.array([c, f, v, 3 * c**2 - f, 6 * c * dc - df, dc, df, *moments[:depth]])


def jackknife(array, transform):
    replica = np.mean(array, axis=1)
    full = np.mean(replica, axis=0)
    leave_one = (len(replica) * full - replica) / (len(replica) - 1)
    estimates = np.stack(list(map(transform, leave_one)))
    se = np.sqrt((len(replica) - 1) * np.mean((estimates - estimates.mean(axis=0))**2, axis=0))
    return transform(full), se


def linear_integral(values, errors, weights):
    return {"value": float(weights @ values), "se": float(sqrt((weights**2) @ errors**2))}


def interpolation_integrals(rows):
    values = np.array([row["value"]["derivative"] for row in rows])
    errors = np.array([row["se"]["derivative"] for row in rows])
    signed = np.zeros_like(values)
    positive = np.zeros_like(values)
    step = 1 / (len(values) - 1)

    def primitive(x):
        third = x**3 / 6
        square = x**2 / 4
        return np.array([third - square, x - 2 * third, third + square])

    for start in range(0, len(values) - 1, 2):
        panel = slice(start, start + 3)
        left, mid, right = values[panel]
        polynomial = (mid, (right - left) / 2, (left + right) / 2 - mid)
        roots = np.polynomial.polynomial.polyroots(polynomial)
        points = [-1, *sorted(float(x.real) for x in roots if abs(x.imag) < 1e-10 and abs(x.real) < 1), 1]
        signed[panel] += step * (primitive(1) - primitive(-1))
        for lo, hi in zip(points, points[1:]):
            if np.polynomial.polynomial.polyval((lo + hi) / 2, polynomial) > 0:
                positive[panel] += step * (primitive(hi) - primitive(lo))

    return {"signed": linear_integral(values, errors, signed),
            "positive": linear_integral(values, errors, positive)}


def record_sample(workers, side, stage, t, schedule, label, draws, mode):
    cache = destination(side, label)
    if cache.exists():
        saved = json.loads(cache.read_text())
        if (saved["draws"] != vars(draws) or saved["action"] != schedule[:stage] or saved["t"] != t
                or saved["format"] != FORMAT or saved["mode"] != mode):
            raise RuntimeError(f"settings mismatch in {cache}")
        array = np.array(saved["bins"])
    else:
        array = sample(workers, side, stage, t, schedule[:stage], label, draws, mode)
        write_json(cache, {"format": FORMAT, "stage": stage, "t": t, "mode": mode,
                           "label": label, "draws": vars(draws), "action": schedule[:stage],
                           "bins": array.tolist()})
    depth = side.bit_length() - 1
    keys = ["C", "F", "V", "K", "derivative", "dC_dt", "dF_dt",
            *(f"parent_variance_{j}" for j in range(1, depth + 1))]
    center, se = jackknife(array, lambda means: observables(means, depth))
    result = {"value": dict(zip(keys, center.tolist())), "se": dict(zip(keys, se.tolist()))}
    random_start, random_error = jackknife(array[::2], lambda means: observables(means, depth))
    aligned_start, aligned_error = jackknife(array[1::2], lambda means: observables(means, depth))
    mixing_indices = [3, *([4] if mode == 2 else [])]
    result["aligned_minus_random"] = {
        keys[index]: {"value": float(aligned_start[index] - random_start[index]),
                      "se": float(np.hypot(random_error[index], aligned_error[index]))}
        for index in mixing_indices
    }
    if mode != 2:
        for row in (result["value"], result["se"]):
            for key in ("derivative", "dC_dt", "dF_dt"):
                del row[key]
    d = f", K'={center[4]:.6g} ± {se[4]:.2g}" if mode == 2 else ""
    print(f"L{side} {label}: K={center[3]:.6g} ± {se[3]:.2g}{d}", flush=True)
    return result


def measurement(workers, side, schedule, refine, audit_stage):
    from block_reference import exact_reference

    depth = side.bit_length() - 1
    _, holdout_draws, ti_draws = scale(side)
    levels = schedule["levels"]
    native = record_sample(workers, side, 1, 0, levels, "holdout-0", holdout_draws, 1)
    observed = [native]
    for j in range(1, depth + 1):
        observed.append(record_sample(workers, side, j, 1, levels, f"holdout-{j}", holdout_draws, 1))
    v0, v0_se = native["value"]["V"], native["se"]["V"]

    def native_units(k, k_se):
        ratio = k / v0**2
        return {"value": ratio, "se": sqrt((k_se / v0**2)**2 + (2 * ratio * v0_se / v0)**2)}

    for i, row in enumerate(observed):
        k, k_se = row["value"]["K"], row["se"]["K"]
        if i == 0:
            raw = np.array(json.loads(destination(side, "holdout-0").read_text())["bins"])
            center, se = jackknife(
                raw, lambda m: (3 * m[depth]**2 - m[depth + 1]) / m[depth + 2]**2)
            row["K_over_V0_squared"] = {"value": float(center), "se": float(se)}
        else:
            row["K_over_V0_squared"] = native_units(k, k_se)

    transfers = []
    for j in range(1, depth + 1):
        before, after = observed[j - 1:j + 1]
        delta = after["value"]["K"] - before["value"]["K"]
        delta_se = sqrt(after["se"]["K"]**2 + before["se"]["K"]**2)
        rows = []
        intervals = 8 if refine else 4
        for k in range(intervals + 1):
            t = k / intervals
            label = f"ti-{j}-{int(4*t)}" if (4*t).is_integer() else f"ti-{j}-eighth-{k}"
            if j == audit_stage:
                row = record_sample(workers, side, j, t, levels, f"audit-{label}",
                                    Draws(12, 2048, 4096), 2)
            else:
                row = record_sample(workers, side, j, t, levels, label, ti_draws, 2)
            rows.append({"t": t, **row})
        quadratures = {str(n): interpolation_integrals(rows[::intervals // n])
                       for n in range(2, intervals + 1, 2) if intervals % n == 0}
        coarse = quadratures["2"]["signed"]
        refined = quadratures[str(intervals)]["signed"]
        positive = quadratures[str(intervals)]["positive"]
        variance = f"parent_variance_{j}"
        transfers.append({"j": j, "edges_removed": (6 if j == depth else 3) * (side**3 >> j),
                          "holdout_delta_K": {"value": delta, "se": delta_se},
                          "holdout_delta_K_over_V0_squared": native_units(delta, delta_se),
                          "before_parent_variance": before["value"][variance],
                          "before_parent_variance_se": before["se"][variance],
                          "after_parent_variance": after["value"][variance],
                          "after_parent_variance_se": after["se"][variance],
                          "ti_grid": rows, "ti_quadrature_by_intervals": quadratures,
                          "ti_simpson_coarse": coarse,
                          "ti_simpson_refined": refined,
                          "ti_simpson_refined_over_V0_squared": native_units(refined["value"], refined["se"]),
                          "ti_positive_variation": positive,
                          "ti_positive_variation_over_V0_squared": native_units(positive["value"], positive["se"]),
                          "ti_minus_holdout_delta_K": {
                              "value": refined["value"] - delta,
                              "se": sqrt(refined["se"]**2 + delta_se**2)}})
    exact = exact_reference(side, levels)
    exact = {"C": exact["w2"], "F": exact["F"], "K": exact["K"]}
    comparison = {}
    for key, expectation in exact.items():
        empirical = observed[-1]["value"][key]
        error = observed[-1]["se"][key]
        comparison[key] = {"exact": expectation, "empirical": empirical, "empirical_se": error,
                           "z": (empirical - expectation) / error}

    budget = {"exact_reference_K_over_V0_squared": native_units(exact["K"], 0)}
    for key, title in (("ti_simpson_refined", "signed"), ("ti_positive_variation", "positive_variation")):
        cost = sum(row[key]["value"] for row in transfers)
        se = sqrt(sum(row[key]["se"]**2 for row in transfers))
        budget[f"{title}_cost"] = {"value": cost, "se": se}
        budget[f"{title}_cost_over_V0_squared"] = native_units(cost, se)
        budget[f"exact_reference_minus_{title}_cost_over_V0_squared"] = native_units(exact["K"] - cost, se)
    label = f"audit-j{audit_stage}-result" if audit_stage else "result"
    write_json(destination(side, label), {"format": FORMAT, "L": side, "native_beta": BETA,
                                         "native_variance": {"value": v0, "se": v0_se},
                                         "holdout": observed, "transfer": transfers,
                                         "endpoint_exact_comparison": comparison, "budget": budget})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, choices=(4, 8, 16), nargs="+", default=[4, 8])
    parser.add_argument("--work", choices=("all", "train", "measure"), default="all")
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    parser.add_argument("--no-build", action="store_true")
    parser.add_argument("--refine", action="store_true", help="use nine equally spaced thermodynamic nodes")
    parser.add_argument("--audit-stage", type=int, help="repeat these thermodynamic draws with longer chains")
    args = parser.parse_args()
    if args.audit_stage and not 1 <= args.audit_stage < min(args.side).bit_length():
        parser.error("audit stage outside the selected hierarchy")
    if not args.no_build:
        compile_sampler()
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        schedules = {}
        for side in sorted(set(args.side)):
            if args.work != "measure":
                schedules[side] = train(workers, side)
            else:
                schedules[side] = json.loads(destination(side, "schedule").read_text())
        if args.work != "train":
            for side, schedule in schedules.items():
                measurement(workers, side, schedule, args.refine, args.audit_stage)


if __name__ == "__main__":
    main()
