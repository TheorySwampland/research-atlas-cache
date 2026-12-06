# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "native-sign"
FORMAT = "native-octant-sign/1"
BETA = 0.221654626
PAIRS = np.triu_indices(4, 1)
PARTITION = (np.array([0, 1, 2]), np.array([5, 4, 3]))
PARTITION_NAMES = ("01|23", "02|13", "03|12")
PAIR_NAMES = ("01", "02", "03", "12", "13", "23")


@dataclass(frozen=True)
class Draws:
    replicas: int
    burn: int
    kept: int
    stride: int


DRAWS = {
    4: {"condition": Draws(16, 1024, 16_384, 2), "audit": Draws(12, 1024, 32_768, 2)},
    8: {"condition": Draws(16, 1536, 128, 32), "audit": Draws(12, 1024, 8_192, 1)},
}


def save(path, data):
    pending = path.with_suffix(".pending")
    pending.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")
    pending.replace(path)


def build():
    binary = RAW / "native-sign-sampler"
    subprocess.run([
        "c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
        str(HERE / "native-sign-sampler.cpp"), "-o", str(binary),
    ], check=True)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary


def replica(binary, side, mode, draws, index):
    seed = int.from_bytes(sha256(f"{FORMAT}:{side}:{mode}:{index}".encode()).digest()[:8], "big")
    folder = RAW / f"L{side}" / mode
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"replica-{index:02d}.npz"
    metadata = {
        "format": FORMAT, "L": side, "beta": BETA, "mode": mode,
        "replica": index, "seed": seed, "settings": asdict(draws),
    }
    if path.exists():
        with np.load(path, allow_pickle=False) as saved:
            if json.loads(saved["metadata"].item()) != metadata:
                raise ValueError(f"cached replica has different settings: {path}")
            sample = saved["sample"]
    else:
        with TemporaryDirectory(prefix=".replica-", dir=folder) as directory:
            temporary = Path(directory) / "sample.bin"
            subprocess.run([
                str(binary), str(side), str(seed), str(draws.burn), str(draws.kept),
                str(draws.stride), mode, str(temporary),
            ], check=True)
            columns = 14 if mode == "condition" else 3
            sample = np.fromfile(temporary, dtype="<f8").reshape(draws.kept, columns)
            if not np.all(np.isfinite(sample)):
                raise ValueError(f"invalid output for {path}")
            archive = Path(directory) / path.name
            np.savez_compressed(archive, metadata=json.dumps(metadata), sample=sample)
            archive.replace(path)
    return sample


def moments(sample):
    amplitude = sample[:, :4]
    pair = amplitude[:, PAIRS[0]] * amplitude[:, PAIRS[1]] * sample[:, 4:10]
    amplitude_product = np.prod(amplitude, axis=1)
    a = amplitude_product * sample[:, 11]
    f = amplitude_product * sample[:, 10]
    np.testing.assert_allclose(a, np.sum(pair[:, PARTITION[0]] * pair[:, PARTITION[1]], axis=1) - f,
                               rtol=0, atol=2e-15)
    y = np.column_stack((pair, sample[:, 12]))
    return np.r_[a.mean(), f.mean(), y.mean(axis=0), (y.T @ y / len(y)).ravel()]


def mean_and_covariance(blocks):
    pooled = np.mean(blocks, axis=0)
    a, f = pooled[:2]
    mean = pooled[2:9]
    cov = pooled[9:].reshape(7, 7) - np.outer(mean, mean)
    return a, f, mean, cov


