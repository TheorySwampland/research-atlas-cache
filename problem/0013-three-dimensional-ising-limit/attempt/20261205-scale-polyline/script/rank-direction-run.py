# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Frozen-root downward, neutral and upward trials with shared exact proposals."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-direction"
BASE = runpy.run_path(str(HERE / "hadamard-contact-run.py"))
FORMAT = "rank-direction-downward-validation/1"
FIELDS = (
    "neutral_x", "down_x", "up_x", "neutral_bit", "neutral_bit_x", "down_bit", "down_bit_x",
    "up_bit", "up_bit_x", "raw_covariance", "threshold4", "threshold8", "threshold16",
    "probe4", "probe8", "probe16", "neutral_d", "down_d", "up_d", "down_first", "up_first",
    "both_first", "shared_trials", "down_trials", "up_trials", "past_horizon", "interface_draws",
    "sparse_count", "sparse_rows", "sparse_core",
)
INDEX = {name: i for i, name in enumerate(FIELDS)}
ARMS = ("neutral", "down", "up")


@dataclass(frozen=True)
class Run:
    replicas: int
    burn: int
    kept: int
    calibration_probes: int


RUNS = {16: Run(12, 768, 320, 3), 8: Run(8, 512, 256, 5)}


def build():
    code = HERE / "rank-direction.cpp"
    common = HERE / "rank-glue.cpp"
    digest = sha256(code.read_bytes() + common.read_bytes()).hexdigest()
    binary = RAW / f"rank-direction-{digest[:16]}"
    if not binary.exists():
        subprocess.run([
            "c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
            str(code), "-o", str(binary),
        ], check=True)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary, digest


def validate(data, side):
    if data.shape != (RUNS[side].kept, len(FIELDS)) or not np.all(np.isfinite(data)):
        raise ValueError("invalid paired direction record")
    for name in (*[f"{mode}_bit" for mode in ARMS], "down_first", "up_first", "both_first"):
        if np.any(~np.isin(data[:, INDEX[name]], (0, 0.5, 1))):
            raise ValueError("root diagnostic must average two indicators")
    np.testing.assert_array_equal(
        data[:, INDEX["down_first"]] + data[:, INDEX["up_first"]] - data[:, INDEX["both_first"]], 1,
    )
    np.testing.assert_array_equal(
        data[:, INDEX["shared_trials"]], data[:, INDEX["down_trials"]] + data[:, INDEX["up_trials"]] - 1,
    )
    if np.any(data[:, INDEX["shared_trials"]] < data[:, INDEX["down_trials"]]) or np.any(
        data[:, INDEX["shared_trials"]] < data[:, INDEX["up_trials"]]
    ):
        raise ValueError("acceptance cannot occur after the shared stream terminates")
    for mode in ARMS:
        if np.any(data[:, INDEX[f"{mode}_bit_x"]] > data[:, INDEX[f"{mode}_x"]]):
            raise ValueError("subset source mass exceeds unconditional source mass")
    if np.any(data[:, INDEX[f"threshold{side}"]] < 1):
        raise ValueError("root threshold not frozen")


def replicate(binary, digest, side, index):
    settings = RUNS[side]
    seeds = [
        int.from_bytes(sha256(f"{FORMAT}:L{side}:torus:{index}:{role}".encode()).digest()[:8], "big")
        for role in range(7)
    ]
    folder = RAW / f"L{side}"
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / f"replica-{index:02d}.npz"
    metadata = {
        "format": FORMAT, "L": side, "boundary": "torus", "replica": index, "sampler_sha256": digest,
        "seeds": seeds, "run": asdict(settings),
        "seed_order": ["native_T", "native_U", "native_V", "native_W", "calibration",
                       "first_matched_root", "second_matched_root"],
    }
    if destination.exists():
        with np.load(destination, allow_pickle=False) as archive:
            if json.loads(archive["metadata"].item()) != metadata:
                raise ValueError(f"cache mismatch in {destination}")
            draws = archive["sample"]
    else:
        with TemporaryDirectory(prefix=".replica-", dir=folder) as directory:
            source = Path(directory) / "draw.bin"
            subprocess.run([str(arg) for arg in (
                binary, side, *seeds, settings.burn, settings.kept, source,
            )], check=True)
            draws = np.fromfile(source, dtype="<f8").reshape(settings.kept, len(FIELDS))
            validate(draws, side)
            pending = Path(directory) / destination.name
            np.savez_compressed(pending, sample=draws, metadata=json.dumps(metadata))
            pending.replace(destination)
    validate(draws, side)
    return draws


