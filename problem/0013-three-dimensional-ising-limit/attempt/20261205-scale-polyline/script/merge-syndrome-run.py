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
RAW = HERE.parent / "output" / "raw" / "merge-syndrome"
BASE = runpy.run_path(str(HERE / "hadamard-contact-run.py"))
FORMAT = "hadamard-octant-merge-syndrome/1"
BOUNDARIES = ("free", "torus")
DRAW = BASE["Draws"]
DRAWS = {8: DRAW(12, 1024, 3072), 16: DRAW(12, 1024, 2048), 32: DRAW(6, 384, 192)}
WIDTH = 136
HALF_MASKS = tuple(mask for mask in range(1, 256, 2) if mask.bit_count() == 4)
AXIS_MASKS = (15, 51, 85)


def connected_box_mask(mask):
    visited = pending = {next(i for i in range(8) if mask >> i & 1)}
    while pending:
        adjacent = {i ^ bit for i in pending for bit in (1, 2, 4) if (mask >> (i ^ bit)) & 1}
        pending = adjacent - visited
        visited = visited | pending
    return len(visited) == mask.bit_count()


CONNECTED_HALF_MASKS = tuple(
    mask for mask in HALF_MASKS if connected_box_mask(mask) and connected_box_mask(255 ^ mask)
)


def build():
    source = HERE / "merge-syndrome-sampler.cpp"
    digest = sha256(source.read_bytes()).hexdigest()
    binary = RAW / f"merge-syndrome-sampler-{digest[:16]}"
    if not binary.exists():
        subprocess.run([
            "c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
            str(source), "-o", str(binary),
        ], check=True)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary, digest


def replica(binary, digest, side, boundary, i):
    draws = DRAWS[side]
    seeds = [
        int.from_bytes(sha256(f"{FORMAT}:{boundary}:{side}:{i}:{stream}".encode()).digest()[:8], "big")
        for stream in range(5)
    ]
    folder = RAW / boundary / f"L{side}"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"replica-{i:02d}.npz"
    meta = {
        "format": FORMAT, "L": side, "boundary": boundary, "replica": i,
        "draws": asdict(draws), "seeds": seeds, "sampler_sha256": digest,
    }
    if path.exists():
        with np.load(path, allow_pickle=False) as archive:
            if json.loads(archive["metadata"].item()) != meta:
                raise ValueError(f"cache mismatch in {path}")
            values = archive["sample"]
    else:
        with TemporaryDirectory(prefix=".replica-", dir=folder) as temporary:
            raw = Path(temporary) / "draws.bin"
            subprocess.run([str(v) for v in (
                binary, side, boundary, *seeds, draws.burn, draws.kept, raw,
            )], check=True)
            values = np.fromfile(raw, dtype="<f8").reshape(draws.kept, WIDTH)
            if not np.all(np.isfinite(values)) or np.any(values < 0):
                raise ValueError("unphysical syndrome output")
            mass = values[:, 0]
            np.testing.assert_allclose(values[:, 11:19].sum(axis=1), mass, atol=1e-14, rtol=1e-12)
            np.testing.assert_allclose(values[:, 27:31].sum(axis=1), mass, atol=1e-14, rtol=1e-12)
            np.testing.assert_allclose(values[:, 8:11].sum(axis=1), values[:, 12], atol=1e-14, rtol=1e-12)
            dest = Path(temporary) / path.name
            np.savez_compressed(dest, sample=values, metadata=json.dumps(meta))
            dest.replace(path)
    return np.r_[values.mean(axis=0), np.mean(values[:, 0]**2), np.mean(values[:, 0] > 0)]


def fraction(numerator, denominator):
    x, y = np.broadcast_arrays(numerator, denominator)
    return np.divide(x, y, where=y != 0, out=np.full(x.shape, np.nan))


def estimate(rows, audit, boundary):
    data = rows.mean(axis=0)
    baseline = audit.mean(axis=0)
    c = baseline[:6]
    if boundary == "torus":
        c = np.full(6, c.mean())
    v = baseline[7]
    native_k = (np.dot(c[:3], c[5:2:-1]) - baseline[6]) / v**2
    mass = data[0]
    multiplier = 4 / v**2
    min_box = data[11:19]
    axial = data[27:31]
    halves = data[31:WIDTH].reshape(35, 3)
    left, right, both = halves.T
    only_left, only_right, neither = left - both, right - both, mass - left - right + both
    half_partition = np.column_stack((only_left, only_right, both, neither))
    axis_index = np.array([HALF_MASKS.index(mask) for mask in AXIS_MASKS])
    connected_index = np.array([HALF_MASKS.index(mask) for mask in CONNECTED_HALF_MASKS])
    return {
        "native_V": v,
        "native_K_over_V_squared": native_k,
        "full_K_over_V_squared": multiplier * mass,
        "full_minus_independent_native_K_over_V_squared": multiplier * mass - native_k,
        "by_minimum_box_count_over_V_squared": multiplier * min_box,
        "by_minimum_box_count_fraction": fraction(min_box, mass),
        "cumulative_box_count_over_V_squared": multiplier * np.cumsum(min_box),
        "cumulative_box_count_fraction": fraction(np.cumsum(min_box), mass),
        "connected_witness_at_minimum_fraction": fraction(data[19:27], mass),
        "connected_witness_given_minimum_count": fraction(data[19:27], min_box),
        "min_two_adjacent_only_nonadjacent_only_and_both_fraction": fraction(data[8:11], min_box[1]),
        "any_two_witness_face_edge_opposite_fraction": fraction(data[5:8], mass),
        "by_number_of_necessary_axis_crossings_fraction": fraction(axial, mass),
        "all_half_splits_left_only_right_only_both_neither_fraction": fraction(half_partition, mass),
        "mean_neither_fraction_on_axial_and_all_splits": fraction(
            np.array([neither[axis_index].mean(), neither.mean()]), mass,
        ),
        "mean_neither_fraction_on_two_connected_halves": fraction(neither[connected_index].mean(), mass),
        "mean_positive_weight_tuples": data[1],
        "mean_unique_rows": data[2],
        "mean_dependent_rows": data[4],
        "weight_ess_fraction": fraction(mass**2, data[-2]),
        "positive_full_sample_fraction": data[-1],
    }


