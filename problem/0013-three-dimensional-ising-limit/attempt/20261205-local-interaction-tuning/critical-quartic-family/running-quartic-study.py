# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Train and test the scale-dependent soft quartic against held-out hard chains."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from math import log
from pathlib import Path
import subprocess
from time import perf_counter

import numpy as np
from scipy.optimize import brentq
from scipy.stats import t


MOMENTS = ("Vfk", "Cfk", "Wfk")
PILOT_COLUMNS = ("S2", "S4", "Vfk", "Cfk")
RETRY_COLUMNS = ("S2", "Vfk", "Cfk")
TOLERANCE = 0.015
PILOT_ESS_FRACTION = 0.35
PILOT_SCHEDULE = {4: (320, 320), 8: (270, 320), 16: (220, 250)}
RETRY_PILOT_SCHEDULE = {4: (430, 1050), 8: (350, 720), 16: (280, 475)}
VALIDATION_SCHEDULE = {4: (6, 600, 1500), 8: (6, 450, 1200), 16: (4, 350, 650)}
INITIAL_R4 = (-2.05, -1.25, -1.36, -1.41, -1.32, -1.30)


def read_columns(path, names):
    with path.open(encoding="utf-8") as file:
        header = file.readline().strip().split(",")
        data = np.loadtxt(file, delimiter=",", usecols=[header.index(name) for name in names], ndmin=2)
    if not len(data) or not np.isfinite(data).all():
        raise ValueError(f"Expected finite nonempty data at {path}")
    return data


def write_json(path, value):
    temporary = path.with_suffix(".part")
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    temporary.replace(path)


def hard_paths(folder, r, ids):
    return [folder / f"f-L{6 * r}-R{r}-c{index}.csv" for index in ids]


def run_chain(binary, path, r, strength, mass, burn, samples, seed):
    command = [str(binary), str(6 * r), str(r), str(strength), str(mass), str(burn), str(samples), str(seed)]
    metadata = {
        "filename": path.name,
        "lambda": strength,
        "a": mass,
        "burn": burn,
        "sweeps": samples,
        "seed": seed,
    }
    manifest = path.with_suffix(".json")
    if path.exists():
        if manifest.exists():
            stored = json.loads(manifest.read_text())
            if any(stored[key] != value for key, value in metadata.items()):
                raise ValueError(f"Recorded chain parameters disagree for {path}")
            return stored
        # The initial R=4 bracket was produced before this driver was launched.
        if r != 4 or path.name not in {f"pilot-R4-i{i}-c0.csv" for i in range(len(INITIAL_R4))}:
            raise ValueError(f"Chain parameters are missing for {path}")
        if len(read_columns(path, PILOT_COLUMNS)) != samples:
            raise ValueError(f"Incomplete initial pilot {path}")
        seconds = None
    else:
        partial = path.with_suffix(".part")
        start = perf_counter()
        with partial.open("w") as output:
            subprocess.run(command, stdout=output, check=True)
        seconds = perf_counter() - start
        partial.replace(path)
    record = {**metadata, "seconds": seconds}
    write_json(manifest, record)
    return record


def pilot_weight(data, shift):
    log_weight = -0.5 * shift * (data[:, 0] - data[:, 0].mean())
    weight = np.exp(log_weight - log_weight.max())
    weight /= weight.sum()
    return weight


def pilot_observation(data, shift):
    weight = pilot_weight(data, shift)
    second = data[:, 0]
    variance, pair = data[:, -2:].T
    mean_v = weight @ variance
    ratio = (weight @ pair) / mean_v
    influence = pair - ratio * variance
    covariance_s2 = weight @ ((second - weight @ second) * influence)
    mass_lambda_derivative = None
    if data.shape[1] == len(PILOT_COLUMNS) and covariance_s2 > 0:
        fourth = data[:, 1]
        covariance_s4 = weight @ ((fourth - weight @ fourth) * influence)
        mass_lambda_derivative = -2 * covariance_s4 / covariance_s2
    return {
        "ratio": ratio,
        "ess_fraction": min(1.0, 1 / (len(weight) * (weight @ weight))),
        "d_ratio_d_a": -0.5 * covariance_s2 / mean_v,
        "d_a_d_lambda": mass_lambda_derivative,
    }


