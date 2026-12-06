# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Fixed-budget L16 torus experiment for a recursively inherited median-rank bit."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-quantile-large"
BASE = runpy.run_path(str(HERE / "hadamard-contact-run.py"))
FORMAT = "rank-quantile-large/1"
REPLICAS, BURN, KEPT = 12, 768, 320
FIELDS = (
    "base_x", "median_x", "saturated_x", "base_bit", "base_bit_x", "median_bit", "median_bit_x",
    "raw_covariance", "threshold4", "threshold8", "threshold16", "probe4", "probe8", "probe16",
    "base_d4", "base_d8", "base_d16", "median_d4", "median_d8", "median_d16",
    "median_first_acceptance", "old_saturation", "trials4", "calls4", "trials8", "calls8",
    "trials16", "calls16", "max_horizon", "interfaces", "sparse_calls", "sparse_rows", "sparse_core",
)
INDEX = {field: i for i, field in enumerate(FIELDS)}


def build():
    source = HERE / "rank-quantile-large.cpp"
    include = HERE / "rank-glue.cpp"
    digest = sha256(source.read_bytes() + include.read_bytes()).hexdigest()
    binary = RAW / f"rank-quantile-large-{digest[:16]}"
    if not binary.exists():
        subprocess.run([
            "c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
            str(source), "-o", str(binary),
        ], check=True)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary, digest


def validate(data):
    if data.shape != (KEPT, len(FIELDS)) or not np.all(np.isfinite(data)):
        raise ValueError("nonfinite or malformed rank sample")
    for field in ("base_bit", "median_bit", "median_first_acceptance", "old_saturation"):
        if np.any(~np.isin(data[:, INDEX[field]], (0, 0.5, 1))):
            raise ValueError("malformed average of two root indicators")
    if np.any(data[:, INDEX["threshold16"]] < 1) or np.any(data[:, INDEX["calls16"]] != 2):
        raise ValueError("missing root threshold or root draw")
    for level in (4, 8, 16):
        if np.any(data[:, INDEX[f"calls{level}"]] > data[:, INDEX[f"trials{level}"]]):
            raise ValueError("inconsistent rejection counts")
    if np.any(data[:, INDEX["base_bit_x"]] > data[:, INDEX["base_x"]]) or np.any(
        data[:, INDEX["median_bit_x"]] > data[:, INDEX["median_x"]]
    ):
        raise ValueError("indicator-weighted mass exceeds full mass")
    if np.any(data[:, INDEX["sparse_core"]] > data[:, INDEX["sparse_rows"]]):
        raise ValueError("contracted rank accounting is invalid")


def chain(binary, digest, i):
    seeds = [int.from_bytes(sha256(f"{FORMAT}:L16:torus:{i}:{role}".encode()).digest()[:8], "big")
             for role in range(7)]
    meta = {
        "format": FORMAT, "side": 16, "boundary": "torus", "replica": i,
        "burn": BURN, "kept": KEPT, "digest": digest, "seeds": seeds,
        "seed_order": ["native_T", "native_U", "native_V", "native_W", "calibration",
                       "first_matched_root", "second_matched_root"],
    }
    destination = RAW / f"replica-{i:02d}.npz"
    if destination.exists():
        with np.load(destination, allow_pickle=False) as archive:
            if json.loads(archive["metadata"].item()) != meta:
                raise ValueError(f"immutable settings differ in {destination}")
            data = archive["sample"]
    else:
        with TemporaryDirectory(prefix=".replica-", dir=RAW) as temp:
            incoming = Path(temp) / "samples.bin"
            subprocess.run([str(value) for value in (binary, "torus", *seeds, BURN, KEPT, incoming)], check=True)
            data = np.fromfile(incoming, dtype="<f8").reshape(KEPT, len(FIELDS))
            validate(data)
            path = Path(temp) / destination.name
            np.savez_compressed(path, sample=data, metadata=json.dumps(meta))
            path.replace(destination)
    validate(data)
    return data


def ratio(a, b):
    return a / b if b else np.nan


