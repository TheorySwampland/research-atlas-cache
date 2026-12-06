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
RAW = HERE.parent / "output" / "raw" / "winding-glue"
BASE = runpy.run_path(str(HERE / "hadamard-contact-run.py"))
FORMAT = "native-hadamard-winding-glue/1"
DRAWS = {8: BASE["Draws"](12, 1024, 2048), 16: BASE["Draws"](12, 1024, 1536),
         32: BASE["Draws"](6, 384, 128)}
WIDTH = 28
CHARACTERS = np.array([[(-1)**((a & b).bit_count()) for b in range(8)] for a in range(8)])


def build():
    source = HERE / "winding-glue-sampler.cpp"
    digest = sha256(source.read_bytes()).hexdigest()
    binary = RAW / f"winding-glue-sampler-{digest[:16]}"
    if not binary.exists():
        subprocess.run([
            "c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
            str(source), "-o", str(binary),
        ], check=True)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary, digest


def sample(binary, digest, side, index):
    setting = DRAWS[side]
    directory = RAW / f"L{side}"
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / f"replica-{index:02d}.npz"
    seeds = [
        int.from_bytes(sha256(f"{FORMAT}:{side}:{index}:{i}".encode()).digest()[:8], "big")
        for i in range(5)
    ]
    meta = {
        "format": FORMAT, "L": side, "replica": index, "draws": asdict(setting),
        "sampler_sha256": digest, "seeds": seeds,
    }
    if destination.exists():
        with np.load(destination, allow_pickle=False) as archive:
            if json.loads(archive["metadata"].item()) != meta:
                raise ValueError(f"cached settings differ in {destination}")
            data = archive["sample"]
    else:
        with TemporaryDirectory(prefix=".replica-", dir=directory) as temp:
            source = Path(temp) / "draws.bin"
            args = [binary, side, *seeds, setting.burn, setting.kept, source]
            subprocess.run([str(x) for x in args], check=True)
            data = np.fromfile(source, dtype="<f8").reshape(setting.kept, WIDTH)
            if not np.all(np.isfinite(data)) or np.any(data < 0):
                raise ValueError("invalid winding-sector data")
            np.testing.assert_allclose(data[:, :8].sum(axis=1), data[:, 8], atol=1e-14, rtol=1e-12)
            np.testing.assert_array_equal(data[:, 17], 1)
            np.testing.assert_array_equal(data[:, 17:25].mean(axis=1), data[:, 25])
            np.testing.assert_array_equal(data[:, 9:13].sum(axis=1), 1)
            np.testing.assert_array_equal(data[:, 13:17].sum(axis=1), data[:, 8])
            pending = Path(temp) / destination.name
            np.savez_compressed(pending, sample=data, metadata=json.dumps(meta))
            pending.replace(destination)
    return np.r_[data.mean(axis=0), (data[:, 8]**2).mean(), (data[:, 8] > 0).mean()]


def ratio(x, y):
    x, y = np.broadcast_arrays(x, y)
    return np.divide(x, y, out=np.full(x.shape, np.nan), where=y != 0)


def evaluate(geometry, audit):
    x = geometry.mean(axis=0)
    n = audit.mean(axis=0)
    v = n[7]
    c = n[:6].mean()
    native_k = (3 * c**2 - n[6]) / v**2
    factor = 4 / v**2
    native_mass = x[8]
    sectors = x[:8] * factor
    raw = x[17:25]
    return {
        "native_V": v,
        "independent_native_K_over_V_squared": native_k,
        "sectors_K_over_V_squared": sectors,
        "sector_fractions_of_native_K": ratio(x[:8], native_mass),
        "conventional_exact_K_over_V_squared": native_mass * factor,
        "eight_sector_sum_over_V_squared": sectors.sum(),
        "sum_minus_conventional_K_over_V_squared": sectors.sum() - native_mass * factor,
        "conventional_minus_independent_K_over_V_squared": native_mass * factor - native_k,
        "rank_d_probability": x[9:13],
        "rank_d_fraction_of_native_K": ratio(x[13:17], native_mass),
        "mean_d_from_bond_cycles_alone": x[26],
        "mean_d_after_adding_corner_rows": np.arange(4) @ x[9:13],
        "source_weighted_mean_inverse_coset_size": ratio(x[13:17] @ 2.0**(-np.arange(4)), native_mass),
        "source_free_average_partition_ratio": x[25],
        "twist_specific_partition_ratios": raw,
        "twist_specific_K_times_partition_ratio_over_native_V_squared": CHARACTERS @ sectors,
        "twist_specific_K_over_native_V_squared": ratio(CHARACTERS @ sectors, raw),
        "weight_ess_fraction": ratio(native_mass**2, x[-2]),
        "mean_supported_root_tuples": x[27],
        "positive_full_sample_fraction": x[-1],
    }


