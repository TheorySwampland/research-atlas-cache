#!/usr/bin/env python3
"""Pilot sequential dyadic tilts and independently validate their moments.

Create the executable with clang++ -std=c++20 -O3 -DNDEBUG lift-flow.cpp.
Run lift-flow.py ENGINE for the size 8, 16 and 32 experiment.
Run lift-flow.py ENGINE --phase validation --length 4 --kept 16384 for the exact-cube check.
Run lift-flow.py ENGINE --phase extend --length 32 --extend-layer 2 for the follow-up.
"""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import json
import math
from pathlib import Path
import statistics
import subprocess
import tempfile

BETA = 0.221654626
ROOT = Path(__file__).resolve().parent
RAW = ROOT.parent / "output" / "raw" / "lift"
MOMENTS = ("Cpoint", "F4point", "V", "C", "F4")


def mean_se(values):
    return {
        "mean": statistics.fmean(values),
        "se": statistics.stdev(values) / math.sqrt(len(values)),
    }


def independent_ratio(numerator, denominator):
    ratio = numerator["mean"] / denominator["mean"]
    spread = math.hypot(numerator["se"], ratio * denominator["se"])
    return {
        "mean": ratio,
        "se": spread / abs(denominator["mean"]),
    }


def derived(row):
    point, point_fourth, variance, pair, fourth = row
    point_wick = 3 * point**2
    window_wick = 3 * pair**2
    point_connected = point_fourth - point_wick
    connected = fourth - window_wick
    return {
        **dict(zip(MOMENTS, row)),
        "Wpoint": point_wick,
        "W": window_wick,
        "Dpoint": point_connected,
        "point_minus_D_over_C_squared": -point_connected / point**2 if point else 0.0,
        "D": connected,
        "D_over_V_squared": connected / variance**2,
        "minus_D_over_C_squared": -connected / pair**2 if pair else 0.0,
    }


def jackknife(rows, transform):
    center = transform([statistics.fmean(values) for values in zip(*rows)])
    n = len(rows)
    omitted = [
        transform([statistics.fmean(values) for values in zip(*(rows[:i] + rows[i + 1:]))])
        for i in range(n)
    ]
    return {
        field: {
            "mean": value,
            "se": math.sqrt(n - 1) * statistics.pstdev(sample[field] for sample in omitted),
        }
        for field, value in center.items()
    }


def dump(path, payload):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n")
    temporary.replace(path)


def compare_exact_cube(validation):
    with (ROOT.parent / "output" / "exact-logweight.tsv").open() as source:
        exact = list(csv.DictReader(source, delimiter="\t"))
    if len(exact) != 256 or any(int(row["mask"]) != mask for mask, row in enumerate(exact)):
        raise ValueError("The exact cube table must contain all masks in order")
    branch = (0, 3, 5, 6)
    signs = [[2 * ((mask >> bit) & 1) - 1 for bit in branch] for mask in range(256)]
    output = {}
    for name, column in (("native", "log_weight_Jcrit"), ("weak", "log_weight_J215")):
        logs = [float(row[column]) for row in exact]
        peak = max(logs)
        weights = [math.exp(value - peak) for value in logs]
        normalizer = sum(weights)
        probabilities = [weight / normalizer for weight in weights]
        point = [
            ((sum(spin)**2 - 4) / 12, math.prod(spin)) for spin in signs
        ]
        observed = validation[name]
        histogram = observed["histogram"]
        actual_probability = [count / sum(histogram) for count in histogram]
        output[name] = {
            key: {
                "exact": sum(p * score[i] for p, score in zip(probabilities, point)),
                **observed["moments"][key],
            }
            for i, key in enumerate(("Cpoint", "F4point"))
        }
        output[name]["mask_total_variation"] = sum(
            abs(a - b) for a, b in zip(probabilities, actual_probability)
        ) / 2
        pooled = {}
        for row, predicted, actual in zip(exact, probabilities, actual_probability):
            representative = row["representative"]
            bucket = pooled.setdefault(representative, [0.0, 0.0])
            bucket[0] += predicted
            bucket[1] += actual
        output[name]["orbit_total_variation"] = sum(abs(a - b) for a, b in pooled.values()) / 2
    return output