def estimates(training, holdout, audit):
    c_direct, f_direct, v = np.mean(audit, axis=0)
    _, _, _, train_cov = mean_and_covariance(training)
    a, f, mean, cov = mean_and_covariance(holdout)
    norm = v**2
    paired_cov = cov[PARTITION]
    pair_variance = np.diag(cov)[:6].clip(min=0)
    cauchy = np.sqrt(pair_variance[PARTITION[0]] * pair_variance[PARTITION[1]])

    # Fixed linear predictors for each pair, with slopes trained on disjoint chains.
    slope = train_cov[:6, 6] / train_cov[6, 6]
    cov_with_q = cov[:6, 6]
    explained = (
        np.outer(slope, cov_with_q) + np.outer(cov_with_q, slope)
        - np.outer(slope, slope) * cov[6, 6]
    )
    residual_cov = cov[:6, :6] - explained
    residual_variance = np.diag(residual_cov).clip(min=0)
    residual_cauchy = np.sqrt(residual_variance[PARTITION[0]] * residual_variance[PARTITION[1]])
    corrected_cost = explained[PARTITION] + residual_cauchy

    k = a - paired_cov.sum()
    k_check = np.sum(mean[PARTITION[0]] * mean[PARTITION[1]]) - f
    np.testing.assert_allclose(k, k_check, rtol=0, atol=1e-14)
    direct = 3 * c_direct**2 - f_direct
    scalars = {
        "A_over_V_squared": a / norm,
        "signed_cost_over_V_squared": paired_cov.sum() / norm,
        "cauchy_cost_over_V_squared": cauchy.sum() / norm,
        "cauchy_lower_over_V_squared": (a - cauchy.sum()) / norm,
        "radial_corrected_cost_over_V_squared": corrected_cost.sum() / norm,
        "radial_corrected_lower_over_V_squared": (a - corrected_cost.sum()) / norm,
        "signed_reconstruction_over_V_squared": k / norm,
        "conditional_C": mean[:6].mean(),
        "conditional_F": f,
        "audit_C": c_direct,
        "audit_F": f_direct,
        "audit_V": v,
        "audit_K": direct,
        "audit_K_over_V_squared": direct / norm,
        "conditional_minus_audit_K_over_V_squared": (k - direct) / norm,
    }
    metrics = {
        **scalars,
        **{f"signed_cost_{p}_over_V_squared": value / norm for p, value in zip(PARTITION_NAMES, paired_cov)},
        **{f"cauchy_cost_{p}_over_V_squared": value / norm for p, value in zip(PARTITION_NAMES, cauchy)},
        **{f"radial_corrected_cost_{p}_over_V_squared": value / norm
           for p, value in zip(PARTITION_NAMES, corrected_cost)},
        **{f"radial_training_slope_{p}": value for p, value in zip(PAIR_NAMES, slope)},
    }
    return metrics.keys(), np.fromiter(metrics.values(), dtype=float)


def jackknife(strata):
    keys, point = estimates(*strata)
    variance = np.zeros_like(point)
    for i, group in enumerate(strata):
        deleted = np.stack([
            estimates(*(strata[:i] + [np.delete(group, r, axis=0)] + strata[i + 1:]))[1]
            for r in range(len(group))
        ])
        variance += (len(group) - 1) * np.mean((deleted - deleted.mean(axis=0))**2, axis=0)
    return {
        key: {"value": float(value), "se": float(error)}
        for key, value, error in zip(keys, point, np.sqrt(variance))
    }


def compute(binary, side, workers):
    observations = {}
    for mode, draws in DRAWS[side].items():
        futures = [workers.submit(replica, binary, side, mode, draws, i) for i in range(draws.replicas)]
        observations[mode] = [job.result() for job in futures]
    samples = observations["condition"]
    patterns = np.array([moments(sample) for sample in samples])
    audit = np.array([sample.mean(axis=0) for sample in observations["audit"]])
    split = len(patterns) // 2
    log4 = max(float(np.max(np.abs(sample[:, 13]))) for sample in samples)
    if log4 > 1e-12:
        raise ArithmeticError("unexpected four-body log interaction")
    report = {
        "L": side,
        "draws": {mode: asdict(draws) for mode, draws in DRAWS[side].items()},
        "training_replicas": list(range(split)),
        "holdout_replicas": list(range(split, len(patterns))),
        "conditional_log_four_body_max_abs": log4,
        "exact_L4_K_audit": 0.1393441054 if side == 4 else None,
        "estimate": jackknife([patterns[:split], patterns[split:], audit]),
    }
    save(RAW / f"L{side}-summary.json", report)
    print(f"L{side} ", json.dumps({
        key: report["estimate"][key] for key in (
            "A_over_V_squared", "signed_cost_over_V_squared", "cauchy_lower_over_V_squared",
            "radial_corrected_lower_over_V_squared", "audit_K_over_V_squared",
        )
    }), flush=True)
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, choices=tuple(DRAWS), nargs="+", default=tuple(DRAWS))
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    binary = build()
    with ThreadPoolExecutor(max_workers=2) as workers:
        for side in sorted(set(args.side)):
            compute(binary, side, workers)
    report = {
        "format": FORMAT,
        "beta": BETA,
        "block": "top octants in u=(physical+L/4) mod L, even corners 000,011,101,110",
        "conditional_integration": "exact eight-spin sum at L4; exact four-slice tensor transfer at L8",
        "radial_predictor": "conditional expectation of the square of the actual mean over the four even blocks",
        "radial_bound": "freeze separate slopes from training; retain the signed predictor covariance and use Cauchy only on residuals",
        "uncertainty": "delete one replica in each independent training, holdout, or native-audit stratum; variances add",
        "size": [json.loads((RAW / f"L{side}-summary.json").read_text())
                 for side in DRAWS if (RAW / f"L{side}-summary.json").exists()],
    }
    save(HERE.parent / "output" / "native-sign-result.json", report)


if __name__ == "__main__":
    main()
