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
RAW = HERE.parent / "output" / "raw" / "hadamard-contact-scale"
BASE = runpy.run_path(str(HERE / "hadamard-contact-run.py"))
FORMAT = "native-hadamard-dyadic-contact/1"
BOUNDARIES = ("free", "torus")
Draws = BASE["Draws"]
SETTINGS = {8: Draws(12, 1024, 2048), 16: Draws(8, 768, 256)}


def build():
    source = HERE / "hadamard-contact-scale-sampler.cpp"
    digest = sha256(source.read_bytes()).hexdigest()
    binary = RAW / f"hadamard-contact-scale-{digest[:16]}"
    if not binary.exists():
        subprocess.run([
            "c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
            str(source), "-o", str(binary),
        ], check=True)
    return binary, digest


def replica(binary, digest, side, boundary, index):
    draws = SETTINGS[side]
    path = RAW / boundary / f"L{side}" / f"replica-{index:02d}.npz"
    path.parent.mkdir(parents=True, exist_ok=True)
    seeds = [
        int.from_bytes(sha256(f"{FORMAT}:{boundary}:{side}:{index}:{role}".encode()).digest()[:8], "big")
        for role in range(5)
    ]
    meta = {
        "format": FORMAT, "boundary": boundary, "L": side, "replica": index,
        "sampler_sha256": digest, "draws": asdict(draws), "seeds": seeds,
    }
    if path.exists():
        with np.load(path, allow_pickle=False) as saved:
            if json.loads(saved["metadata"].item()) != meta:
                raise ValueError(f"cache metadata mismatch in {path}")
            sample = saved["sample"]
    else:
        with TemporaryDirectory(prefix=".replica-", dir=path.parent) as directory:
            temp = Path(directory) / "draws.bin"
            subprocess.run([str(arg) for arg in (
                binary, side, boundary, *seeds, draws.burn, draws.kept, temp,
            )], check=True)
            sample = np.fromfile(temp, dtype="<f8").reshape(draws.kept, side.bit_length(), 3)
            if not np.all(np.isfinite(sample)) or np.any(sample < 0):
                raise ValueError(f"invalid first-witness increments in {path}")
            target = Path(directory) / path.name
            np.savez_compressed(target, sample=sample, metadata=json.dumps(meta))
            target.replace(path)
    return sample.mean(axis=0)


def evaluate(rows, audit, side):
    x = rows.mean(axis=0)
    v = audit[:, 7].mean()
    increment = x[:, int(side <= 8)] * (4 / v**2)
    cumulative = np.cumsum(increment)
    fraction = np.divide(cumulative, cumulative[-1], out=np.full_like(cumulative, np.nan),
                         where=cumulative[-1] > 0)
    return np.stack([increment, cumulative, fraction, x[:, 2]], axis=1)


def error(rows, audit, side):
    center = evaluate(rows, audit, side)
    variance = np.zeros_like(center)
    for block, is_geometry in ((rows, True), (audit, False)):
        leave_one = []
        for i in range(len(block)):
            kept = np.delete(block, i, axis=0)
            strata = (kept, audit) if is_geometry else (rows, kept)
            leave_one.append(evaluate(*strata, side))
        leave_one = np.array(leave_one)
        variance += (len(block) - 1) * np.mean((leave_one - leave_one.mean(axis=0))**2, axis=0)
    return center, np.sqrt(variance)


def analysis(rows, side, boundary):
    audit = BASE["independent_audit"](boundary, side)
    value, se = error(rows, audit, side)
    report = {
        "boundary": boundary,
        "L": side,
        "source_assignment": "average over all 24" if side <= 8 else "fixed T,U,V,W on marks 1,2,3,4",
        "draws": asdict(SETTINGS[side]),
        "levels": [
            {
                "width": 2**i,
                **{key: {
                    "value": float(value[i, j]) if np.isfinite(value[i, j]) else None,
                    "se": float(se[i, j]) if np.isfinite(se[i, j]) else None,
                } for j, key in enumerate((
                    "increment_over_V_squared", "cumulative_over_V_squared",
                    "fraction_of_full_span", "mean_new_positive_weight_tuples",
                ))},
            }
            for i in range(side.bit_length())
        ],
    }
    BASE["save"](RAW / boundary / f"L{side}" / "summary.json", report)
    print(boundary, side, json.dumps([
        [row["width"], row["cumulative_over_V_squared"]["value"], row["cumulative_over_V_squared"]["se"]]
        for row in report["levels"]
    ]), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--boundary", choices=BOUNDARIES, nargs="+", default=BOUNDARIES)
    parser.add_argument("--side", type=int, choices=tuple(SETTINGS), nargs="+", default=tuple(SETTINGS))
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    binary, digest = build()
    with ThreadPoolExecutor(max_workers=2) as workers:
        for side in sorted(set(args.side)):
            for boundary in args.boundary:
                jobs = {
                    workers.submit(replica, binary, digest, side, boundary, i): i
                    for i in range(SETTINGS[side].replicates)
                }
                rows = [None] * len(jobs)
                for job in as_completed(jobs):
                    rows[jobs[job]] = job.result()
                analysis(np.array(rows), side, boundary)
            BASE["save"](HERE.parent / "output" / "hadamard-contact-scale-result.json", {
                "format": FORMAT,
                "scale": "minimal dyadic cell width whose internal corner-row span witnesses tuple, using whole-graph FK labels",
                "deduplication": "exact across all same-scale cells and all smaller scales",
                "expectation": "four times positive amplitude mass divided by independently estimated native V squared",
                "uncertainty": "stratified delete-one-replica jackknife",
                "cases": [json.loads(path.read_text()) for path in sorted(RAW.glob("*/L*/summary.json"))],
            })


if __name__ == "__main__":
    main()
