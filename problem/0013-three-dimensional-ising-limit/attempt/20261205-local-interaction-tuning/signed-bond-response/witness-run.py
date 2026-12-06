"""Run `uv run witness-run.py {pilot,validation}` with `--corridor` for corridor bonds."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from time import monotonic


HERE = Path(__file__).resolve().parent
FK_INCLUDE = HERE / "../../../../../../Topic/ising-model-cache/research/critical-3d-ising-current-numerics/work"
STAGES = {"pilot": (5, 1801000000), "validation": (12, 1802000000)}
CORRIDOR_SEED_OFFSET = 50_000_000
BETA = "0.221654626"
BURN = 384
ANCHORS = 48
SWEEPS = 48


def run_replica(binary, directory, replica, base_seed):
    # Each replica uses 17 consecutive seeds. Stages and replicas are disjoint.
    seed = base_seed + 100 * replica
    arguments = [BETA, str(BURN), str(ANCHORS), str(SWEEPS), str(seed)]
    csv = directory / f"replica-{replica:02d}.csv"
    job = csv.with_suffix(".job.json")
    if csv.exists():
        metadata = json.loads(job.read_text())
        if metadata["sampler_arguments"] != arguments:
            raise ValueError(f"Sampler arguments differ from the recorded job for {csv}")
        return csv, metadata["wall_seconds"]

    partial = csv.with_suffix(".partial")
    start = monotonic()
    with partial.open("w") as stream:
        subprocess.run([str(binary), *arguments], stdout=stream, check=True)
    elapsed = monotonic() - start
    metadata = {
        "sampler_arguments": arguments,
        "root_seed": seed,
        "arm_seeds": [
            dict(zip(("fk", "parity", "reservoir", "sprinkle"), range(seed + i, seed + i + 4)))
            for i in (1, 5, 9, 13)
        ],
        "wall_seconds": elapsed,
    }
    job.write_text(json.dumps(metadata, indent=2) + "\n")
    partial.replace(csv)
    return csv, elapsed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=STAGES)
    parser.add_argument("--workers", type=int, choices=(1, 2, 3), default=3)
    parser.add_argument("--corridor", action="store_true")
    args = parser.parse_args()
    count, base_seed = STAGES[args.stage]
    root = HERE / "raw"
    build_flags = []
    binary_name = "witness"
    if args.corridor:
        root /= "corridor"
        base_seed += CORRIDOR_SEED_OFFSET
        build_flags.append("-DSIGNED_CORRIDOR")
        binary_name = "witness-corridor"
    directory = root / "witness" / args.stage
    directory.mkdir(parents=True, exist_ok=True)
    start = monotonic()
    with TemporaryDirectory(prefix="ising-witness-") as temp:
        binary = Path(temp) / binary_name
        subprocess.run([
            "clang++", "-std=c++17", "-O3", "-DNDEBUG", *build_flags, "-I", str(FK_INCLUDE.resolve()),
            str(HERE / "witness.cpp"), "-o", str(binary),
        ], check=True)
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            jobs = [pool.submit(run_replica, binary, directory, i, base_seed) for i in range(count)]
            for completed in as_completed(jobs):
                path, elapsed = completed.result()
                print(f"{args.stage} {path.name} {elapsed:.2f} s", flush=True)
    print(f"{args.stage} total {monotonic() - start:.2f} s", flush=True)


if __name__ == "__main__":
    main()