class Experiment:
    def __init__(self, args, length, pool, state_directory):
        self.args = args
        self.length = length
        self.pool = pool
        self.state_directory = state_directory
        self.output = RAW / str(length)
        self.output.mkdir(parents=True, exist_ok=True)
        self.steps = length.bit_length() - 2

    def simulate(self, name, couplings, mode, replicas, kept, burn, starting=None):
        # Seeds lie in disjoint intervals for distinct graph sizes, passes and replicas.
        name_index = {
            "native-pilot": 1,
            "weak-pilot": 2,
            "native": 81,
            "weak": 82,
            "tuned": 83,
        }.get(name)
        if name_index is None:
            prefix, stage = name.rsplit("-", 1)
            name_index = {
                "layer-pilot": 10, "anchor-recheck": 30, "layer": 50, "extended-layer": 60,
            }[prefix] + int(stage)
        state_paths = [
            self.state_directory / f"{name}-{replica:02d}.spins" for replica in range(replicas)
        ]
        raw_paths = [self.output / f"{name}-{replica:02d}.csv.gz" for replica in range(replicas)]
        stage = len(couplings) - 1
        if mode == "pilot":
            header = ("fk,spin,score" if stage == self.steps
                      else "fk,spin,score,next_fk,next_spin,next_score")
        else:
            header = ",".join((*MOMENTS, "mask", *(f"M2_stride_{2**j}" for j in range(self.steps + 1))))

        def run(replica):
            seed = self.args.seed + self.length * 100000 + name_index * 100 + replica
            command = [
                str(self.args.engine), str(self.length), ",".join(map(str, couplings)),
                str(burn), str(kept), str(seed), mode,
                str(starting[replica % len(starting)]) if starting is not None else "-",
                str(state_paths[replica]) if mode == "pilot" else "-",
            ]
            captured = subprocess.run(command, check=True, capture_output=True, text=True).stdout
            with gzip.open(raw_paths[replica], "wt", compresslevel=3) as output:
                output.write(header + "\n")
                output.write(captured)
            rows = [tuple(map(float, row)) for row in csv.reader(captured.splitlines())]
            if len(rows) != kept:
                raise RuntimeError(f"Expected {kept} samples for {name} replica {replica}")
            return rows

        records = list(self.pool.map(run, range(replicas)))
        return records, state_paths

    def pilot_sample(self, name, couplings, starting=None, kept=None):
        return self.simulate(name, couplings, "pilot", self.args.pilot_replicas,
                             kept or self.args.pilot_kept, self.args.burn, starting)

    def fit(self, records, *, use_next, change, direction):
        columns = 3 if use_next else 0
        measurements = [(row[columns + 1], row[columns + 2]) for replica in records for row in replica]
        spin_mean = statistics.fmean(value for value, _ in measurements)
        score_mean = statistics.fmean(score for _, score in measurements)
        covariance = statistics.fmean((value - spin_mean) * (score - score_mean)
                                      for value, score in measurements)
        if covariance <= 0:
            raise RuntimeError("Pilot score covariance is nonpositive")

        def tilt(delta):
            exponents = [delta * (score - score_mean) for _, score in measurements]
            peak = max(exponents)
            weights = [math.exp(value - peak) for value in exponents]
            weight_sum = sum(weights)
            shifted = sum(weight * (value - spin_mean)
                          for weight, (value, _) in zip(weights, measurements)) / weight_sum
            ess = weight_sum**2 / (len(weights) * sum(weight * weight for weight in weights))
            return shifted, ess

        if change == 0:
            return {"delta": 0.0, "change": 0.0, "relative_ess": 1.0, "covariance": covariance}
        low = 0.0
        high = min(abs(change / covariance) * 2, 0.15)
        shifted, ess = tilt(direction * high)
        while direction * shifted < abs(change) and high < 0.15 and ess >= 0.25:
            high = min(high * 2, 0.15)
            shifted, ess = tilt(direction * high)
        for _ in range(26):
            middle = (high + low) / 2
            shifted, ess = tilt(direction * middle)
            if direction * shifted < abs(change):
                low = middle
            else:
                high = middle
        delta = direction * (high + low) / 2
        shifted, ess = tilt(delta)
        if ess < 0.25 or abs(shifted - change) > 0.05 * abs(change):
            raise RuntimeError(f"Pilot overlap or bracket insufficient: relative ESS {ess}, shift {shifted}")
        return {"delta": delta, "change": shifted, "relative_ess": ess, "covariance": covariance}

    def point_estimate(self, records, *, use_next=False):
        index = 3 if use_next else 0
        return mean_se([statistics.fmean(row[index] for row in replica) for replica in records])

    def pilot(self):
        path = self.output / "pilot.json"
        native, _ = self.pilot_sample("native-pilot", [BETA], kept=self.args.native_pilot_kept)
        native_point = self.point_estimate(native)
        target = native_point["mean"]
        weak_fit = self.fit(native, use_next=False, change=-0.20 * target, direction=-1)
        couplings = [BETA + weak_fit["delta"]]
        summary = {
            "L": self.length,
            "native_beta": BETA,
            "native_pilot": native_point,
            "couplings": couplings,
            "pilot_replicas": self.args.pilot_replicas,
            "native_pilot_kept_per_replica": self.args.native_pilot_kept,
            "other_pilot_kept_per_replica": self.args.pilot_kept,
            "burn": self.args.burn,
            "base_seed": self.args.seed,
            "layer": [{
                "stage": 0, "side": self.length, "coupling": couplings[0],
                "target": 0.80 * target, "tilt": weak_fit,
                "estimated": target + weak_fit["change"],
            }],
        }
        dump(path, summary)
        print(f"L={self.length}: native target {target:.9g}; weak J={couplings[0]:.12g}",
              flush=True)

        # Begin a new ensemble for the perturbed fine action. Later layers advance the
        # retained stride and keep all earlier couplings and the ancestral spin state.
        previous, states = self.pilot_sample("weak-pilot", couplings)
        summary["layer"][0]["achieved"] = self.point_estimate(previous)
        for stage in range(1, self.steps + 1):
            estimate = summary["layer"][-1]["estimated"]
            stage_target = (0.80 + 0.20 * stage / self.steps) * target
            anchor = self.point_estimate(previous, use_next=True)
            plausible_overshoot = anchor["mean"] - 2.5 * anchor["se"] > stage_target
            status = "tilted"
            if plausible_overshoot:
                # Check an apparent overshoot at the newly blocked graph before freezing.
                recheck, _ = self.pilot_sample(f"anchor-recheck-{stage}", [*couplings, 0.0])
                first = [statistics.fmean(row[3] for row in replica) for replica in previous]
                second = [statistics.fmean(row[0] for row in replica) for replica in recheck]
                anchor = mean_se(first + second)
                if anchor["mean"] - 2.5 * anchor["se"] > stage_target:
                    status = "zero_after_confirmed_anchor_overshoot"
                    estimate = anchor["mean"]
            fit = self.fit(previous, use_next=True, change=max(0.0, stage_target - estimate),
                           direction=1)
            couplings.append(fit["delta"])
            previous, states = self.pilot_sample(f"layer-pilot-{stage}", couplings, states)
            achieved = self.point_estimate(previous)
            row = {
                "stage": stage, "side": self.length >> stage, "coupling": couplings[-1],
                "target": stage_target, "tilt": fit, "estimated": estimate + fit["change"],
                "anchor_absolute": anchor, "achieved": achieved, "status": status,
            }
            summary["layer"].append(row)
            dump(path, summary)
            print(f"L={self.length} stage {stage} side {row['side']}: λ={couplings[-1]:.12g}, "
                  f"target={stage_target:.8g}, achieved={achieved['mean']:.8g}"
                  f" ± {achieved['se']:.3g}", flush=True)

    def validate(self, name, couplings, replicas, kept):
        records, _ = self.simulate(name, couplings, "validation", replicas, kept, self.args.burn)
        return self.validation_summary(couplings, records)

    def validation_summary(self, couplings, records):
        replicas = len(records)
        kept = len(records[0])
        replica_means = [[statistics.fmean(row[column] for row in replica)
                         for column in range(len(MOMENTS))] for replica in records]
        counts = Counter(int(row[5]) for replica in records for row in replica)
        projection = {}
        if len(couplings) == 1:
            for j in range(self.steps + 1):
                msq = [statistics.fmean(row[6 + j] for row in replica) for replica in records]
                projection[str(self.length >> j)] = mean_se(msq)
        return {
            "couplings": couplings,
            "replicas": replicas,
            "samples_per_replica": kept,
            "moments": jackknife(replica_means, derived),
            "histogram": [counts[i] for i in range(256)],
            "zero_tuning_history_M2_by_retained_side": projection,
        }

    def extend_validation(self, stage):
        path = self.output / "validation.json"
        validation = json.loads(path.read_text())
        name = f"layer-{stage}"
        extension = f"extended-{name}"
        initial = validation[name]
        couplings = initial["couplings"]
        kept = initial["samples_per_replica"]
        records = []
        for replica in range(initial["replicas"]):
            with gzip.open(self.output / f"{name}-{replica:02d}.csv.gz", "rt") as source:
                raw = csv.reader(source)
                next(raw)
                records.append([tuple(map(float, row)) for row in raw])
        new, _ = self.simulate(extension, couplings, "validation", self.args.extension_replicas,
                               kept, self.args.burn)
        entry = self.validation_summary(couplings, records + new)
        entry["initial_replicas"] = len(records)
        entry["new_replicas"] = len(new)
        validation[extension] = entry
        dump(path, validation)
        print(f"L={self.length} pooled {extension}: {entry['moments']['Cpoint']}", flush=True)

    def validation(self):
        path = self.output / "validation.json"
        if self.length == 4:
            phases = {"native": [BETA], "weak": [0.215]}
        else:
            pilot = json.loads((self.output / "pilot.json").read_text())
            couplings = pilot["couplings"]
            if len(couplings) != self.steps + 1:
                raise RuntimeError("Validation requires a fully frozen pilot schedule")
            phases = {"native": [BETA], "weak": couplings[:1], "tuned": couplings}
            for stage in range(1, self.steps):
                phases[f"layer-{stage}"] = couplings[:stage + 1]

        output = {}
        for name, couplings in phases.items():
            intermediate = name.startswith("layer-")
            replicas = self.args.intermediate_replicas if intermediate else self.args.replicas
            kept = self.args.intermediate_kept if intermediate else self.args.kept
            entry = self.validate(name, couplings, replicas, kept)
            output[name] = entry
            dump(path, output)
            value = entry["moments"]["Cpoint"]
            print(f"L={self.length} validation {name}: Cpoint={value['mean']:.8g}"
                  f" ± {value['se']:.3g}", flush=True)


