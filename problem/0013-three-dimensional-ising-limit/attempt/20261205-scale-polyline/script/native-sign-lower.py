# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "native-sign"
BASE = runpy.run_path(str(HERE / "native-sign-run.py"))
FORMAT = "native-octant-sign-lower/1"
BOUNDS = ("periodic", "free")
PAIRS = BASE["PAIRS"]
PARTITION = BASE["PARTITION"]
NAMES = (
    "block_sign", "face_sign", "direct_bond", "triangle_average", "two_triangle_parallel",
    "two_triangle_plus_length_three",
)
BASIS = {
    "zero_predictor": (),
    **{name: (index,) for index, name in enumerate(NAMES)},
    "stage1_signs": (0, 1),
    "stage2_add_direct_bond": (0, 1, 2),
    "stage3_add_triangles": (0, 1, 2, 3, 4),
    "stage3_with_length_three": (0, 1, 2, 3, 4, 5),
}
BETA = BASE["BETA"]


def settings(side, mode):
    return BASE["DRAWS"][side]["condition" if mode == "predict" else "audit"]


def replica(binary, boundary, side, mode, index, draws, scope):
    seed_mode = "condition" if mode == "predict" else "audit"
    seed_label = (f"{BASE['FORMAT']}:{side}:{seed_mode}:{index}" if boundary == "periodic"
                  else f"{FORMAT}:{boundary}:{side}:{seed_mode}:{index}")
    if scope:
        seed_label = f"{seed_label}:{scope}"
    seed = int.from_bytes(sha256(seed_label.encode()).digest()[:8], "big")
    folder = RAW / boundary / f"L{side}" / (f"{scope}-{mode}" if scope else mode)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"replica-{index:02d}.npz"
    metadata = {
        "format": FORMAT, "L": side, "beta": BETA, "boundary": boundary,
        "mode": mode, "replica": index, "seed": seed, "draws": asdict(draws),
    }
    if scope:
        metadata["scope"] = scope
    columns = 28 if mode == "predict" else 8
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
                str(draws.stride), mode, str(temporary), boundary,
            ], check=True)
            sample = np.fromfile(temporary, dtype="<f8").reshape(draws.kept, columns)
            if not np.all(np.isfinite(sample)):
                raise ValueError(f"invalid output for {path}")
            archive = Path(directory) / path.name
            np.savez_compressed(archive, metadata=json.dumps(metadata), sample=sample)
            archive.replace(path)
    return sample


def draw(binary, boundary, side, mode, workers, draws=None, scope=None):
    draws = draws or settings(side, mode)
    count = draws.replicas
    jobs = {workers.submit(replica, binary, boundary, side, mode, i, draws, scope): i for i in range(count)}
    result = [None] * count
    for job in as_completed(jobs):
        index = jobs[job]
        result[index] = job.result()
        if mode == "predict":
            print(f"{boundary} L{side} {scope or 'original'} shape {index:02d}", flush=True)
    return result


def build():
    binary = RAW / "native-sign-predict"
    subprocess.run([
        "c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
        str(HERE / "native-sign-sampler.cpp"), "-o", str(binary),
    ], check=True)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary


def features(sample):
    amplitude = sample[:, :4]
    scale = amplitude[:, PAIRS[0]] * amplitude[:, PAIRS[1]]
    coupling = np.zeros((len(sample), 4, 4))
    coupling[:, PAIRS[0], PAIRS[1]] = sample[:, 14:20]
    coupling[:, PAIRS[1], PAIRS[0]] = sample[:, 14:20]
    tanh = np.tanh(coupling)
    block, face = sample[:, 20:24], sample[:, 24:28]
    base = np.empty((len(sample), 6, len(NAMES)))
    base[:, :, 0] = block[:, PAIRS[0]] * block[:, PAIRS[1]]
    base[:, :, 1] = face[:, PAIRS[0]] * face[:, PAIRS[1]]
    base[:, :, 2] = scale * tanh[:, PAIRS[0], PAIRS[1]]
    for index, (i, j) in enumerate(zip(*PAIRS)):
        k, l = [site for site in range(4) if site not in (i, j)]
        indirect = []
        for site in (k, l):
            a, b = coupling[:, i, site], coupling[:, j, site]
            indirect.append(0.5 * (np.logaddexp(a + b, -a - b) - np.logaddexp(a - b, b - a)))
        direct = coupling[:, i, j]
        parallel = direct + indirect[0] + indirect[1]
        first = tanh[:, i, k] * tanh[:, k, l] * tanh[:, l, j]
        second = tanh[:, i, l] * tanh[:, l, k] * tanh[:, k, j]
        length_three = np.arctanh(np.clip(first, -1 + 1e-12, 1 - 1e-12))
        length_three += np.arctanh(np.clip(second, -1 + 1e-12, 1 - 1e-12))
        base[:, index, 3] = scale[:, index] * 0.5 * (
            np.tanh(direct + indirect[0]) + np.tanh(direct + indirect[1])
        )
        base[:, index, 4] = scale[:, index] * np.tanh(parallel)
        base[:, index, 5] = scale[:, index] * np.tanh(parallel + length_three)
    return scale * sample[:, 4:10], base


