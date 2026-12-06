# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, asdict
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-quantile"
BASE = runpy.run_path(str(HERE / "rank-cap-run.py"))
FORMAT = "rank-quantile-threshold/1"
FIELDS = (
    "native_x", "zero_x", "one_x", "median_x", "root_base_x", "root_old_x",
    "base_bit", "base_bit_x", "capped_bit", "capped_bit_x", "raw_root_covariance",
    "child_threshold", "root_threshold", "child_probe_rank", "root_probe_rank",
    "zero_child_rank", "one_child_rank", "median_child_rank",
    "zero_root_rank", "one_root_rank", "base_root_rank", "old_root_rank", "median_root_rank",
    "old_root_bit_on_base", "median_reuses_first", "old_reuses_first",
    "zero_child_trials", "zero_child_calls", "zero_root_trials", "zero_root_calls",
    "one_child_trials", "one_child_calls", "one_root_trials", "one_root_calls",
    "median_child_trials", "median_child_calls", "median_root_trials", "median_root_calls",
    "past_horizon", "interface_count",
)
INDEX = {x: i for i, x in enumerate(FIELDS)}
ARMS = ("zero", "one", "median")
BOUNDARIES = ("torus", "free")


@dataclass(frozen=True)
class Draws:
    replicas: int
    burn: int
    kept: int


def build():
    source = HERE / "rank-quantile.cpp"
    native = HERE / "rank-glue.cpp"
    digest = sha256(source.read_bytes() + native.read_bytes()).hexdigest()
    binary = RAW / f"rank-quantile-{digest[:16]}"
    if not binary.exists():
        subprocess.run([
            "c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
            str(source), "-o", str(binary),
        ], check=True)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary, digest


def validate(sample, count):
    if sample.shape != (count, len(FIELDS)) or not np.all(np.isfinite(sample)):
        raise ValueError("invalid binary rank-quantile sample")
    for field in ("base_bit", "capped_bit", "old_root_bit_on_base", "median_reuses_first", "old_reuses_first"):
        if np.any(~np.isin(sample[:, INDEX[field]], (0, 0.5, 1))):
            raise ValueError("expected an average of two root indicators")
    for model in ARMS:
        for level in ("child", "root"):
            if np.any(sample[:, INDEX[f"{model}_{level}_trials"]] < sample[:, INDEX[f"{model}_{level}_calls"]]):
                raise ValueError("a rejection sampler accepted more proposals than it made")
        if not np.all(sample[:, INDEX[f"{model}_root_calls"]] == (2 if model == "median" else 1)):
            raise ValueError("wrong number of independent root draws")
    if np.any(sample[:, INDEX["root_threshold"]] < 1) or np.any(sample[:, INDEX["child_threshold"]] < 1):
        raise ValueError("invalid frozen threshold")
    if np.any(sample[:, INDEX["base_bit_x"]] > sample[:, INDEX["root_base_x"]]) or np.any(
        sample[:, INDEX["capped_bit_x"]] > sample[:, INDEX["median_x"]]
    ):
        raise ValueError("bit weighting increased mass rather than retaining a subset")


def replicate(binary, digest, boundary, draws, i):
    folder = RAW / boundary / "L8"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"replica-{i:02d}-{draws.kept}-{draws.burn}-{digest[:12]}.npz"
    seeds = [
        int.from_bytes(sha256(f"{FORMAT}:{boundary}:L8:{i}:{k}".encode()).digest()[:8], "big")
        for k in range(10)
    ]
    meta = {
        "format": FORMAT, "boundary": boundary, "side": 8, "replica": i,
        "seeds": seeds, "draws": asdict(draws), "source_digest": digest,
        "seed_order": ["native-a", "native-b", "native-c", "native-d", "calibration",
                       "first_matched_root", "second_matched_root", "zero", "saturated_one", "native_FK"],
    }
    if path.exists():
        with np.load(path, allow_pickle=False) as d:
            if json.loads(d["metadata"].item()) != meta:
                raise ValueError(f"cached settings differ in {path}")
            sample = d["sample"]
    else:
        with TemporaryDirectory(prefix=".replica-", dir=folder) as temp:
            raw = Path(temp) / "samples.bin"
            subprocess.run([str(a) for a in (
                binary, 8, boundary, *seeds, draws.burn, draws.kept, raw,
            )], check=True)
            sample = np.fromfile(raw, dtype="<f8").reshape(draws.kept, len(FIELDS))
            validate(sample, draws.kept)
            output = Path(temp) / path.name
            np.savez_compressed(output, sample=sample, metadata=json.dumps(meta))
            output.replace(path)
    validate(sample, draws.kept)
    return sample