def ratio(a, b):
    return a/b if b else np.nan


def estimate(rows, audit, side):
    extra = tuple(f"{arm}_{moment}" for arm in ARMS for moment in ("square", "positive"))
    x = dict(zip(FIELDS + extra, rows.mean(axis=0)))
    reference = audit.mean(axis=0)
    v = reference[7]
    factor = 4 / v**2
    full = (3 * reference[:6].mean()**2 - reference[6]) / v**2
    value = {
        "native_V": v,
        "independent_native_K_over_V_squared": full,
        **{f"{arm}_root_K_over_V_squared": factor * x[f"{arm}_x"] for arm in ARMS},
        "paired_down_minus_neutral_K_over_V_squared": factor * (x["down_x"] - x["neutral_x"]),
        "paired_up_minus_neutral_K_over_V_squared": factor * (x["up_x"] - x["neutral_x"]),
        "paired_down_minus_up_K_over_V_squared": factor * (x["down_x"] - x["up_x"]),
        "down_minus_neutral_relative": ratio(x["down_x"] - x["neutral_x"], x["neutral_x"]),
        "up_minus_neutral_relative": ratio(x["up_x"] - x["neutral_x"], x["neutral_x"]),
        "unscaled_conditional_covariance_in_K_units": factor * x["raw_covariance"],
        "proposal_X_weighted_minus_unsourced_bit_frequency": (
            ratio(x["neutral_bit_x"], x["neutral_x"]) - x["neutral_bit"]
        ),
        "paired_rank_change_down": x["down_d"] - x["neutral_d"],
        "paired_rank_change_up": x["up_d"] - x["neutral_d"],
        "shared_root_proposals_per_matched_start": x["shared_trials"],
        "both_arms_accept_first_probability": x["both_first"],
        "fraction_sparse_rows_after_degree_one_peel": ratio(x["sparse_core"], x["sparse_rows"]),
    }
    for arm in ARMS:
        value[f"{arm}_bit_unsourced"] = x[f"{arm}_bit"]
        value[f"{arm}_bit_X_weighted"] = ratio(x[f"{arm}_bit_x"], x[f"{arm}_x"])
        value[f"{arm}_mean_root_D"] = x[f"{arm}_d"]
        value[f"{arm}_weight_ess_fraction"] = ratio(x[f"{arm}_x"]**2, x[f"{arm}_square"])
        value[f"{arm}_positive_amplitude_fraction"] = x[f"{arm}_positive"]
    for arm in ("down", "up"):
        value[f"{arm}_first_acceptance"] = x[f"{arm}_first"]
        value[f"{arm}_root_proposals_per_acceptance"] = x[f"{arm}_trials"]
    for child in (4, 8, 16):
        if child <= side:
            value[f"mean_threshold_width_{child}"] = x[f"threshold{child}"]
            value[f"mean_calibration_D_width_{child}"] = x[f"probe{child}"]
    return value