def conditional_statistics(sample):
    pairs, approximate = features(sample)
    opposite = pairs[:, PARTITION[0]] - pairs[:, PARTITION[1]]
    contrast = approximate[:, PARTITION[0], :] - approximate[:, PARTITION[1], :]
    y = np.concatenate((opposite[..., None], contrast), axis=2)
    products = np.prod(sample[:, :4], axis=1)
    a = products * sample[:, 11]
    f = products * sample[:, 10]
    return np.r_[
        a.mean(), f.mean(), pairs.mean(axis=0), (pairs**2).mean(axis=0),
        y.mean(axis=0).ravel(), (np.einsum("rpi,rpj->pij", y, y) / len(y)).ravel(),
    ]


def pooled_statistics(replicas, periodic):
    pooled = replicas.mean(axis=0)
    a, f = pooled[:2]
    means = pooled[2:8]
    squares = pooled[8:14]
    if periodic:
        means = np.full(6, means.mean())
    variance = squares - means**2
    dimension = len(NAMES) + 1
    y_mean = pooled[14:14 + 3 * dimension].reshape(3, dimension)
    y_square = pooled[14 + 3 * dimension:].reshape(3, dimension, dimension)
    if not periodic:
        y_square = y_square - y_mean[:, :, None] * y_mean[:, None, :]
    return a, f, means, variance, y_square.sum(axis=0)


def infer(training, holdout, audit, periodic):
    _, _, _, _, train = pooled_statistics(training, periodic)
    a, f, pair, variance, moments = pooled_statistics(holdout, periodic)
    audit_mean = audit.mean(axis=0)
    audit_c = audit_mean[:6] if not periodic else np.full(6, audit_mean[:6].mean())
    norm = audit_mean[7]**2
    audit_k = np.dot(audit_c[PARTITION[0]], audit_c[PARTITION[1]]) - audit_mean[6]
    reconstruction = np.dot(pair[PARTITION[0]], pair[PARTITION[1]]) - f
    cauchy = np.sqrt(variance[PARTITION[0]] * variance[PARTITION[1]]).sum()
    zero = a - variance.sum() / 2
    np.testing.assert_allclose(zero, reconstruction - moments[0, 0] / 2, atol=2e-14, rtol=0)
    values = {
        "A_over_V_squared": a / norm,
        "half_pair_variance_over_V_squared": variance.sum() / (2 * norm),
        "signed_reconstruction_over_V_squared": reconstruction / norm,
        "cauchy_lower_over_V_squared": (a - cauchy) / norm,
        "audit_K_over_V_squared": audit_k / norm,
        "audit_V": audit_mean[7],
        "conditional_minus_audit_K_over_V_squared": (reconstruction - audit_k) / norm,
    }
    slopes = {}
    for name, indices in BASIS.items():
        offsets = np.array(indices, dtype=int) + 1
        blocks = np.ix_(offsets, offsets)
        if len(offsets):
            beta = np.linalg.lstsq(train[blocks], train[offsets, 0], rcond=1e-10)[0]
        else:
            beta = np.empty(0)
        reward = moments[0, offsets] @ beta - 0.5 * beta @ moments[blocks] @ beta
        residual = moments[0, 0] - 2 * moments[0, offsets] @ beta + beta @ moments[blocks] @ beta
        lower = zero + reward
        np.testing.assert_allclose(lower, reconstruction - residual / 2, atol=5e-13, rtol=0)
        values[f"{name}_lower"] = lower / norm
        values[f"{name}_reward"] = reward / norm
        values[f"{name}_difference_R2"] = 1 - residual / moments[0, 0]
        slopes[name] = dict(zip((NAMES[i] for i in indices), beta.tolist()))
    return values, slopes


