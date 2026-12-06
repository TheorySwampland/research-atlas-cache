# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Confirm the frozen clock schedules on newly drawn independent chains."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
from time import perf_counter

import numpy as np
from scipy.stats import t


HERE = Path(__file__).resolve().parent


def checksum(path):
    return sha256(path.read_bytes()).hexdigest()


def profile_inputs(folder, summary):
    paths = sorted(folder.glob("R8-validation-original-c*.bin"))
    if len(paths) != 6:
        raise ValueError("Confirmation requires six independent native R8 validation chains")
    out = []
    for path in paths:
        meta = json.loads(path.with_suffix(".json").read_text())
        strengths = [float(value) for value in meta["sampler_arguments"][3].split(",")]
        if (meta["r"] != summary["R"] or meta["stage"] != "validation" or meta["model"] != "original"
                or any(value != summary["beta"] for value in strengths)):
            raise ValueError(f"Not an unmodified native R8 validation chain: {path}")
        out.append({"file": str(path), "sha256": checksum(path), "seed": meta["seed"],
                    "retained_sweeps": meta["retained_sweeps"]})
    return out


def freeze(args, study):
    lock_path = args.scratch / "clock-confirm-lock.json"
    if lock_path.exists():
        return json.loads(lock_path.read_text())
    summary_path = args.summary
    one_mark_path = args.one_mark
    summary = json.loads(summary_path.read_text())
    one_mark = json.loads(one_mark_path.read_text())
    if one_mark["source_sha256"] != checksum(summary_path):
        raise ValueError("The one-mark fit does not match the original clock summary")
    profiles = profile_inputs(args.profile_dir, summary)
    previous_seeds = {int(seed) for chain in (*summary["pilot_chains"], *summary["validation_chains"])
                      for seed in chain["arguments"][5:]}
    previous_seeds.update(item["seed"] for item in (*summary["fixed_F_pilot"], *profiles))
    chains = []
    for index in range(8):
        seeds = np.random.SeedSequence([2906143609, index]).generate_state(5, dtype=np.uint64)
        if any(int(seed) in previous_seeds for seed in seeds):
            raise ValueError("Confirmation RNG streams overlap previous draws")
        previous_seeds.update(map(int, seeds))
        parameters = list(map(str, (summary["L"], summary["R"], summary["beta"], 512, 900, *seeds)))
        chains.append({"chain": index, "file": f"confirm-c{index}.bin", "arguments": parameters})
    lock = {key: summary[key] for key in ("L", "R", "beta", "shell_site_counts",
                                        "selected", "candidates", "feedback")}
    lock.update(single_mark_fit=one_mark["one_mark_pilot_fit"], native_F_chains=profiles,
                clock_chains=chains, clock_sha256=checksum(args.binary),
                source_summary_sha256=checksum(summary_path), source_one_mark_sha256=checksum(one_mark_path),
                frozen_at_utc=datetime.now(timezone.utc).isoformat(),
                rule="All schedules, shell probabilities, seeds and cohort sizes were fixed before drawing confirmation chains.")
    study["write_json"](lock_path, lock)
    print(f"Frozen confirmation plan at {lock_path}", flush=True)
    return lock


