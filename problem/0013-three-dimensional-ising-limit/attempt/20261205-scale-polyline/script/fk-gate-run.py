# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from hashlib import sha256
import json
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "fk-gate"
FORMAT = "native-fk-gate/1"
BETA = 0.221654626
BOUNDARIES = ("torus", "free")
PAIRINGS = ("01|23", "02|13", "03|12")
PAIRS = ("01", "02", "03", "12", "13", "23")
METRIC = {
    name: i for i, name in enumerate((
        "mass", "weight_square", "available", "overlap", "length_one", "length_two", "length_three",
        "left_size", "right_size", "both_more_than_endpoints", "intersection_size",
        "intersection_components", "multiple_intersection", "adjacent_intersection",
        "one_count", "two_count", "three_count", "multiple_one", "disjoint",
    ))
}
CONTRIBUTIONS = ("overlap", "length_one", "length_two", "length_three")


@dataclass(frozen=True)
class Run:
    replicas: int
    burn: int
    bins: int
    batch_size: int


SETTINGS = {8: Run(12, 1024, 8, 512), 16: Run(12, 1024, 8, 512), 32: Run(8, 1024, 8, 256)}


def write_json(path, value):
    temporary = path.with_suffix(".pending")
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    temporary.replace(path)


def compile_sampler():
    source = HERE / "fk-gate-sampler.cpp"
    digest = sha256(source.read_bytes()).hexdigest()
    binary = RAW / f"fk-gate-sampler-{digest[:16]}"
    if not binary.exists():
        subprocess.run([
            "c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
            str(source), "-o", str(binary),
        ], check=True)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary, digest


def replica(binary, digest, side, boundary, i):
    settings = SETTINGS[side]
    folder = RAW / boundary / f"L{side}"
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / f"replica-{i:02d}.npz"
    seeds = [
        int.from_bytes(sha256(f"{FORMAT}:{boundary}:{side}:{i}:{role}".encode()).digest()[:8], "big")
        for role in ("native-a", "native-b", "endpoints")
    ]
    meta = {
        "format": FORMAT, "boundary": boundary, "L": side, "i": i, "beta": BETA,
        "sampler_sha256": digest, "seeds": seeds, "settings": asdict(settings),
    }
    width = 8 + 3 * len(METRIC)
    if destination.exists():
        with np.load(destination, allow_pickle=False) as saved:
            if json.loads(saved["metadata"].item()) != meta:
                raise ValueError(f"cached settings differ in {destination}")
            data = saved["bins"]
    else:
        with TemporaryDirectory(prefix=".replica-", dir=folder) as directory:
            raw = Path(directory) / "bins.bin"
            subprocess.run([str(arg) for arg in (
                binary, side, boundary, *seeds, settings.burn, settings.bins, settings.batch_size, raw,
            )], check=True)
            data = np.fromfile(raw, dtype="<f8").reshape(settings.bins, width)
            if not np.all(np.isfinite(data)):
                raise ValueError(f"nonfinite output for {destination}")
            archive = Path(directory) / destination.name
            np.savez_compressed(archive, bins=data, metadata=json.dumps(meta))
            archive.replace(destination)
    return data