def estimate(replicas, audit):
    x = dict(zip((*FIELDS, "proposal_square", "median_square", "proposal_positive", "median_positive"),
                 replicas.mean(axis=0)))
    native = audit.mean(axis=0)
    v = native[7]
    scale = 4 / v**2
    c = native[:6].mean()
    p = x["base_bit"]
    px = ratio(x["base_bit_x"], x["base_x"])
    alt_p = x["median_bit"]
    alt_px = ratio(x["median_bit_x"], x["median_x"])
    a = {
        "native_V": v,
        "independent_native_K_over_V_squared": (3*c*c - native[6]) / v**2,
        "unweighted_root_K_over_V_squared": scale * x["base_x"],
        "median_root_K_over_V_squared": scale * x["median_x"],
        "saturated_root_K_over_V_squared": scale * x["saturated_x"],
        "paired_root_gain_over_unweighted_over_V_squared": scale * (x["median_x"] - x["base_x"]),
        "paired_root_gain_over_saturated_over_V_squared": scale * (x["median_x"] - x["saturated_x"]),
        "relative_root_gain_over_unweighted": ratio(x["median_x"] - x["base_x"], x["base_x"]),
        "proposal_bit_unsourced": p,
        "proposal_bit_X_weighted": px,
        "proposal_bit_X_weighted_minus_unsourced": px - p,
        "accepted_bit_unsourced": alt_p,
        "accepted_bit_X_weighted": alt_px,
        "unscaled_sensitivity_over_native_V_squared": x["raw_covariance"] * scale,
        "scalar_rank_gain_at_root": x["median_d16"] - x["base_d16"],
        "median_first_root_acceptance": x["median_first_acceptance"],
        "saturated_bit_probability_on_median_children": x["old_saturation"],
        "proposal_weight_ess_fraction": ratio(x["base_x"]**2, x["proposal_square"]),
        "median_weight_ess_fraction": ratio(x["median_x"]**2, x["median_square"]),
        "positive_amplitude_draw_fraction_unweighted": x["proposal_positive"],
        "positive_amplitude_draw_fraction_median": x["median_positive"],
        "mean_sparse_rank_calls": x["sparse_calls"],
        "fraction_sparse_corner_rows_after_peeling": ratio(x["sparse_core"], x["sparse_rows"]),
    }
    for level in (4, 8, 16):
        for field in ("threshold", "probe", "base_d", "median_d"):
            name = f"{field}{level}"
            a[name] = x[name]
        a[f"acceptance{level}"] = x[f"calls{level}"] / x[f"trials{level}"]
    return a


def summarize(raw):
    audit = BASE["independent_audit"]("torus", 16)
    rows = np.array([np.r_[
        sample.mean(axis=0), np.mean(sample[:, 0]**2), np.mean(sample[:, 1]**2),
        np.mean(sample[:, 0] > 0), np.mean(sample[:, 1] > 0),
    ] for sample in raw])
    value = estimate(rows, audit)
    variance = np.zeros(len(value))
    for group, is_experiment in ((rows, True), (audit, False)):
        deleted = []
        for i in range(len(group)):
            rest = np.delete(group, i, axis=0)
            strata = (rest, audit) if is_experiment else (rows, rest)
            deleted.append(list(estimate(*strata).values()))
        deleted = np.array(deleted)
        variance += (len(group) - 1) * np.mean((deleted - deleted.mean(axis=0))**2, axis=0)
    calls = rows[:, INDEX["calls16"]].sum() * KEPT
    trials = rows[:, INDEX["trials16"]].sum() * KEPT
    return {
        "format": FORMAT,
        "L": 16, "boundary": "torus",
        "frozen_run": {"replicas": REPLICAS, "burn_each": BURN, "kept_each": KEPT,
                       "calibration_proposals_per_nonleaf": 3, "matched_root_starts_each": 2},
        "comparison": "same freshly generated descendants with frozen width-4 and width-8 median bits in all three root arms",
        "law": "three independent calibration proposals freeze max(1, median D) at every parent; each complete subtree is independently proposed and retained with probability (1+1[D>=m])/2",
        "rank": "successful colored DSU joins plus rank of contracted corner rows minus original corner count; degree-one peel then sparse elimination",
        "normalization": "each root is normalized by its own rejection law at fixed amplitude; separate covariance diagnostic omits the local denominator",
        "uncertainty": "whole-replica delete-one jackknife, with independent native audit variance",
        "reference_native_audit_replicas": len(audit),
        "positive_amplitude_draws": {
            "unweighted_root": sum(int(np.count_nonzero(row[:, 0])) for row in raw),
            "median_root": sum(int(np.count_nonzero(row[:, 1])) for row in raw),
        },
        "root_attempts_and_accepted": [int(trials), int(calls)],
        "largest_cftp_horizon": max(int(sample[:, INDEX["max_horizon"]].max()) for sample in raw),
        "frozen_root_threshold_quantiles": np.quantile(
            np.concatenate([sample[:, INDEX["threshold16"]] for sample in raw]), [0, .1, .5, .9, 1]
        ).tolist(),
        "estimates": {
            key: {"value": float(x) if np.isfinite(x) else None, "se": float(se) if np.isfinite(se) else None}
            for (key, x), se in zip(value.items(), np.sqrt(variance))
        },
    }


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    binary, digest = build()
    raw = [None] * REPLICAS
    with ThreadPoolExecutor(max_workers=2) as worker:
        jobs = {worker.submit(chain, binary, digest, i): i for i in range(REPLICAS)}
        for job in as_completed(jobs):
            raw[jobs[job]] = job.result()
            print(f"L16 torus replica {jobs[job]:02d} ready", flush=True)
    result = summarize(raw)
    BASE["save"](HERE.parent / "output" / "rank-quantile-large-result.json", result)
    for field in ("unweighted_root_K_over_V_squared", "median_root_K_over_V_squared",
                  "paired_root_gain_over_unweighted_over_V_squared", "proposal_bit_unsourced",
                  "proposal_bit_X_weighted", "threshold16"):
        print(field, result["estimates"][field], flush=True)


if __name__ == "__main__":
    main()