def ratio(a, b):
    return a / b if b else float("nan")


def estimate(replicas, audit):
    x = dict(zip(FIELDS, replicas.mean(axis=0)))
    reference = audit.mean(axis=0)
    v = reference[7]
    scale = 4 / v**2
    exact_native = (sum(reference[i] * reference[5-i] for i in range(3)) - reference[6]) / v**2
    p = x["base_bit"]
    p_x = ratio(x["base_bit_x"], x["root_base_x"])
    p_prime = x["capped_bit"]
    p_prime_x = ratio(x["capped_bit_x"], x["median_x"])
    report = {
        "native_V": v,
        "independent_native_K_over_V_squared": exact_native,
        "native_witness_over_V_squared": scale * x["native_x"],
        "fixed_zero_K_over_V_squared": scale * x["zero_x"],
        "saturated_one_K_over_V_squared": scale * x["one_x"],
        "median_threshold_K_over_V_squared": scale * x["median_x"],
        "root_unweighted_on_median_children_K_over_V_squared": scale * x["root_base_x"],
        "root_saturated_on_median_children_K_over_V_squared": scale * x["root_old_x"],
        "paired_saturated_one_minus_zero": scale * (x["one_x"] - x["zero_x"]),
        "paired_median_minus_zero": scale * (x["median_x"] - x["zero_x"]),
        "paired_median_minus_saturated_one": scale * (x["median_x"] - x["one_x"]),
        "paired_median_root_gain_over_unweighted_root": scale * (x["median_x"] - x["root_base_x"]),
        "paired_median_root_gain_over_saturated_root": scale * (x["median_x"] - x["root_old_x"]),
        "median_root_gain_relative_to_base": ratio(x["median_x"] - x["root_base_x"], x["root_base_x"]),
        "root_indicator_unsourced_before": p,
        "root_indicator_source_weighted_before": p_x,
        "root_indicator_source_enrichment_before": p_x - p,
        "root_indicator_unsourced_after": p_prime,
        "root_indicator_source_weighted_after": p_prime_x,
        "root_indicator_source_enrichment_after": p_prime_x - p_prime,
        "root_indicator_unscaled_conditional_covariance": x["raw_root_covariance"],
        "root_indicator_covariance_over_V_squared_without_root_denominator": scale * x["raw_root_covariance"],
        "expected_root_acceptance_from_proposal_indicator": (1 + p) / 2,
        "actual_first_root_acceptance": x["median_reuses_first"],
        "old_root_saturates_frequency_on_same_children": x["old_root_bit_on_base"],
        "old_root_first_acceptance": x["old_reuses_first"],
        "paired_median_root_D_gain": x["median_root_rank"] - x["base_root_rank"],
    }
    for name in ("child_threshold", "root_threshold", "child_probe_rank", "root_probe_rank",
                 "zero_child_rank", "one_child_rank", "median_child_rank",
                 "zero_root_rank", "one_root_rank", "base_root_rank", "old_root_rank", "median_root_rank"):
        report[name] = x[name]
    for model in ARMS:
        for level in ("child", "root"):
            report[f"{model}_{level}_acceptance"] = ratio(
                x[f"{model}_{level}_calls"], x[f"{model}_{level}_trials"]
            )
    return report


def jackknife(rows, audit):
    values = estimate(rows, audit)
    variance = np.zeros(len(values))
    for group, is_trial in ((rows, True), (audit, False)):
        deleted = []
        for i in range(len(group)):
            remaining = np.delete(group, i, axis=0)
            args = (remaining, audit) if is_trial else (rows, remaining)
            deleted.append(list(estimate(*args).values()))
        deleted = np.array(deleted)
        variance += (len(group)-1) * np.mean((deleted - deleted.mean(axis=0))**2, axis=0)
    return {key: {
        "value": float(value) if np.isfinite(value) else None,
        "se": float(error) if np.isfinite(error) else None,
    } for (key, value), error in zip(values.items(), np.sqrt(variance))}