def aggregate():
    summary = {
        "point_geometry": "Both parity tetrahedra of the side-2 torus; translation average on"
                          " each current sublattice in pilots. Point V is identically one.",
        "window_geometry": "The original tetrahedron 0,3,5,6 with periodic one-dimensional"
                           " weights exp(1-1/(1-(6*d/L)^2)) for abs(d)<L/6, normalized.",
        "mask_geometry": "Bit x*4+y*2+z is 1 for plus at original coordinates"
                         " (L/2)*(x,y,z), x,y,z in {0,1}. Mask probabilities use the"
                         " histogram of sampled FK cluster colors.",
        "pilot_contrast": "Absolute target estimated by telescoping changes from the independent"
                          " native FK estimate. Each change is a spin-score tilt of the preceding"
                          " inherited-action pilot, using the same recolored samples at zero and"
                          " nonzero tilt. Each absolute achieved value uses FK connectivity."
                          " The only zero-addition rule is a twice checked absolute anchor"
                          " overshoot exceeding 2.5 replica standard errors.",
        "standard_error": "Independent replica means, jackknife for nonlinear heldout moments.",
        "L": {},
    }
    for length in (4, 8, 16, 32):
        data = {}
        for phase in ("pilot", "validation"):
            path = RAW / str(length) / f"{phase}.json"
            if path.exists():
                data[phase] = json.loads(path.read_text())
        validation = data.get("validation", {})
        for result in validation.values():
            total = result["replicas"] * result["samples_per_replica"]
            result["mask_probabilities"] = [count / total for count in result["histogram"]]
        if length == 4 and {"native", "weak"} <= validation.keys() and (ROOT.parent / "output" / "exact-logweight.tsv").exists():
            data["exact_sign_table_comparison"] = compare_exact_cube(validation)
        if {"native", "weak", "tuned"} <= validation.keys():
            native_moment = validation["native"]["moments"]
            weak_moment = validation["weak"]["moments"]
            tuned_moment = validation["tuned"]["moments"]
            data["heldout_native_ratios"] = {
                f"{phase}_{key}_over_native": independent_ratio(moments[key], native_moment[key])
                for phase, moments in (("weak", weak_moment), ("tuned", tuned_moment))
                for key in ("Cpoint", "C", "F4", "D")
            }
            weak_wick = validation["weak"]["moments"]["W"]
            tuned_fourth = validation["tuned"]["moments"]["F4"]
            data["weak_wick_minus_tuned_fourth"] = {
                "mean": weak_wick["mean"] - tuned_fourth["mean"],
                "se": math.hypot(weak_wick["se"], tuned_fourth["se"]),
            }
        if data:
            summary["L"][str(length)] = data
    dump(ROOT.parent / "output" / "lift-result.json", summary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("engine", type=Path)
    parser.add_argument("--length", nargs="+", type=int, default=[8, 16, 32])
    parser.add_argument("--phase", choices=("pilot", "validation", "both", "extend", "aggregate"),
                        default="both")
    parser.add_argument("--extend-layer", type=int, default=2)
    parser.add_argument("--extension-replicas", type=int, default=16)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--pilot-replicas", type=int, default=8)
    parser.add_argument("--native-pilot-kept", type=int, default=4096)
    parser.add_argument("--pilot-kept", type=int, default=2048)
    parser.add_argument("--replicas", type=int, default=10)
    parser.add_argument("--kept", type=int, default=4096)
    parser.add_argument("--intermediate-replicas", type=int, default=4)
    parser.add_argument("--intermediate-kept", type=int, default=2048)
    parser.add_argument("--burn", type=int, default=512)
    parser.add_argument("--seed", type=int, default=5832901871)
    args = parser.parse_args()
    if any(side not in (4, 8, 16, 32) for side in args.length):
        parser.error("Supported lengths are 4, 8, 16 and 32")
    if not 1 <= args.workers <= 3:
        parser.error("Use one to three workers")
    replicas = (args.replicas, args.pilot_replicas, args.intermediate_replicas, args.extension_replicas)
    if min(replicas) < 2 or max(replicas) > 100:
        parser.error("Use between two and one hundred replicas for each condition")
    if args.phase == "extend" and any(
        not 1 <= args.extend_layer < side.bit_length() - 2 for side in args.length
    ):
        parser.error("The requested extension must be an intermediate stage at each length")
    args.engine = args.engine.resolve()
    if args.phase == "aggregate":
        aggregate()
        return
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for length in args.length:
            with tempfile.TemporaryDirectory(prefix="ising-lift-") as state_directory:
                experiment = Experiment(args, length, pool, Path(state_directory))
                if args.phase in ("both", "pilot") and length > 4:
                    experiment.pilot()
                if args.phase in ("both", "validation"):
                    experiment.validation()
                if args.phase == "extend":
                    experiment.extend_validation(args.extend_layer)
    aggregate()


if __name__ == "__main__":
    main()