def local_root(data, mass, target):
    scale = data[:, 0].std()
    if scale <= 0:
        return None

    def boundary(direction):
        far = direction * min(0.15, 8 / scale)
        overlap = lambda shift: pilot_observation(data, shift)["ess_fraction"] - PILOT_ESS_FRACTION
        if overlap(far) >= 0:
            return far
        return brentq(overlap, min(0.0, far), max(0.0, far))

    low, high = boundary(-1), boundary(1)
    difference = lambda shift: pilot_observation(data, shift)["ratio"] - target
    if difference(low) >= 0 >= difference(high):
        shift = brentq(difference, low, high)
        observation = pilot_observation(data, shift)
        if observation["d_ratio_d_a"] < 0:
            return {"a": mass + shift, **observation, "bracket": [mass + low, mass + high]}
    return None


def next_mass(pilots, target, width):
    upper_ratio = [item for item in pilots if item["unweighted"]["ratio"] >= target]
    lower_ratio = [item for item in pilots if item["unweighted"]["ratio"] < target]
    brackets = [
        (left, right) for left in upper_ratio for right in lower_ratio if left["a"] < right["a"]
    ]
    if brackets:
        left, right = min(brackets, key=lambda pair: pair[1]["a"] - pair[0]["a"])

        def logit(value):
            bounded = np.clip(value, 1e-5, 1 - 1e-5)
            return log(bounded / (1 - bounded))

        first = logit(left["unweighted"]["ratio"])
        second = logit(right["unweighted"]["ratio"])
        fraction = np.clip((logit(target) - first) / (second - first), 0.15, 0.85)
        return left["a"] + fraction * (right["a"] - left["a"])
    if not upper_ratio:
        anchor = min(lower_ratio, key=lambda item: item["a"])
        return anchor["a"] - width
    if not lower_ratio:
        anchor = max(upper_ratio, key=lambda item: item["a"])
        return anchor["a"] + width
    closest = min(pilots, key=lambda item: abs(item["unweighted"]["ratio"] - target))
    direction = 1 if closest["unweighted"]["ratio"] > target else -1
    return closest["a"] + direction * width / 3


def train_mass(options, pool, r, strength, target, previous):
    burn, sweeps = PILOT_SCHEDULE[r]
    width = {4: 0.05, 8: 0.035, 16: 0.020}[r]
    if r == 4:
        initial = INITIAL_R4
    else:
        derivative = previous["mass_fit"]["d_a_d_lambda"]
        if derivative is None or not -15 < derivative < -2:
            derivative = -7.5
        warm_start = previous["a"] + derivative * (strength - previous["lambda"])
        initial = (warm_start - width, warm_start + width)
        if r == 16:
            initial = (*initial, warm_start, *options.pilot_a16)
    trajectory = []
    log_path = options.output / f"tuning-R{r}.json"

    def trial(mass, chains=1):
        index = len(trajectory)
        jobs = []
        for chain in range(chains):
            path = options.output / f"pilot-R{r}-i{index}-c{chain}.csv"
            seed = 91000000 + 1000 * r + 11 * index + chain
            jobs.append(pool.submit(run_chain, options.binary, path, r, strength, mass, burn, sweeps, seed))
        records = [job.result() for job in jobs]
        data = np.concatenate([read_columns(options.output / record["filename"], PILOT_COLUMNS) for record in records])
        item = {
            "a": mass,
            "chains": records,
            "unweighted": pilot_observation(data, 0.0),
            "local_crossing": local_root(data, mass, target),
        }
        trajectory.append(item)
        write_json(log_path, {"r": r, "lambda": strength, "target": target, "trajectory": trajectory})
        print(f"R{r} pilot {index} a={mass:.8f} C/V={item['unweighted']['ratio']:.5f}",
              f"local root={item['local_crossing']}", flush=True)
        return item

    for mass in initial:
        trial(mass)
    for _ in range(12):
        candidates = [item for item in trajectory
                      if item["local_crossing"] is not None and not item.get("candidate_rejected")]
        if candidates:
            source = max(candidates, key=lambda item: item["local_crossing"]["ess_fraction"])
            fit = source["local_crossing"]
            confirmation = trial(fit["a"], chains=2)
            if confirmation["local_crossing"] is not None:
                chosen = confirmation["local_crossing"]
                break
            if abs(confirmation["unweighted"]["ratio"] - target) <= TOLERANCE / 3:
                chosen = {"a": confirmation["a"], **confirmation["unweighted"], "bracket": fit["bracket"]}
                break
            # A direct confirmation outside the overlap-supported crossing overrides that crossing.
            source["candidate_rejected"] = True
        trial(next_mass(trajectory, target, width))
    else:
        write_json(log_path, {"r": r, "lambda": strength, "target": target,
                              "status": "no_confirmed_mass", "trajectory": trajectory})
        raise ValueError(f"R={r}: no confirmed overlap-supported mass crossing")
    write_json(log_path, {"r": r, "lambda": strength, "target": target,
                          "status": "frozen", "mass_fit": chosen, "trajectory": trajectory})
    return chosen