def exact_threshold_toy():
    probabilities = (Fraction(1, 4), Fraction(1, 2), Fraction(1, 4))
    bare = probabilities[2]
    answer = {}
    for threshold in (1, 2):
        masses = [p * 2**(d >= threshold) for d, p in enumerate(probabilities)]
        cap = masses[2] / sum(masses)
        covariance = bare * (1 - sum(probabilities[threshold:]))
        normalized = covariance / (1 + sum(probabilities[threshold:]))
        if bare + normalized != cap:
            raise ArithmeticError("matched rejection identity failed")
        answer[str(threshold)] = {"endpoint": str(cap), "root_gain": str(normalized)}
    if answer["1"]["endpoint"] != "2/7" or answer["2"]["endpoint"] != "2/5":
        raise ArithmeticError("fixed toy probabilities are wrong")
    return {"proposal_D_masses": ["1/4", "1/2", "1/4"], "X": "1[D==2]", "bare_X": str(bare), **answer}


def summarize(samples, boundary, draws):
    audit, path = BASE["GLUE"]["_audit"](boundary, 8)
    replicas = np.stack([row.mean(axis=0) for row in samples])
    stats = jackknife(replicas, audit)
    raw = np.concatenate(samples)
    thresholds = raw[:, INDEX["root_threshold"]]
    return {
        "L": 8, "boundary": boundary, "draws": asdict(draws),
        "independent_native_audit": str(path.relative_to(HERE.parent / "output")),
        "mean_exact_local_CFTP_proposals": float(raw[:, INDEX["interface_count"]].mean()),
        "largest_CFTP_horizon": int(raw[:, INDEX["past_horizon"]].max()),
        "frozen_root_threshold_quantiles": np.quantile(thresholds, [0, .1, .5, .9, 1]).tolist(),
        "estimates": stats,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--boundary", choices=BOUNDARIES, default="torus")
    parser.add_argument("--replicas", type=int, default=12)
    parser.add_argument("--burn", type=int, default=512)
    parser.add_argument("--kept", type=int, default=768)
    args = parser.parse_args()
    if args.replicas < 2 or args.burn < 0 or args.kept < 1:
        parser.error("need at least two replicas, nonnegative burn and positive draws")
    draws = Draws(args.replicas, args.burn, args.kept)
    RAW.mkdir(parents=True, exist_ok=True)
    binary, digest = build()
    with ThreadPoolExecutor(max_workers=2) as workers:
        pending = {
            workers.submit(replicate, binary, digest, args.boundary, draws, i): i
            for i in range(draws.replicas)
        }
        data = [None] * draws.replicas
        for job in as_completed(pending):
            data[pending[job]] = job.result()
            print(f"L8 {args.boundary} replica {pending[job]:02d} ready", flush=True)
    case = summarize(data, args.boundary, draws)
    destination = HERE.parent / "output" / "rank-quantile-result.json"
    cases = {}
    if destination.exists():
        saved = json.loads(destination.read_text())
        if saved["format"] == FORMAT:
            cases = {x["boundary"]: x for x in saved["cases"]}
    cases[args.boundary] = case
    BASE["write"](destination, {
        "format": FORMAT,
        "threshold": "five proposals per parent from its already frozen median-threshold descendants and exact interface law; freeze max(1, median D)",
        "bit": "2 raised to 1[D >= frozen threshold], with at most two expected attempts at each parent invocation",
        "one_sidedness": "D - 1[D>=m] is nondecreasing for every fixed integer m>=1",
        "controls": "same native amplitude draws for all-zero, every parent threshold one, and recursive median thresholds",
        "matched_roots": "two independent complete root proposals per amplitude on identical frozen median descendants; each is coupled to the exact median and saturated root rejection draws",
        "root_probabilities": "pooled outer-r no-source and globally X-weighted root indicator probabilities; root gain uses exact rejection-normalized samples conditional on each amplitude r",
        "raw_covariance": "two independent proposals give unbiased conditional covariance averaged over r; its sensitivity column omits 1+P_r(I) and only divides by native V squared",
        "uncertainty": "whole-replica jackknife plus disjoint native audit uncertainty for normalized estimates",
        "exact_toy": exact_threshold_toy(),
        "cases": [cases[key] for key in sorted(cases)],
    })
    for key in (
        "fixed_zero_K_over_V_squared", "saturated_one_K_over_V_squared", "median_threshold_K_over_V_squared",
        "paired_median_minus_saturated_one", "paired_median_root_gain_over_unweighted_root",
        "root_indicator_unsourced_before", "root_indicator_source_weighted_before",
    ):
        print(key, case["estimates"][key])


if __name__ == "__main__":
    main()
