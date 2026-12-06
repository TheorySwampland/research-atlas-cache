# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Train centered cluster-clock rates, then validate the frozen certificate."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import runpy
import struct
import subprocess
from time import perf_counter

import numpy as np
from scipy.optimize import brentq
from scipy.stats import t


R = 8
L = 6 * R
BETA = 0.221654626
CORE_SITES = (R // 2) ** 3
SHELL_BOUNDS = (0, 1, 2, 4, 8)
SHELL_SITES = np.diff([int(2 * radius) ** 3 for radius in SHELL_BOUNDS])
TARGET = 0.95
RECORD = struct.Struct("<diII")
PAIRS = tuple(combinations(range(4), 2))
SHELLS = len(SHELL_SITES)


@dataclass(frozen=True)
class Data:
    arm_weight: np.ndarray
    arm_occupation: np.ndarray
    bubble_weight: np.ndarray
    bubble_occupation: np.ndarray
    component_size: np.ndarray

    @property
    def sweeps(self):
        return len(self.arm_weight)


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    partial = path.with_name(path.name + ".part")
    partial.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    partial.replace(path)


def fixed_profile(paths):
    geometry = runpy.run_path(str(Path(__file__).with_name("core-study.py")))["Geometry"](R)
    means, metadata = [], []
    for path in paths:
        meta = json.loads(path.with_suffix(".json").read_text())
        strengths = [float(x) for x in meta["sampler_arguments"][3].split(",")]
        if meta["r"] != R or meta["stage"] != "pilot" or meta["model"] != "original" or any(
            strength != BETA for strength in strengths
        ):
            raise ValueError(f"Expected an independent native R8 pilot in {path}")
        count = meta["retained_sweeps"]
        metadata.append({"file": str(path), "sha256": sha256(path.read_bytes()).hexdigest(),
                         "sweeps": count, "seed": meta["seed"]})
        means.append(geometry.load(path).mean(axis=0))
    average = np.average(means, axis=0, weights=[meta["sweeps"] for meta in metadata])
    profile = average[len(geometry.g_count):-3][geometry.f_orbit].reshape(4, CORE_SITES)
    if np.any(profile <= 0):
        raise ValueError("The fixed window profiles must be strictly positive")
    return profile, metadata


def read_chain(path, sweeps, f):
    arm_weight = np.zeros(sweeps)
    arm_occupation = np.empty((sweeps, SHELLS), np.uint32)
    bubble_weight, bubble_occupation, component_size = [], [], []
    other_profiles = np.array([np.prod(np.delete(f, i, axis=0), axis=0) for i in range(4)])
    pair_profiles = np.array([f[i] * f[j] for i, j in PAIRS])
    raw = path.read_bytes()
    offset = 0
    for sweep in range(sweeps):
        weight, root, arm, components = RECORD.unpack_from(raw, offset)
        offset += RECORD.size
        if arm != sweep % 4 or not (1 <= components <= CORE_SITES) or not 0 <= weight < float("inf"):
            raise ValueError(f"Invalid header in record {sweep} of {path}")
        values = np.frombuffer(raw, dtype="<u4", offset=offset,
                               count=SHELLS + CORE_SITES + SHELLS * components)
        offset += values.nbytes
        occ = values[:SHELLS]
        if np.any(occ > SHELL_SITES) or not (
            weight > 0 and 0 <= root < CORE_SITES or weight == 0 and root == -1 and not np.any(occ)
        ):
            raise ValueError(f"Invalid source record {sweep} of {path}")
        if weight:
            arm_weight[sweep] = weight * other_profiles[arm, root]
        arm_occupation[sweep] = occ
        labels = values[SHELLS:SHELLS + CORE_SITES]
        counts = np.bincount(labels, minlength=components)
        occupation = values[SHELLS + CORE_SITES:].reshape(components, SHELLS)
        if len(counts) != components or np.any(counts == 0) or np.any(occupation.sum(axis=0) > SHELL_SITES):
            raise ValueError(f"Invalid 00 components in record {sweep} of {path}")
        s = np.array([np.bincount(labels, weights=pair, minlength=components) for pair in pair_profiles])
        # The three pairings give each complementary pair product twice.
        bubble_weight.append((4 / 3) * (s[0] * s[5] + s[1] * s[4] + s[2] * s[3]))
        bubble_occupation.append(occupation)
        component_size.append(counts)
    if offset != len(raw):
        raise ValueError(f"Unexpected data after the final record of {path}")
    return Data(arm_weight, arm_occupation, np.concatenate(bubble_weight),
                np.concatenate(bubble_occupation), np.concatenate(component_size))


def collect(binary, scratch, stage, chains, burn, sweeps, threads, f, replay=False):
    stage_id = {"pilot": 0, "validation": 1}[stage]

    def run(index):
        seeds = np.random.SeedSequence([18337920, stage_id, index]).generate_state(5, dtype=np.uint64)
        arguments = [L, R, BETA, burn, sweeps, *seeds]
        arguments = list(map(str, arguments))
        path = scratch / f"{stage}-b{burn}-n{sweeps}-c{index}.bin"
        manifest = path.with_suffix(".json")
        meta = {"arguments": arguments, "binary": str(binary), "chain": index}
        if path.exists():
            recorded = json.loads(manifest.read_text())
            if any(recorded[key] != value for key, value in meta.items()):
                raise ValueError(f"Existing chain arguments differ in {path}")
            data = read_chain(path, sweeps, f)
            return data, recorded
        if replay:
            raise FileNotFoundError(f"Replay requires the finished chain {path}")
        start = perf_counter()
        partial = path.with_suffix(".part")
        with partial.open("wb") as file:
            subprocess.run([str(binary), *arguments], stdout=file, check=True)
        data = read_chain(partial, sweeps, f)
        meta["seconds"] = perf_counter() - start
        meta["bytes"] = partial.stat().st_size
        write_json(manifest, meta)
        partial.replace(path)
        print(f"{stage} chain {index}: {meta['seconds']:.1f}s, {sweeps} sweeps", flush=True)
        return data, meta

    with ThreadPoolExecutor(max_workers=threads) as executor:
        results = list(executor.map(run, range(chains)))
    return list(zip(*results))


def pooled(chains):
    fields = Data.__dataclass_fields__
    return Data(*(np.concatenate([getattr(chain, field) for chain in chains]) for field in fields))


def gain(a, b):
    return max(4 * a - 3, 0) ** 2 / b


def train(data):
    allocation = {
        "uniform": SHELL_SITES / SHELL_SITES.sum(),
        "equal_shell": np.full(SHELLS, 0.25),
        "graded_interior": np.array([0.0125, 0.0875, 0.25, 0.65]),
    }
    for shell in range(SHELLS):
        focus = np.full(SHELLS, 0.05)
        focus[shell] = 0.85
        allocation[f"focus_{shell}"] = focus
    results = {}
    arm_weight = data.arm_weight / data.arm_weight.sum()
    bubble_weight = data.bubble_weight / data.bubble_weight.sum()
    for name, p in allocation.items():
        base = p / SHELL_SITES
        arm_dose = data.arm_occupation @ base
        bubble_dose = data.bubble_occupation @ base

        def arm_survival(alpha):
            return arm_weight @ np.exp(-alpha * arm_dose)

        upper = 1.0
        while arm_survival(upper) > TARGET:
            upper *= 2
        alpha = brentq(lambda dose: arm_survival(dose) - TARGET, 0, upper, xtol=1e-11)
        a = float(arm_survival(alpha))
        b = float(bubble_weight @ np.exp(-alpha * bubble_dose))
        rates = alpha * base
        results[name] = {"allocation": p.tolist(), "alpha": alpha, "lambda": rates.tolist(),
                         "expected_marked_sites": float(SHELL_SITES @ -np.expm1(-rates)),
                         "A": a, "B": b, "gain": gain(a, b)}
    selected = max((name for name in results if name != "uniform"), key=lambda name: results[name]["gain"])
    return selected, results


def train_feedback(data):
    rates = np.zeros(SHELLS)
    arm_weight = data.arm_weight / data.arm_weight.sum()
    bubble_weight = data.bubble_weight / data.bubble_weight.sum()
    stages = [{"stage": 0, "target_A": 1.0, "A": 1.0, "B": 1.0, "gain": 1.0,
               "lambda": rates.tolist(), "expected_marked_sites": 0.0}]
    for j in range(SHELLS):
        target = 1 - (1 - TARGET) * (j + 1) / SHELLS
        before = arm_weight * np.exp(-(data.arm_occupation @ rates))
        occupancy = data.arm_occupation[:, j]
        attainable_floor = float(before[occupancy == 0].sum())
        available = (occupancy > 0) & (before > 0)

        def survival(rate):
            return float(before @ np.exp(-rate * occupancy))

        if not np.any(available):
            status = "no occupied sites in weighted source sample"
        elif attainable_floor >= target:
            # The finite rate approaches the floor to within 1e-12; it is not a root.
            rates[j] = -np.log(1e-12) / occupancy[available].min()
            status = "saturated; target has no finite root"
        else:
            upper = 1.0
            while survival(upper) > target:
                upper *= 2
            rates[j] = brentq(lambda rate: survival(rate) - target, 0, upper, xtol=1e-13)
            status = "matched"
        a = survival(rates[j])
        b = float(bubble_weight @ np.exp(-(data.bubble_occupation @ rates)))
        stages.append({"stage": j + 1, "target_A": target, "A": a, "B": b, "gain": gain(a, b),
                       "minimum_achievable_A": attainable_floor, "unmet_arm_loss": max(0, a - target),
                       "lambda": rates.tolist(), "status": status,
                       "expected_marked_sites": float(SHELL_SITES @ -np.expm1(-rates))})
    dose = rates * SHELL_SITES
    result = {key: stages[-1][key] for key in ("lambda", "A", "B", "gain", "expected_marked_sites")}
    result.update(alpha=float(dose.sum()), allocation=(dose / dose.sum()).tolist())
    return result, stages


def features(chain, rates, stage_rates, sequence):
    arm_survive = np.exp(-(chain.arm_occupation @ rates.T))
    bubble_survive = np.exp(-(chain.bubble_occupation @ rates.T))
    # The first effective hit of a 00 component has a unit exponential cumulative hazard.
    # Thresholding the same hit over stages gives exactly the nested quenched masks.
    hazard = chain.bubble_occupation @ stage_rates.T
    survive = np.random.default_rng(sequence).exponential(size=len(chain.bubble_weight))[:, None] > hazard
    return np.r_[chain.arm_weight.sum(), chain.bubble_weight.sum(), chain.sweeps * CORE_SITES,
                 chain.arm_weight @ chain.arm_occupation, chain.bubble_weight @ chain.bubble_occupation,
                 chain.arm_weight @ arm_survive, chain.bubble_weight @ bubble_survive,
                 chain.bubble_weight @ survive, chain.component_size @ survive]


def jackknife(sums, estimate):
    n = len(sums)
    total = sums.sum(axis=0)
    center = estimate(total)
    deleted = np.array([list(estimate(total - row).values()) for row in sums])
    se = np.sqrt((n - 1) / n * np.sum((deleted - deleted.mean(axis=0)) ** 2, axis=0))
    cutoff = t.ppf(0.975, n - 1)
    estimates = {}
    for (key, value), error in zip(center.items(), se):
        model, metric = key.split("/")
        estimates.setdefault(model, {})[metric] = {"mean": value, "se": error,
                                                   "ci95": [value - cutoff * error, value + cutoff * error]}
    return estimates


def infer_strata(chains, candidates, selected, unstratified):
    models = ("uniform", selected, "sequential")
    rates = [np.array(candidates[name]["lambda"]) for name in models]
    active = ((np.arange(2**SHELLS)[:, None] >> np.arange(SHELLS)) & 1).astype(bool)

    def masses(rate):
        none = np.exp(-rate * SHELL_SITES)
        marked = -np.expm1(-rate * SHELL_SITES)
        return np.prod(np.where(active, marked, none), axis=1)

    probabilities = [masses(rate) for rate in rates]

    def stratum_sums(occupation, weights, rate):
        conditional = np.ones((len(weights), len(active)))
        for j in range(SHELLS):
            n, size = occupation[:, j], SHELL_SITES[j]
            if rate[j] == 0:
                survive = 1 - n / size
            else:
                survive = np.exp(-rate[j] * n) * -np.expm1(-rate[j] * (size - n)) / -np.expm1(-rate[j] * size)
            conditional[:, active[:, j]] *= survive[:, None]
        return weights @ conditional

    def features_for_model(chain, rate):
        return np.array([stratum_sums(chain.arm_occupation, chain.arm_weight, rate),
                         stratum_sums(chain.bubble_occupation, chain.bubble_weight, rate)])

    sums = np.array([[features_for_model(chain, rate) for rate in rates] for chain in chains])

    def estimate(total):
        out = {}
        for name, prob, (arm, bubble) in zip(models, probabilities, total):
            a = arm / arm[0]
            b = bubble / bubble[0]
            numerator = np.maximum(4 * a - 3, 0) ** 2
            if np.any((b <= 0) & (numerator > 0) & (prob > 0)):
                raise ValueError(f"Positive certificate numerator with zero measured bubble for {name}")
            gains = np.divide(numerator, b, out=np.zeros_like(b), where=b > 0)
            recovered_a, recovered_b = prob @ a, prob @ b
            out[f"{name}/A_recovered"] = recovered_a
            out[f"{name}/B_recovered"] = recovered_b
            out[f"{name}/stratified_gain"] = prob @ gains
            out[f"{name}/probability_zero_marks"] = prob[0]
            out[f"{name}/gain_increase_from_stratifying"] = prob @ gains - gain(recovered_a, recovered_b)
        for name in (selected, "sequential"):
            out[f"{name}_vs_uniform/stratified_gain_ratio"] = (
                out[f"{name}/stratified_gain"] / out["uniform/stratified_gain"])
            out[f"{name}_vs_uniform/stratified_gain_difference"] = (
                out[f"{name}/stratified_gain"] - out["uniform/stratified_gain"])
        return out

    estimates = jackknife(sums, estimate)
    strata = {}
    for name, prob, (arm, bubble) in zip(models, probabilities, sums.sum(axis=0)):
        a, b = arm / arm[0], bubble / bubble[0]
        if not np.isclose(prob.sum(), 1, rtol=1e-12):
            raise ValueError(f"Mark probabilities do not sum to one for {name}")
        for recovered, metric in ((prob @ a, "A"), (prob @ b, "B")):
            if not np.isclose(recovered, unstratified[name][metric]["mean"], rtol=1e-12):
                raise ValueError(f"The strata do not recover unconditional {metric} for {name}")
        if estimates[name]["gain_increase_from_stratifying"]["mean"] < -1e-12:
            raise ValueError(f"Stratifying reduces the certificate for {name}")
        strata[name] = [{"active_shells": np.flatnonzero(mask).tolist(), "probability": probability,
                        "A": arm, "B": bubble, "gain": gain(arm, bubble) if probability * bubble > 0 else 0}
                       for mask, probability, arm, bubble in zip(active, prob, a, b)]
    return {"estimates": estimates, "strata": strata,
            "conditioning": "At least one marked site in each active annulus; none in the others."}


def infer(chains, candidates, selected, feedback):
    stages = ["stage_0", "stage_1", "stage_2", "stage_3", "stage_4"]
    feedback_stages = [f"feedback_{j}" for j in range(SHELLS + 1)]
    final = np.array(candidates[selected]["lambda"])
    selected_rates = [np.where(np.arange(SHELLS) < step, final, 0.0).tolist()
                      for step in range(SHELLS + 1)]
    feedback_rates = [step["lambda"] for step in feedback]
    stage_rates = np.array(selected_rates + feedback_rates)
    names = list(candidates) + stages + feedback_stages
    rates = np.array([entry["lambda"] for entry in candidates.values()] + stage_rates.tolist())
    sums = np.array([features(chain, rates, stage_rates, np.random.SeedSequence([163966, index]))
                     for index, chain in enumerate(chains)])
    start = 3 + 2 * SHELLS
    count = len(names)
    stage_count = len(stage_rates)

    def estimate(total):
        arm_mass, bubble_mass, core_mass = total[:3]
        a = total[3:3 + SHELLS] / arm_mass
        b = total[3 + SHELLS:start] / bubble_mass
        a_ratio = total[start:start + count] / arm_mass
        b_ratio = total[start + count:start + 2 * count] / bubble_mass
        quenched_b = total[start + 2 * count:start + 2 * count + stage_count] / bubble_mass
        retained = total[start + 2 * count + stage_count:] / core_mass
        out = {}
        for j in range(SHELLS):
            derivative = b[j] - 8 * a[j]
            out[f"slope_{j}/a"] = a[j]
            out[f"slope_{j}/b"] = b[j]
            out[f"slope_{j}/log_gain_per_rate"] = derivative
            out[f"slope_{j}/log_gain_per_shell_dose"] = derivative / SHELL_SITES[j]
        for name, arm, bubble in zip(names, a_ratio, b_ratio):
            out[f"{name}/A"] = arm
            out[f"{name}/B"] = bubble
            out[f"{name}/gain"] = gain(arm, bubble)
        for j, name in enumerate(stages + feedback_stages):
            out[f"{name}/quenched_B"] = quenched_b[j]
            out[f"{name}/retained_core_fraction"] = retained[j]
            out[f"{name}/mean_deleted_core_sites"] = CORE_SITES * (1 - retained[j])
            if j % (SHELLS + 1):
                previous = (stages + feedback_stages)[j - 1]
                for metric in ("A", "B", "gain"):
                    out[f"{name}/{metric}_change"] = out[f"{name}/{metric}"] - out[f"{previous}/{metric}"]
        comparisons = {"selected_vs_uniform": (selected, "uniform"),
                       "sequential_vs_uniform": ("sequential", "uniform"),
                       "sequential_vs_selected": ("sequential", selected)}
        for name, (first, second) in comparisons.items():
            for metric in ("A", "B", "gain"):
                f, s = out[f"{first}/{metric}"], out[f"{second}/{metric}"]
                out[f"{name}/{metric}_ratio"] = f / s
                out[f"{name}/{metric}_difference"] = f - s
        return out

    estimates = jackknife(sums, estimate)
    nominal_marks = -np.expm1(-stage_rates) @ SHELL_SITES
    return {"estimates": estimates, "trajectory_lambda": selected_rates,
            "trajectory_expected_marked_sites": nominal_marks[:SHELLS + 1].tolist(),
            "feedback_lambda": feedback_rates,
            "feedback_expected_marked_sites": nominal_marks[SHELLS + 1:].tolist(),
            "arm_nonzero_fraction": float(np.mean(np.concatenate([chain.arm_weight for chain in chains]) > 0)),
            "method": "Delete-one-independent-chain t intervals conditional on the independently fixed F profile."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--scratch", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--f-pilot", type=Path, nargs="+", required=True)
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    parser.add_argument("--pilot-chains", type=int, default=6)
    parser.add_argument("--pilot-burn", type=int, default=384)
    parser.add_argument("--pilot-sweeps", type=int, default=800)
    parser.add_argument("--validation-chains", type=int, default=8)
    parser.add_argument("--validation-burn", type=int, default=512)
    parser.add_argument("--validation-sweeps", type=int, default=1000)
    parser.add_argument("--replay", action="store_true", help="Analyze existing validation files with the frozen lock")
    args = parser.parse_args()
    if min(args.pilot_chains, args.validation_chains) < 2:
        parser.error("Each cohort requires at least two independent chains")
    if any(n < 4 or n % 4 for n in (args.pilot_sweeps, args.validation_sweeps)):
        parser.error("Each chain must retain an equal number of records from all four arms")
    args.scratch.mkdir(parents=True, exist_ok=True)
    f, f_metadata = fixed_profile(args.f_pilot)
    binary = args.binary.resolve(strict=True)
    lock_path = args.scratch / "clock-locked.json"
    if args.replay:
        setup = json.loads(lock_path.read_text())
        if setup["fixed_F_pilot"] != f_metadata:
            raise ValueError("Replay requires the pilot used for the frozen profiles")
        candidates, selected, feedback = setup["candidates"], setup["selected"], setup["feedback"]
        f = np.array(setup["fixed_F_profile"])
    else:
        pilot, metadata = collect(binary, args.scratch, "pilot", args.pilot_chains, args.pilot_burn,
                                  args.pilot_sweeps, args.workers, f)
        training = pooled(pilot)
        selected, candidates = train(training)
        candidates["sequential"], feedback = train_feedback(training)
        setup = {"R": R, "L": L, "beta": BETA, "target_A": TARGET,
                 "B_required_below_for_gain_above_one_at_target_A": (4 * TARGET - 3) ** 2,
                 "shell_bounds": SHELL_BOUNDS,
                 "shell_site_counts": SHELL_SITES.tolist(), "annulus_distance": "centered L-infinity",
                 "fixed_F_profile": f.tolist(), "fixed_F_pilot": f_metadata, "pilot_chains": metadata,
                 "candidates": candidates, "selected": selected, "comparison": "uniform", "feedback": feedback,
                 "selection": "Maximize pilot gain among preset nonuniform allocations with A=0.95.",
                 "sampler_sha256": sha256(binary.read_bytes()).hexdigest()}
        write_json(lock_path, setup)
        print(f"Locked {selected} versus uniform: pilot gains "
              f"{candidates[selected]['gain']:.5f} and {candidates['uniform']['gain']:.5f}", flush=True)
    validation, metadata = collect(binary, args.scratch, "validation", args.validation_chains,
                                   args.validation_burn, args.validation_sweeps, args.workers, f, args.replay)
    evaluated = infer(validation, candidates, selected, feedback)
    evaluated["stratified"] = infer_strata(validation, candidates, selected, evaluated["estimates"])
    result = {**setup, "validation_chains": metadata, "validation": evaluated}
    write_json(args.output, result)


if __name__ == "__main__":
    main()