def jackknife(strata, periodic):
    point, slopes = infer(*strata, periodic)
    variance = np.zeros(len(point))
    for i, group in enumerate(strata):
        deleted = []
        for r in range(len(group)):
            reduced = strata[:i] + [np.delete(group, r, axis=0)] + strata[i + 1:]
            value, _ = infer(*reduced, periodic)
            deleted.append(list(value.values()))
        deleted = np.asarray(deleted)
        variance += (len(group) - 1) * np.mean((deleted - deleted.mean(axis=0))**2, axis=0)
    estimates = {
        key: {"value": float(value), "se": float(error)}
        for (key, value), error in zip(point.items(), np.sqrt(variance))
    }
    lower = {
        name: {
            **estimates[f"{name}_lower"],
            "approximate_one_sided_95": estimates[f"{name}_lower"]["value"]
                                        - 1.895 * estimates[f"{name}_lower"]["se"],
            "reward": estimates[f"{name}_reward"],
            "difference_R2": estimates[f"{name}_difference_R2"],
            "training_weights": slopes[name],
        }
        for name in BASIS
    }
    return {key: estimates[key] for key in list(point)[:7]}, lower


def analyze(boundary, side, samples, audits):
    features = np.stack([conditional_statistics(sample) for sample in samples])
    audit = np.stack([draws.mean(axis=0) for draws in audits])
    split = len(features) // 2
    baseline, bounds = jackknife([features[:split], features[split:], audit], boundary == "periodic")
    report = {
        "boundary": boundary, "L": side, "draws": {mode: asdict(settings(side, mode))
                                                     for mode in ("predict", "audit-pairs")},
        "training_replicas": list(range(split)),
        "holdout_replicas": list(range(split, len(features))),
        "baseline": baseline,
        "predictors": bounds,
    }
    path = RAW / boundary / f"L{side}" / "lower-summary.json"
    BASE["save"](path, report)
    print(f"{boundary} L{side}", json.dumps({name: [round(row["value"], 6), round(row["se"], 6)]
                                           for name, row in bounds.items()}), flush=True)


def confirm_free_eight(binary, workers):
    draws = BASE["Draws"](16, 1536, 384, 32)
    audit_draws = settings(8, "audit-pairs")
    scope = "confirmation"
    samples = draw(binary, "free", 8, "predict", workers, draws, scope)
    audits = draw(binary, "free", 8, "audit-pairs", workers, audit_draws, scope)
    training_paths = [RAW / "free" / "L8" / "predict" / f"replica-{i:02d}.npz" for i in range(8)]
    training = []
    for path in training_paths:
        with np.load(path, allow_pickle=False) as data:
            training.append(conditional_statistics(data["sample"]))
    holdout = np.stack([conditional_statistics(sample) for sample in samples])
    audit = np.stack([sample.mean(axis=0) for sample in audits])
    baseline, bounds = jackknife([np.stack(training), holdout, audit], False)
    primary = "two_triangle_parallel"
    BASE["save"](RAW / "free" / "L8" / "confirmation-summary.json", {
        "primary_predictor": primary,
        "secondary_predictor": "stage3_with_length_three",
        "training_source": "original free L8 replicas 00–07",
        "independent_confirmatory_draws": asdict(draws),
        "independent_native_audit_draws": asdict(audit_draws),
        "baseline": baseline,
        "predictors": bounds,
    })
    print("free L8 confirmation", json.dumps(bounds[primary]), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, choices=(4, 8), nargs="+", default=(4, 8))
    parser.add_argument("--boundary", choices=BOUNDS, nargs="+", default=BOUNDS)
    parser.add_argument("--confirm-free8", action="store_true")
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    binary = build()
    with ThreadPoolExecutor(max_workers=2) as workers:
        if args.confirm_free8:
            confirm_free_eight(binary, workers)
        else:
            for boundary in args.boundary:
                for side in sorted(set(args.side)):
                    samples = draw(binary, boundary, side, "predict", workers)
                    audits = draw(binary, boundary, side, "audit-pairs", workers)
                    analyze(boundary, side, samples, audits)
    reports = [RAW / boundary / f"L{side}" / "lower-summary.json"
               for boundary in BOUNDS for side in (4, 8)]
    confirmation = RAW / "free" / "L8" / "confirmation-summary.json"
    BASE["save"](HERE.parent / "output" / "native-sign-lower.json", {
        "format": FORMAT,
        "identity": "A - half of the sum of pair variances + sum over partitions [Cov(D,h)-Var(h)/2]",
        "periodic_pooling": "pool all six pair means; D and every predictor are antisymmetric and centered by symmetry",
        "free_centering": "retain all six pair means and center each opposite-edge difference and its predictors separately",
        "triangle_parallel": "exact pair correlation of the graph of the two adjacent triangles sharing the queried edge",
        "training": "fit all frozen coefficients on replicas 00–07; compute lower endpoints on independent replicas 08–15",
        "uncertainty": "stratified delete-one-chain jackknife with predictor refit; illustrative one-sided t7 multiplier",
        "case": [json.loads(path.read_text()) for path in reports if path.exists()],
        "free_L8_confirmation": json.loads(confirmation.read_text()) if confirmation.exists() else None,
    })


if __name__ == "__main__":
    main()