def analyze(row, boundary):
    def ratio(numerator, denominator):
        return numerator / denominator if denominator else math.nan

    pair = row[:6]
    f, v = row[6:8]
    pair_control = np.full(6, pair.mean()) if boundary == "torus" else pair
    k_audit = np.dot(pair_control[:3], pair_control[5:2:-1]) - f
    channels = row[8:].reshape(3, len(METRIC))
    pooled = channels.mean(axis=0)
    total_mass = pooled[METRIC["mass"]]
    info = {key: pooled[index] for key, index in METRIC.items()}
    increment = np.array([info[key] for key in CONTRIBUTIONS])
    lower = 2 / v**2 * np.cumsum(increment)
    contacts = {
        "V": v,
        "C_over_V": pair.mean() / v,
        "audit_K_over_V_squared": k_audit / v**2,
        "audit_F_over_V_squared": f / v**2,
        "paired_FK_mass_ratio": ratio(total_mass, np.mean(pair[:3] * pair[5:2:-1])),
        "weight_ess_fraction": ratio(total_mass**2, info["weight_square"]),
        "positive_FK_mass_fraction": info["available"],
        "mean_mandatory_points_including_endpoints": ratio(
            info["left_size"] + info["right_size"], 2 * total_mass
        ),
        "fraction_both_gate_sets_have_interior_point": ratio(info["both_more_than_endpoints"], total_mass),
        "probability_overlap": ratio(info["overlap"], total_mass),
        "mean_intersection_points_given_overlap": ratio(info["intersection_size"], info["overlap"]),
        "mean_nearest_neighbor_intersection_components_given_overlap": (
            ratio(info["intersection_components"], info["overlap"])
        ),
        "fraction_multiple_intersections_given_overlap": ratio(info["multiple_intersection"], info["overlap"]),
        "fraction_neighboring_intersections_given_overlap": ratio(info["adjacent_intersection"], info["overlap"]),
        "mean_direct_edges_given_disjoint": ratio(info["one_count"], info["disjoint"]),
        "fraction_multiple_direct_edges_given_disjoint": ratio(info["multiple_one"], info["disjoint"]),
        "mean_edge_disjoint_length_two_paths_given_disjoint": ratio(info["two_count"], info["disjoint"]),
        "mean_edge_disjoint_length_three_paths_given_disjoint": ratio(info["three_count"], info["disjoint"]),
        "lower_fraction_of_audit_K": ratio(lower[-1] * v**2, k_audit),
    }
    output = dict(contacts)
    output.update({f"C{index}_over_V": item / v for index, item in zip(PAIRS, pair)})
    output.update({f"bound_{i}_over_V_squared": item for i, item in enumerate(lower)})
    output.update({f"increment_{key}_over_V_squared": 2 * item / v**2
                   for key, item in zip(CONTRIBUTIONS, increment)})
    output.update({
        f"bound_3_pairing_{label}_over_V_squared": 2 / v**2 * channel[3:7].sum()
        for label, channel in zip(PAIRINGS, channels)
    })
    output.update({
        f"pairing_{label}_conditional_probability": ratio(channel[3:7].sum(), channel[METRIC["mass"]])
        for label, channel in zip(PAIRINGS, channels)
    })
    if np.any(np.diff(lower) < 0):
        raise ArithmeticError("nested certified events must have monotone probability")
    return output


def summarize(samples, side, boundary):
    rows = np.stack(samples)
    draws = SETTINGS[side]
    values = rows.sum(axis=1) / (draws.batch_size * draws.bins)
    full = analyze(values.mean(axis=0), boundary)
    deleted = np.array([
        list(analyze(np.delete(values, i, axis=0).mean(axis=0), boundary).values())
        for i in range(len(values))
    ])
    se = np.sqrt((len(values) - 1) * np.mean((deleted - deleted.mean(axis=0))**2, axis=0))
    report = {
        "L": side, "boundary": boundary, "settings": asdict(draws),
        "estimates": {
            key: {
                "value": float(value) if np.isfinite(value) else None,
                "se": float(error) if np.isfinite(error) else None,
            }
            for (key, value), error in zip(full.items(), se)
        },
    }
    info = report["estimates"]
    print(f"{boundary} L{side}", json.dumps({
        key: info[key] for key in (
            "C_over_V", "audit_K_over_V_squared", "bound_0_over_V_squared",
            "bound_1_over_V_squared", "bound_3_over_V_squared",
            "mean_mandatory_points_including_endpoints",
        )
    }), flush=True)
    write_json(RAW / boundary / f"L{side}" / "summary.json", report)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, choices=tuple(SETTINGS), nargs="+", default=tuple(SETTINGS))
    parser.add_argument("--boundary", choices=BOUNDARIES, nargs="+", default=BOUNDARIES)
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    binary, digest = compile_sampler()
    with ThreadPoolExecutor(max_workers=2) as workers:
        for side in sorted(set(args.side)):
            for boundary in args.boundary:
                count = SETTINGS[side].replicas
                jobs = {
                    workers.submit(replica, binary, digest, side, boundary, i): i
                    for i in range(count)
                }
                rows = [None] * count
                for job in as_completed(jobs):
                    rows[jobs[job]] = job.result()
                summarize(rows, side, boundary)
    cases = [RAW / boundary / f"L{side}" / "summary.json"
             for side in SETTINGS for boundary in BOUNDARIES]
    write_json(HERE.parent / "output" / "fk-gate-result.json", {
        "format": FORMAT,
        "beta": BETA,
        "independent_sprinkling": math.tanh(BETA)**2,
        "native_windows": "four original smooth product windows at tetrahedral corners",
        "conditioning": "two independent unmodified SW geometries; exact window mass selects sources in a common cluster",
        "bound": "factor 2 from switching, averaged over all three complementary pairings, divided by native V squared",
        "events": "mandatory vertex intersection, then greedy mutually edge-disjoint physical paths of lengths 1, 2, and 3",
        "uncertainty": "paired delete-one-replica jackknife, including shared variance normalization and audit",
        "cases": [json.loads(path.read_text()) for path in cases if path.exists()],
    })


if __name__ == "__main__":
    main()