def to_json_value(value):
    array = np.asarray(value)
    if array.ndim == 0:
        return float(array) if np.isfinite(array) else None
    return [to_json_value(child) for child in array]


def error(rows, audit, boundary):
    full = estimate(rows, audit, boundary)
    variance = {key: np.zeros_like(val) for key, val in full.items()}
    for comp, is_measurement in ((rows, True), (audit, False)):
        deleted = []
        for i in range(len(comp)):
            rest = np.delete(comp, i, axis=0)
            strata = (rest, audit) if is_measurement else (rows, rest)
            deleted.append(estimate(*strata, boundary))
        for key in variance:
            x = np.stack([item[key] for item in deleted])
            variance[key] += (len(comp) - 1) * np.mean((x - x.mean(axis=0))**2, axis=0)
    return {
        key: {"value": to_json_value(value), "se": to_json_value(np.sqrt(variance[key]))}
        for key, value in full.items()
    }


def summarize(rows, side, boundary):
    audit = BASE["independent_audit"](boundary, side)
    values = error(rows, audit, boundary)
    report = {
        "L": side, "boundary": boundary, "kind": "short pilot" if side == 32 else "production",
        "draws": asdict(DRAWS[side]),
        "source_assignment": "all 24 averaged" if side == 8 else "fixed T,U,V,W on marks 1,2,3,4",
        "estimates": values,
    }
    BASE["save"](RAW / boundary / f"L{side}" / "summary.json", report)
    print(boundary, side, json.dumps({
        "K": values["full_K_over_V_squared"],
        "exact_min_box_fraction": values["by_minimum_box_count_fraction"],
        "separate_neither": values["mean_neither_fraction_on_axial_and_all_splits"],
    }), flush=True)


def report():
    reports = sorted(RAW.glob("*/L*/summary.json"))
    BASE["save"](HERE.parent / "output" / "merge-syndrome-result.json", {
        "format": FORMAT,
        "coupling": 0.221654626,
        "octants": "half-boxes in original aligned dyadic coordinates; octant index 4*x+2*y+z",
        "minimum_witness": "exact over all 255 nonempty octant subsets, increasing cardinality with monotone closure",
        "pair_classes": "Hamming distance 1 (face), 2 (edge), or 3 (opposite)",
        "half_masks": HALF_MASKS,
        "axis_half_masks": AXIS_MASKS,
        "connected_half_masks": CONNECTED_HALF_MASKS,
        "mask_semantics": "numerical integer mask encodes octants with its set bits; complement is the other half",
        "weight": "exactly sum supported four-color tuples with amplitude-window product; same tuple counted once",
        "normalization": "Hadamard factor four divided by V squared from disjoint original native chains",
        "algorithm": "sparse whole-row elimination; quotient fingerprints are only lookup hints and full sparse vectors are verified; a mask tests whether available dependent rows can repair missing basis coordinates",
        "cost": "pair-index cardinality m0*m1+m2*m3 then exact matches; at most 255 sparse defect spaces with dimension bounded by the number of dependent rows",
        "uncertainty": "separate whole-replica jackknife variance for Hadamard samples and independent native audit",
        "cases": [json.loads(path.read_text()) for path in reports],
    })


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--boundary", choices=BOUNDARIES, nargs="+", default=BOUNDARIES)
    parser.add_argument("--side", type=int, choices=tuple(DRAWS), nargs="+", default=tuple(DRAWS))
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    binary, digest = build()
    with ThreadPoolExecutor(max_workers=2) as workers:
        for side in sorted(set(args.side)):
            for boundary in args.boundary:
                jobs = {
                    workers.submit(replica, binary, digest, side, boundary, i): i
                    for i in range(DRAWS[side].replicates)
                }
                rows = [None] * len(jobs)
                for job in as_completed(jobs):
                    rows[jobs[job]] = job.result()
                summarize(np.array(rows), side, boundary)
                report()


if __name__ == "__main__":
    main()