def retry_mass(options, pool, r, strength, target, old_mass, first):
    """Recycle only the first soft two-point rows and leave the hard target fixed."""
    burn, sweeps = RETRY_PILOT_SCHEDULE[r]
    width = {4: 0.012, 8: 0.005, 16: 0.002}[r]
    paths = [options.output / record["filename"] for record in first["modified_chains"]]
    old_data = np.concatenate([read_columns(path, RETRY_COLUMNS) for path in paths])
    old_observation = pilot_observation(old_data, 0.0)
    old_crossing = local_root(old_data, old_mass, target)
    trajectory = [{
        "a": old_mass,
        "former_validation_chains": [path.name for path in paths],
        "unweighted": old_observation,
        "local_crossing": old_crossing,
    }]
    audit = {"r": r, "lambda": strength, "target": target, "trajectory": trajectory}
    audit_file = options.output / f"tuning-retry-R{r}.json"
    slope = old_observation["d_ratio_d_a"]
    gap = old_observation["ratio"] - target
    guess = old_mass + np.clip(gap / max(-slope, 0.1), -width, width)
    if old_crossing is not None:
        guess = old_crossing["a"]
    for index in range(5):
        jobs = [
            pool.submit(run_chain, options.binary,
                        options.output / f"pilot-retry-R{r}-i{index}-c{chain}.csv",
                        r, strength, guess, burn, sweeps, 94000000 + 1000 * r + 11 * index + chain)
            for chain in range(3)
        ]
        records = [job.result() for job in jobs]
        data = np.concatenate([read_columns(options.output / record["filename"], RETRY_COLUMNS)
                               for record in records])
        observed = pilot_observation(data, 0.0)
        crossing = local_root(data, guess, target)
        trajectory.append({"a": guess, "chains": records, "unweighted": observed, "local_crossing": crossing})
        write_json(audit_file, audit)
        print(f"R{r} retry pilot {index} a={guess:.8f} C/V={observed['ratio']:.5f}"
              f" local root={crossing}", flush=True)
        if crossing is not None:
            audit.update(status="frozen", mass_fit=crossing)
            write_json(audit_file, audit)
            return crossing
        if abs(observed["ratio"] - target) <= TOLERANCE / 3:
            fit = {"a": guess, **observed, "bracket": None}
            audit.update(status="frozen_within_pilot_resolution", mass_fit=fit)
            write_json(audit_file, audit)
            return fit
        guess = next_mass(trajectory, target, width)
    audit["status"] = "no_supported_retry_mass"
    write_json(audit_file, audit)
    raise ValueError(f"R={r}: no supported retry mass")


def observables(moment):
    if len(moment) == 2:
        variance, pair = moment
        return np.array([pair / variance, variance])
    variance, pair, fourth = moment
    deficit = 3 * pair**2 - fourth
    return np.array([pair / variance, deficit / variance**2, deficit, variance])


def chain_jackknife(chains):
    count = len(chains)
    sums = np.asarray([chain.sum(axis=0) for chain in chains])
    rows = np.asarray([len(chain) for chain in chains])
    total = sums.sum(axis=0)
    total_rows = rows.sum()
    point = observables(total / total_rows)
    omitted = np.asarray([
        observables((total - chain_sum) / (total_rows - chain_rows))
        for chain_sum, chain_rows in zip(sums, rows)
    ])
    se = np.sqrt((count - 1) / count * np.sum((omitted - omitted.mean(axis=0))**2, axis=0))
    return point, se