def safe(values):
    x = np.asarray(values)
    if x.ndim == 0:
        return float(x) if np.isfinite(x) else None
    return [safe(y) for y in x]


def summarize(rows, side):
    audit = BASE["independent_audit"]("torus", side)
    mean = evaluate(rows, audit)
    variance = {key: np.zeros_like(x) for key, x in mean.items()}
    for stratum, is_geometry in ((rows, True), (audit, False)):
        deleted = []
        for i in range(len(stratum)):
            remaining = np.delete(stratum, i, axis=0)
            deleted.append(evaluate(*(remaining, audit) if is_geometry else (rows, remaining)))
        for key in mean:
            a = np.stack([item[key] for item in deleted])
            variance[key] += (len(stratum) - 1) * np.mean((a - a.mean(axis=0))**2, axis=0)
    values = {key: {"value": safe(x), "se": safe(np.sqrt(variance[key]))} for key, x in mean.items()}
    report = {
        "L": side,
        "draws": asdict(DRAWS[side]),
        "kind": "short pilot" if side == 32 else "primary",
        "window_permutations": "all 24 averaged" if side == 8 else "fixed T,U,V,W on marks 1,2,3,4",
        "independent_audit_replicas": len(audit),
        "estimates": values,
    }
    BASE["save"](RAW / f"L{side}" / "summary.json", report)
    print(side, json.dumps({
        key: values[key] for key in (
            "sector_fractions_of_native_K", "rank_d_probability",
            "source_free_average_partition_ratio", "conventional_exact_K_over_V_squared",
        )
    }), flush=True)


def report():
    exact = RAW / "small-graph.json"
    BASE["save"](HERE.parent / "output" / "winding-glue-result.json", {
        "format": FORMAT,
        "beta": 0.221654626,
        "geometry": "periodic cubic lattice in aligned u coordinates; seam u=L-1→0, away from all window supports",
        "axis_bits": {"x": 1, "y": 2, "z": 4},
        "sector_order": list(range(8)),
        "source_sector": "for a full-span source, split its mass equally among all h in its affine charge coset",
        "partition_ratio": "for a fixed physical common antiperiodicity vector eta, ratio of four-replica partition functions is P(eta orthogonal to the charge subspace); averaging over eta gives E[2^-d]",
        "fourier_relation": "sum_h (-1)^(eta dot h) K_h = (Z_eta/Z_0)^4 K_eta; K_eta units use original periodic V squared",
        "normalization": "Hadamard factor four and independently estimated periodic V",
        "uncertainty": "independent whole-chain delete-one jackknife contributions",
        "exact_small_graph": json.loads(exact.read_text()) if exact.exists() else None,
        "cases": [json.loads(path.read_text()) for path in sorted(RAW.glob('L*/summary.json'))],
    })


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, choices=tuple(DRAWS), nargs="+", default=tuple(DRAWS))
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    binary, digest = build()
    with ThreadPoolExecutor(max_workers=2) as workers:
        for side in sorted(set(args.side)):
            count = DRAWS[side].replicates
            jobs = {workers.submit(sample, binary, digest, side, i): i for i in range(count)}
            rows = [None] * count
            for job in as_completed(jobs):
                rows[jobs[job]] = job.result()
            summarize(np.array(rows), side)
            report()


if __name__ == "__main__":
    main()