def summaries(samples, side):
    audit = BASE["independent_audit"]("torus", side)
    conditional_rows = []
    for sample in samples:
        extra = [
            moment
            for mode in ARMS
            for moment in (np.mean(sample[:, INDEX[f"{mode}_x"]]**2), np.mean(sample[:, INDEX[f"{mode}_x"]] > 0))
        ]
        conditional_rows.append(np.r_[sample.mean(axis=0), extra])
    rows = np.stack(conditional_rows)
    full = estimate(rows, audit, side)
    variance = np.zeros(len(full))
    for stratum, is_trial in ((rows, True), (audit, False)):
        deleted = []
        for i in range(len(stratum)):
            kept = np.delete(stratum, i, axis=0)
            args = (kept, audit) if is_trial else (rows, kept)
            deleted.append(list(estimate(*args, side).values()))
        deleted = np.array(deleted)
        variance += (len(stratum) - 1) * np.mean((deleted - deleted.mean(axis=0))**2, axis=0)
    values = {
        field: {"value": float(value) if np.isfinite(value) else None,
                "se": float(se) if np.isfinite(se) else None}
        for (field, value), se in zip(full.items(), np.sqrt(variance))
    }
    thresholds = np.concatenate([row[:, INDEX[f"threshold{side}"]] for row in samples])
    return {
        "L": side, "boundary": "torus", "run": asdict(RUNS[side]),
        "largest_cftp_horizon": int(max(row[:, INDEX["past_horizon"]].max() for row in samples)),
        "root_threshold_quantiles_p0_p10_p50_p90_p100": np.quantile(thresholds, [0, .1, .5, .9, 1]).tolist(),
        "heldout_positive_amplitude_draws": {
            arm: int(sum(np.count_nonzero(row[:, INDEX[f"{arm}_x"]]) for row in samples)) for arm in ARMS
        },
        "estimates": values,
    }


def exact_toy():
    p = Fraction(1, 2)
    x = (3, 1)
    baseline = sum(x) * p
    ext = p * x[1] / baseline
    down = sum(x[i] * p / 2**i for i in range(2)) / (p + p/2)
    up = sum(x[i] * p * 2**i for i in range(2)) / (p + 2*p)
    if down / baseline != (2 - ext) / (2 - p) or up / baseline != (1 + ext) / (1 + p):
        raise ArithmeticError("exact root-tilt identity fails")
    return {"I_probability": str(p), "X_weighted_I_probability": str(ext),
            "down_over_neutral": str(down/baseline), "up_over_neutral": str(up/baseline)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", choices=tuple(RUNS), nargs="+", type=int, default=tuple(RUNS))
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    binary, digest = build()
    destination = HERE.parent / "output" / "rank-direction-result.json"
    cases = {}
    if destination.exists():
        saved = json.loads(destination.read_text())
        if saved["format"] == FORMAT:
            cases = {case["L"]: case for case in saved["cases"]}
    with ThreadPoolExecutor(max_workers=2) as workers:
        for side in args.side:
            jobs = {
                workers.submit(replicate, binary, digest, side, i): i
                for i in range(RUNS[side].replicas)
            }
            samples = [None] * len(jobs)
            for job in as_completed(jobs):
                i = jobs[job]
                samples[i] = job.result()
                print(f"L{side} replica {i:02d} ready", flush=True)
            case = summaries(samples, side)
            cases[side] = case
            BASE["save"](destination, {
                "format": FORMAT,
                "primary_test": "L16 downward root minus neutral, preselected from earlier positive-bit study; disjoint seed namespace",
                "L8": "smaller independent comparison using the five-probe inherited calibration used in its earlier positive-bit run",
                "law": "freeze all rank thresholds from independent calibration proposals; descendants retain the positive median bit",
                "matched_roots": "two independent starts per amplitude; neutral takes first; down accepts I=0 or heads, up accepts I=1 or heads, and any unfinished arm waits for a new complete root proposal on the same stream",
                "normalization": "exact rejection normalizes down/up separately at every fixed amplitude; no pooled-bit ratio enters effect estimates",
                "one_sidedness": "the omitted rank payment D+1[D>=m] is nondecreasing in D for the downward root",
                "diagnostic_covariance": "conditional covariance estimated from independent first proposals, reported without any per-amplitude root denominator",
                "errors": "delete one whole replica, plus independent native variance-audit error",
                "exact_toy": exact_toy(),
                "cases": [cases[key] for key in sorted(cases)],
            })
            for key in (
                "neutral_root_K_over_V_squared", "down_root_K_over_V_squared", "up_root_K_over_V_squared",
                "paired_down_minus_neutral_K_over_V_squared", "paired_up_minus_neutral_K_over_V_squared",
                "neutral_bit_unsourced", "neutral_bit_X_weighted",
            ):
                print(side, key, case["estimates"][key], flush=True)


if __name__ == "__main__":
    main()