def draw(args, study, lock):
    if checksum(args.binary) != lock["clock_sha256"]:
        raise ValueError("Confirmation sampler differs from the frozen binary")

    def run(meta):
        path = args.scratch / meta["file"]
        manifest = path.with_suffix(".json")
        if path.exists():
            recorded = json.loads(manifest.read_text())
            if recorded["arguments"] != meta["arguments"] or recorded["bytes"] != path.stat().st_size:
                raise ValueError(f"Existing confirmation chain differs from its manifest: {path}")
            return
        partial = path.with_name(path.name + ".part")
        start = perf_counter()
        with partial.open("wb") as file:
            subprocess.run([str(args.binary), *meta["arguments"]], stdout=file, check=True)
        sweeps = int(meta["arguments"][4])
        study["read_chain"](partial, sweeps, np.ones((4, (lock["R"] // 2) ** 3)))
        study["write_json"](manifest, {**meta, "bytes": partial.stat().st_size,
                                      "seconds": perf_counter() - start})
        partial.replace(path)
        print(f"Confirmation chain {meta['chain']} finished in {perf_counter() - start:.1f}s", flush=True)

    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        list(executor.map(run, lock["clock_chains"]))


def native_profiles(lock):
    geometry_cls = runpy.run_path(str(HERE / "core-study.py"))["Geometry"]
    geometry = geometry_cls(lock["R"])
    profiles = []
    for source in lock["native_F_chains"]:
        path = Path(source["file"])
        if checksum(path) != source["sha256"]:
            raise ValueError(f"Native profile input changed after the lock: {path}")
        mean = geometry.load(path).mean(axis=0)
        profiles.append(mean[len(geometry.g_count):-3][geometry.f_orbit].reshape(4, geometry.sites))
    return np.array(profiles)


def evaluate_profile(args, study, active, lock, profile):
    if np.any(profile <= 0):
        raise ValueError("Native profile contains a nonpositive estimate")
    chains = []
    for meta in lock["clock_chains"]:
        path = args.scratch / meta["file"]
        manifest = json.loads(path.with_suffix(".json").read_text())
        if manifest["arguments"] != meta["arguments"] or manifest["bytes"] != path.stat().st_size:
            raise ValueError(f"Confirmation chain differs from its frozen manifest: {path}")
        chains.append(study["read_chain"](path, int(meta["arguments"][4]), profile))

    candidates, selected, feedback = lock["candidates"], lock["selected"], lock["feedback"]
    original = study["infer"](chains, candidates, selected, feedback)
    original["stratified"] = study["infer_strata"](chains, candidates, selected, original["estimates"])
    physical = active["analyze"]({**lock, "validation": original}, chains, lock["single_mark_fit"],
                                 study["gain"], study["jackknife"])
    clock_groups = ("uniform", selected, "sequential", "selected_vs_uniform", "sequential_vs_uniform",
                    *(f"slope_{j}" for j in range(4)))
    clock_estimates = {name: original["estimates"][name] for name in clock_groups}
    for j in range(5):
        name = f"feedback_{j}"
        clock_estimates[name] = {metric: original["estimates"][name][metric] for metric in ("A", "B", "gain")}
    return {"clock": clock_estimates,
            "stratified_clock": original["stratified"]["estimates"], "active": physical}


def combined_intervals(full, dropped_F, clock_chains):
    """Add independent clock and native-profile jackknife variance components."""
    profile_chains = len(dropped_F)
    output = {}
    for family, groups in full.items():
        output[family] = {}
        for name, metrics in groups.items():
            output[family][name] = {}
            for metric, estimate in metrics.items():
                value = estimate["mean"]
                deleted = np.array([rep[family][name][metric]["mean"] for rep in dropped_F])
                clock_variance = estimate["se"] ** 2
                profile_variance = (profile_chains - 1) / profile_chains * np.sum((deleted - deleted.mean()) ** 2)
                total_variance = clock_variance + profile_variance
                error = np.sqrt(total_variance)
                if total_variance > 0:
                    df = total_variance ** 2 / (clock_variance ** 2 / (clock_chains - 1)
                                               + profile_variance ** 2 / (profile_chains - 1))
                    width = error * t.ppf(0.975, df)
                else:
                    df, width = None, 0.0
                output[family][name][metric] = {"mean": value, "se": error, "ci95": [value - width, value + width],
                                                 "se_clock": np.sqrt(clock_variance), "se_F": np.sqrt(profile_variance),
                                                 "degrees_of_freedom": df}
    return output


def analyze(args, study, lock):
    active = runpy.run_path(str(HERE / "clock-active.py"))
    profiles = native_profiles(lock)
    weights = np.array([source["retained_sweeps"] for source in lock["native_F_chains"]])
    profile = np.average(profiles, axis=0, weights=weights)
    full = evaluate_profile(args, study, active, lock, profile)
    print("Full six-chain native profile evaluated", flush=True)
    replications = []
    for drop in range(len(profiles)):
        keep = np.arange(len(profiles)) != drop
        restricted = np.average(profiles[keep], axis=0, weights=weights[keep])
        replications.append(evaluate_profile(args, study, active, lock, restricted))
    estimates = combined_intervals(full, replications, len(lock["clock_chains"]))
    lock_path = args.scratch / "clock-confirm-lock.json"
    records = [json.loads((args.scratch / chain["file"]).with_suffix(".json").read_text())
               for chain in lock["clock_chains"]]
    result = {"frozen_plan": lock, "frozen_plan_sha256": checksum(lock_path), "clock_records": records,
              "native_F_profile": profile.tolist(), "estimates": estimates,
              "uncertainty": "Independent two-sample delete-one-chain jackknife, with Satterthwaite t intervals. "
                             "The eight clock chains and six native-profile chains were deleted in separate groups; "
                             "all rates and shell probabilities remained frozen for every replicate."}
    study["write_json"](args.output, result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--scratch", type=Path, required=True)
    parser.add_argument("--profile-dir", type=Path, required=True)
    parser.add_argument("--summary", type=Path, default=HERE / "clock-summary.json")
    parser.add_argument("--one-mark", type=Path, default=HERE / "clock-active.json")
    parser.add_argument("--workers", type=int, choices=(1, 2, 3), default=2)
    parser.add_argument("--analyze-only", action="store_true")
    parser.add_argument("--output", type=Path, default=HERE / "clock-confirm.json")
    args = parser.parse_args()
    args.scratch.mkdir(parents=True, exist_ok=True)
    study = runpy.run_path(str(HERE / "clock-study.py"))
    if args.analyze_only:
        lock = json.loads((args.scratch / "clock-confirm-lock.json").read_text())
    else:
        lock = freeze(args, study)
        draw(args, study, lock)
    analyze(args, study, lock)


if __name__ == "__main__":
    main()