def intervals(point, se, degrees):
    critical = t.ppf(.975, degrees)
    names = ("C_over_V", "V") if len(point) == 2 else ("C_over_V", "d", "D", "V")
    return {
        name: {"estimate": value, "se": error, "ci95": [value - margin, value + margin]}
        for name, value, error, margin in zip(names, point, se, critical * se)
    }


def validate(options, pool, r, strength, mass, phase="validation"):
    count, burn, sweeps = VALIDATION_SCHEDULE[r]
    feedback_only = phase == "validation" and r == 16
    if r == 16:
        sweeps = options.r16_feedback_sweeps if feedback_only else options.r16_sweeps
    if phase != "validation" and (phase == "validation-final" or r != 4):
        count = options.final_chains
    seed_base = {"validation": 92000000, "validation-retry": 93000000,
                 "validation-final": 95000000}[phase]
    print(f"R{r} {phase} frozen at lambda={strength:.10f}, a={mass:.10f};"
          f" fresh {count} chains, {burn} burn, {sweeps} sweeps", flush=True)
    jobs = [
        pool.submit(run_chain, options.binary, options.output / f"{phase}-R{r}-c{chain}.csv",
                    r, strength, mass, burn, sweeps, seed_base + 1000 * r + chain)
        for chain in range(count)
    ]
    records = [job.result() for job in jobs]
    names = MOMENTS[:2] if feedback_only else MOMENTS
    modified = [read_columns(options.output / record["filename"], names) for record in records]
    held_out_paths = hard_paths(options.hard_dir, r, range(4, 8))
    soft_point, soft_se = chain_jackknife(modified)
    reported = {
        "modified_chains": records,
        "modified": intervals(soft_point, soft_se, len(modified) - 1),
    }
    if phase != "validation":
        reported["hard_reference"] = "use a new hard sample for joint final inference; original c4-7 entered the trigger"
        return reported
    held_out = [read_columns(path, names) for path in held_out_paths]
    hard_point, hard_se = chain_jackknife(held_out)
    soft_var, hard_var = soft_se**2, hard_se**2
    combined_var = soft_var + hard_var
    denominator = soft_var**2 / (len(modified) - 1) + hard_var**2 / (len(held_out) - 1)
    degrees = np.divide(combined_var**2, denominator, out=np.full_like(combined_var, np.inf),
                        where=denominator > 0)
    comparison = intervals(soft_point - hard_point, np.sqrt(combined_var), degrees)
    ratio = comparison["C_over_V"]
    return {
        **reported,
        "hard_holdout_chains": [str(path) for path in held_out_paths],
        "hard_holdout_sweeps_per_chain": [len(chain) for chain in held_out],
        "feedback_only": feedback_only,
        "hard_holdout": intervals(hard_point, hard_se, len(held_out) - 1),
        "modified_minus_hard": comparison,
        "point_within_tolerance": bool(abs(ratio["estimate"]) <= TOLERANCE),
        "ci95_within_tolerance": bool(-TOLERANCE <= ratio["ci95"][0] <= ratio["ci95"][1] <= TOLERANCE),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hard_dir", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--binary", type=Path, default=Path("/tmp/running-quartic-mc"))
    parser.add_argument("--scales", type=int, nargs="+", choices=(4, 8, 16), default=(4, 8, 16))
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--final-chains", type=int, default=4)
    parser.add_argument("--r16-feedback-sweeps", type=int, default=550)
    parser.add_argument("--r16-sweeps", type=int, default=650)
    parser.add_argument("--pilot-a16", type=float, nargs="*", default=(),
                        help="additional R16 pilot masses to evaluate before choosing a local crossing")
    parser.add_argument("--first-pass-only", action="store_true")
    parser.add_argument("--summary", type=Path, help="write the aggregate JSON here")
    options = parser.parse_args()
    if options.workers < 1 or options.final_chains < 2 or min(options.r16_feedback_sweeps, options.r16_sweeps) < 1:
        parser.error("require at least one worker, at least two final chains, and positive sweeps")
    if not all(np.isfinite(options.pilot_a16)):
        parser.error("additional R16 pilot masses must be finite")
    options.binary = options.binary.resolve()
    options.output.mkdir(parents=True, exist_ok=True)
    scales = sorted(set(options.scales))
    train = {}
    for r in sorted(set([4, *scales])):
        paths = hard_paths(options.hard_dir, r, range(4))
        rows = [read_columns(path, MOMENTS[:2]) for path in paths]
        variance, pair = np.concatenate(rows).mean(axis=0)
        train[r] = {"J": r**3 * variance**2, "hard_training_C_over_V": pair / variance,
                    "hard_training_files": [str(path) for path in paths],
                    "hard_training_sweeps": [len(row) for row in rows]}
    output = {
        "target_tolerance": TOLERANCE,
        "pilot_minimum_weight_ess_fraction": PILOT_ESS_FRACTION,
        "calibration": "J_R=R^3 V_hard_train^2; lambda_R=.25 (J_4/J_R)(1+log(R/4)); match C/V using pilot FK only",
        "validation_uncertainty": "independent delete-one-chain jackknives and Welch-Satterthwaite t intervals for differences",
        "cases": [],
    }
    file = options.summary or options.output / "study.json"
    previous = None
    if 4 not in scales:
        for r in (8, 4):
            if r >= scales[0]:
                continue
            old = options.output / f"tuning-R{r}.json"
            if old.exists():
                stored = json.loads(old.read_text())
                if stored.get("status") == "frozen":
                    previous = {"a": stored["mass_fit"]["a"], "lambda": stored["lambda"],
                                "mass_fit": stored["mass_fit"]}
                    break
        if previous is None:
            parser.error("start with R=4 to generate the warm-start mass")
    with ThreadPoolExecutor(max_workers=options.workers) as pool:
        for r in scales:
            reference = train[r]
            strength = .25 * train[4]["J"] / reference["J"] * (1 + log(r / 4))
            case = {"R": r, "L": 6 * r, "lambda": strength, "R_lambda": r * strength, **reference}
            output["cases"].append(case)
            write_json(file, output)
            try:
                fit = train_mass(options, pool, r, strength, reference["hard_training_C_over_V"], previous)
            except ValueError as error:
                case.update(status="training_failed", reason=str(error))
                write_json(file, output)
                print(error, flush=True)
                if previous is None:
                    break
                continue
            case.update(a=fit["a"], mass_fit=fit, status="frozen")
            write_json(file, output)
            case.update(validation=validate(options, pool, r, strength, fit["a"]), status="validated")
            first = case["validation"]
            target = reference["hard_training_C_over_V"]
            case["first_pass_feedback"] = {
                "modified_minus_hard_training": first["modified"]["C_over_V"]["estimate"] - target,
                "hard_c4_7_minus_hard_training": first["hard_holdout"]["C_over_V"]["estimate"] - target,
                "triggered": not first["point_within_tolerance"],
            }
            write_json(file, output)
            print(f"R{r} validation {first['modified_minus_hard']}", flush=True)
            if case["first_pass_feedback"]["triggered"] and not options.first_pass_only:
                try:
                    retry_fit = retry_mass(options, pool, r, strength, target, fit["a"], first)
                except ValueError as error:
                    case["retry"] = {"status": "training_failed", "reason": str(error)}
                else:
                    case["retry"] = {"a": retry_fit["a"], "lambda": strength, "mass_fit": retry_fit,
                                     "status": "frozen", "recycled_first_pass_two_point_data": True}
                    write_json(file, output)
                    retry_result = validate(options, pool, r, strength, retry_fit["a"], "validation-retry")
                    case["retry"].update(status="validated", validation=retry_result)
                    case["final"] = {"a": retry_fit["a"], "lambda": strength, "source": "retry",
                                     "modified_chains": retry_result["modified_chains"]}
                    print(f"R{r} independent modified retry estimates {retry_result['modified']}", flush=True)
                write_json(file, output)
            elif not options.first_pass_only:
                final_result = validate(options, pool, r, strength, fit["a"], "validation-final")
                case["final"] = {"a": fit["a"], "lambda": strength, "source": "first_mass", **final_result}
                write_json(file, output)
                print(f"R{r} independent modified final estimates {final_result['modified']}", flush=True)
            previous = case


if __name__ == "__main__":
    main()
